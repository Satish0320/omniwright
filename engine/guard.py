"""Safety net: stops dangerous commands and finds passwords before a commit."""
import json
import os
import re
import sys

from .common import KIT_NAME, config, git, installed, is_secret_file, omni_cmd

# (pattern, reason, permission that turns the question off)
DENY = [
    (r"\brm\s+(?:-\w+\s+|--\w[\w-]*\s+)*(?:/|~|\$HOME|\.\.?|\*|/\*|\.git)/?(?:\s|$|[;&|])",
     "This would delete far more than one task needs."),
    (r"\b(?:rmdir|rd)\s+/s|\bRemove-Item\b.*-Recurse.*(?:\s[A-Za-z]:\\\s*$|\s~|\s\.git\b)", "This deletes a whole folder tree."),
    (r"\bgit\s+push\b.*(?:\s--force(?!-with-lease)\b|\s-f\b)", "A forced push can erase other people's work."),
    (r"\bgit\s+reset\s+--hard\b|\bgit\s+clean\s+-\w*f|\bgit\s+(?:checkout|restore)\s+(?:--\s+)?\.(?:\s|$)",
     "This throws away unsaved work. Use '{omni} undo' instead, which can be reversed."),
    (r"\s--no-verify\b", "This skips the safety checks."),
    (r"\b(?:curl|wget|iwr|Invoke-WebRequest)\b[^|]*\|\s*(?:sudo\s+)?(?:ba|z|da)?sh\b", "This runs a downloaded script without reading it."),
    (r"\bdd\s+.*\bof=/dev/|\bmkfs\b|\bformat\s+[A-Za-z]:", "This can erase a disk."),
    (r"\bupdate-ref\s+-d\s+refs/omniwright|\brm\b.*%s/project" % re.escape(KIT_NAME), "This deletes Omniwright's restore points or notes."),
]
ASK = [
    (r"\bdrop\s+(?:database|schema|table)\b|\btruncate\s+(?:table\s+)?\w|\bdropDatabase\b|\bflushall\b|\bdb:(?:drop|reset)\b|\bmigrate\s+reset\b",
     "This deletes data.", "delete_data"),
    (r"\bdelete\s+from\s+\S+\s*(?:;|\"|'|$)", "This deletes every row in a table.", "delete_data"),
    (r"\bterraform\s+(?:apply|destroy)\b|\bpulumi\s+(?:up|destroy)\b|\bcdk\s+(?:deploy|destroy)\b|\bkubectl\s+(?:delete|apply|scale)\b|\bhelm\s+(?:install|upgrade|uninstall|rollback)\b",
     "This changes real servers.", "deploy"),
    (r"\b(?:vercel|netlify)\b.*\s--prod\b|\bfirebase\s+deploy\b|\bfly\s+deploy\b|\bgcloud\s+\S+\s+deploy\b|\beas\s+submit\b|\bwrangler\s+deploy\b|\bserverless\s+deploy\b",
     "This releases to real users.", "deploy"),
    (r"\b(?:npm|yarn|pnpm|cargo|poetry|gem)\s+publish\b|\btwine\s+upload\b|\bdocker\s+push\b", "This publishes a package.", "deploy"),
    (r"\bgit\s+push\b.*\b(?:main|master|production|release)\b", "This pushes to a main branch.", "push_main"),
    (r"\bsudo\b", "This changes your computer, not only the project.", None),
]
SECRET_READ = re.compile(r"\b(?:cat|less|more|head|tail|type|Get-Content|grep|sed|awk|cp|scp|base64|xxd|strings)\b")

SECRETS = [
    ("private key", re.compile(r"-----BEGIN (?:RSA |EC |DSA |OPENSSH |PGP )?PRIVATE KEY")),
    ("AWS key", re.compile(r"\b(?:AKIA|ASIA)[0-9A-Z]{16}\b")),
    ("GitHub token", re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9]{36,}|github_pat_[A-Za-z0-9_]{50,})\b")),
    ("Slack token", re.compile(r"\bxox[abprs]-[A-Za-z0-9-]{10,}")),
    ("Stripe key", re.compile(r"\b[sr]k_live_[A-Za-z0-9]{16,}")),
    ("Google key", re.compile(r"\bAIza[0-9A-Za-z_-]{35}\b")),
    ("AI service key", re.compile(r"\bsk-(?:ant-|proj-)?[A-Za-z0-9_-]{32,}")),
    ("database address with password", re.compile(r"\b(?:postgres(?:ql)?|mysql|mongodb(?:\+srv)?|redis|amqp)://[^\s:/@]+:([^\s@/]+)@(?!(?:localhost|127\.0\.0\.1|db|postgres|mysql|mongo|redis)(?:[:/\s\"']|$))")),
    ("password in code", re.compile(r"(?i)\b(?:password|passwd|secret|api[_-]?key|access[_-]?token|auth[_-]?token)\b[\"']?\s*[:=]\s*[\"']([^\"'\s]{8,})[\"']")),
]
FAKE = re.compile(r"(?i)example|changeme|placeholder|your[_-]|xxx|dummy|fake|sample|test|<[^>]+>|\$\{|\{\{|process\.env|os\.environ|\*{3}")


def judge(command):
    """Return (decision, reason). Decision is 'deny', 'ask' or 'ok'."""
    for rx, why in DENY:
        if re.search(rx, command, re.I):
            return "deny", why.replace("{omni}", omni_cmd())
    if SECRET_READ.search(command):
        for word in re.split(r"[\s'\"=<>|;&()]+", command):
            if word and is_secret_file(word):
                return "deny", "This file may hold passwords (%s). Ask the user for the setting's name, never its value." % word
    allowed = {}
    if installed():
        try:
            allowed = config().get("permissions", {})
        except Exception:
            allowed = {}
    for rx, why, perm in ASK:
        if re.search(rx, command, re.I) and not (perm and allowed.get(perm)):
            return "ask", why + " Only the user can allow it."
    return "ok", ""


def hook(tool, raw):
    """Answer one tool's question in that tool's own format."""
    try:
        data = json.loads(raw)
        if tool == "claude":
            command = (data.get("tool_input") or {}).get("command", "")
        elif tool == "cursor":
            command = data.get("command", "")
        else:
            command = ((data.get("toolCall") or {}).get("args") or {}).get("CommandLine", "")
        decision, why = judge(command if isinstance(command, str) else json.dumps(command))
    except Exception as e:
        decision, why = "ask", "Omniwright could not read this command (%s), so please check it yourself." % e
    why = "Omniwright: " + why
    if tool == "claude":
        if decision == "ok":
            return ""
        return json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "permissionDecision": decision,
                                                  "permissionDecisionReason": why}})
    if tool == "cursor":
        if decision == "ok":
            return "{}"
        return json.dumps({"permission": decision, "user_message": why, "agent_message": why})
    if decision == "ok":
        return json.dumps({"decision": "allow"})
    return json.dumps({"decision": decision, "reason": why})


def scan_text(text):
    found = []
    for n, line in enumerate(text.splitlines(), 1):
        if len(line) > 5000:
            line = line[:5000]
        for name, rx in SECRETS:
            m = rx.search(line)
            if not m:
                continue
            value = m.group(1) if m.groups() and m.group(1) else m.group(0)
            if name in ("password in code", "database address with password") and FAKE.search(value):
                continue
            found.append((n, name))
            break
    return found


def scan_staged():
    problems = []
    names = git("diff", "--cached", "--name-only", "-z", "--diff-filter=ACMR").split("\0")
    for name in filter(None, names):
        if is_secret_file(name):
            problems.append("%s: this kind of file usually holds passwords" % name)
            continue
        text = git("show", ":" + name, check=False)
        if "\0" in text[:8000]:
            continue
        problems += ["%s line %d: looks like a %s" % (name, n, kind) for n, kind in scan_text(text)]
    return problems


def scan_paths(paths):
    problems = []
    for p in paths:
        full = os.path.abspath(p)
        files = [full]
        if os.path.isdir(full):
            files = [os.path.join(d, f) for d, sub, fs in os.walk(full)
                     if not sub.__setitem__(slice(None), [s for s in sub if s not in (".git", "node_modules", ".venv", "venv")])
                     for f in fs]
        for f in files:
            try:
                with open(f, "rb") as h:
                    raw = h.read(2000000)
            except OSError:
                continue
            if b"\0" in raw[:8000]:
                continue
            problems += ["%s line %d: looks like a %s" % (os.path.relpath(f), n, k)
                         for n, k in scan_text(raw.decode("utf-8", "replace"))]
    return problems


def run_hook(tool):
    raw = sys.stdin.buffer.read().decode("utf-8", "replace")
    out = hook(tool, raw)
    if out:
        print(out)
    return 0
