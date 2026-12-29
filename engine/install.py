"""Setup, build, health check, update and removal."""
import json
import os
import re
import shutil
import stat
import subprocess
import sys

from . import guard, learn, packs, undo
from .common import (END, KIT, KIT_NAME, OmniError, PREFIX, PROJECT, ROOT, START, config, file_hash, find_python,
                     frontmatter, git, git_path, git_top, installed, load, now, omni_cmd, person, python_cmd, read, save,
                     save_config, say, tracked, write)

TOOLS = ["claude", "cursor", "antigravity"]
RECORD = os.path.join(PROJECT, "installed.json")
MANIFEST = os.path.join(KIT, "engine", "manifest.json")
AGENTS = 20
# Claude Code gives skill descriptions 1% of its memory and drops the rest. More packs need more room.
# The odd number lets us recognise our own value when it is removed.
SKILL_ROOM = ("skillListingBudgetFraction", 0.031)
CORE_PARTS = ["core", "engine", "packs", "memory", "tests"]
CORE_FILES = ["omni.py", "VERSION", "README.md", "START.md", "SKILLS.md", "BLUEPRINT.md", "CHANGELOG.md", "LICENSE.md",
              "THIRD_PARTY.md", "SKILL-REVIEW.md", ".gitignore", ".gitattributes"]
NOT_COPIED = {".git", "project", "__pycache__"}


def tty_ask(question, choices, default):
    if not sys.stdin.isatty():
        return default
    while True:
        a = input("%s (%s) [%s]: " % (question, "/".join(choices), default)).strip().lower() or default
        if a in choices:
            return a


# ---- files that already belong to the project ----------------------------

def put_block(path, body, comment=None):
    """Add or refresh our own marked part of a text file. The rest is never touched."""
    s, e = (START, END) if not comment else (comment + " OMNIWRIGHT:START", comment + " OMNIWRIGHT:END")
    old = read(path, "")
    block = "%s\n%s\n%s" % (s, body.strip(), e)
    if s in old and e in old:
        new = old[:old.index(s)] + block + old[old.index(e) + len(e):]
    else:
        new = (old.rstrip() + "\n\n" if old.strip() else "") + block + "\n"
    if new != old:
        write(path, new)


def strip_block(path, comment=None):
    s, e = (START, END) if not comment else (comment + " OMNIWRIGHT:START", comment + " OMNIWRIGHT:END")
    old = read(path, "")
    if s not in old or e not in old:
        return
    new = (old[:old.index(s)].rstrip() + "\n" + old[old.index(e) + len(e):].lstrip("\n")).strip()
    if new:
        write(path, new + "\n")
    else:
        os.remove(path)


def merge_json(rel, change, notes):
    """Change a settings file, but only when it is personal and readable."""
    path = os.path.join(ROOT, rel)
    if os.path.exists(path) and tracked(rel):
        notes.append("%s is shared by the project's team, so it was not changed. The safety hook is off for that tool." % rel)
        return False
    try:
        data = json.loads(read(path, "") or "{}")
        if not isinstance(data, dict):
            raise ValueError("not a settings object")
    except ValueError:
        notes.append("%s could not be read, so it was not changed." % rel)
        return False
    if os.path.exists(path) and not os.path.exists(path + ".before-omniwright") and "omni.py" not in read(path):
        shutil.copy2(path, path + ".before-omniwright")
    change(data)
    save(path, data)
    return True


SAFE = ["git status *", "git diff *", "git log *", "git show *", "git branch *", "git switch *", "git add *", "git commit *",
        "ls *", "pwd", "npm test *", "npm run *", "npx tsc *", "npx eslint *", "npx jest *", "npx vitest *", "npx playwright test *",
        "pnpm test *", "pnpm run *", "yarn test *", "yarn run *", "pytest *", "python -m pytest *", "python3 -m pytest *", "ruff *",
        "mypy *", "go test *", "go build *", "go vet *", "cargo test *", "cargo build *", "cargo check *", "dotnet test *",
        "dotnet build *", "mvn test *", "./mvnw test *", "./gradlew test *", "./gradlew build *", "flutter test *",
        "flutter analyze *", "php artisan test *", "bundle exec rspec *", "swift test *", "swift build *"]
SECRET_RULES = ["Read(.env)", "Read(.env.*)", "Read(!.env.example)", "Read(!.env.sample)", "Read(!.env.template)",
                "Read(**/*.pem)", "Read(**/*.p12)", "Read(**/id_rsa*)", "Read(**/id_ed25519*)", "Read(**/service-account*.json)"]


def claude_rules():
    o = omni_cmd()
    own = ["help", "version", "status", "next", "resume", "questions", "ask", "answer", "detail", "task", "doctor", "build",
           "packs", "lesson find", "lesson add", "lesson propose", "skill check", "scan", "save", "undo"]
    tests = [c for c in SAFE if not c.startswith(("git ", "ls", "pwd"))]
    allow = ["Bash(%s %s *)" % (o, c) for c in own]
    allow += ["Bash(%s %s -- %s)" % (o, w, c) for w in ("prove *", "baseline", "baseline --compare") for c in tests]
    return {"allow": allow + ["Bash(%s)" % c for c in SAFE],
            "ask": ["Bash(%s %s *)" % (o, c) for c in ("approve", "set", "remove", "update", "skill add")] + ["Bash(git push *)"],
            "deny": SECRET_RULES}


def tool_settings(tools, notes):
    py = python_cmd()
    if "claude" in tools:
        def ch(d):
            unclaude(d)
            d.setdefault(*SKILL_ROOM)
            p = d.setdefault("permissions", {})
            for k, rules in claude_rules().items():
                have = p.setdefault(k, [])
                have += [r for r in rules if r not in have]
            d.setdefault("hooks", {}).setdefault("PreToolUse", []).append(
                {"matcher": "Bash", "hooks": [{"type": "command", "timeout": 15,
                 "command": '%s "${CLAUDE_PROJECT_DIR}/%s/omni.py" guard --tool claude' % (py, KIT_NAME)}]})
        merge_json(".claude/settings.local.json", ch, notes)
    if "cursor" in tools:
        def cu(d):
            uncursor(d)
            d.setdefault("version", 1)
            d.setdefault("hooks", {}).setdefault("beforeShellExecution", []).append(
                {"command": "%s %s/omni.py guard --tool cursor" % (py, KIT_NAME), "timeout": 15})
        merge_json(".cursor/hooks.json", cu, notes)
        if not tracked(".cursorignore"):
            from .common import SECRET_FILES, SECRET_OK
            put_block(os.path.join(ROOT, ".cursorignore"), "\n".join(SECRET_FILES + ["!" + x for x in SECRET_OK]), "#")
    if "antigravity" in tools:
        def ag(d):
            d["omniwright-guard"] = {"PreToolUse": [{"matcher": "run_command", "hooks": [
                {"type": "command", "command": "%s %s/omni.py guard --tool antigravity" % (py, KIT_NAME), "timeout": 15}]}]}
        merge_json(".agents/hooks.json", ag, notes)


def unclaude(d):
    if d.get(SKILL_ROOM[0]) == SKILL_ROOM[1]:
        del d[SKILL_ROOM[0]]
    p = d.get("permissions", {})
    for k in ("allow", "ask", "deny"):
        ours = set(load(RECORD, {}).get("claude_rules", {}).get(k, []))
        if k in p:
            p[k] = [r for r in p[k] if r not in ours]
            if not p[k]:
                del p[k]
    if "permissions" in d and not p:
        del d["permissions"]
    _unhook(d, "PreToolUse")


def uncursor(d):
    _unhook(d, "beforeShellExecution")


def _unhook(d, event):
    h = d.get("hooks", {})
    if event in h:
        h[event] = [x for x in h[event] if "omni.py" not in json.dumps(x)]
        if not h[event]:
            del h[event]
    if "hooks" in d and not h:
        del d["hooks"]


# ---- build: one master copy to every tool --------------------------------

def _fill(text):
    return text.replace("{{omni}}", omni_cmd()).replace("{{kit}}", KIT_NAME)


def skill_folders(cfg):
    """All skills switched on, as {name: folder}. A project's own version wins."""
    out = {}
    base = os.path.join(KIT, "core", "skills")
    for n in sorted(os.listdir(base)):
        out[n] = os.path.join(base, n)
    known = packs.all_packs()
    for p in cfg.get("packs", []):
        if p in known:
            folder = os.path.join(known[p]["path"], "skills")
            for n in sorted(os.listdir(folder)):
                out[n] = os.path.join(folder, n)
    own = os.path.join(PROJECT, "overrides", "skills")
    for n in sorted(os.listdir(own)) if os.path.isdir(own) else []:
        if os.path.exists(os.path.join(own, n, "SKILL.md")):
            out[n] = os.path.join(own, n)
    return out


def agent_files():
    out = {}
    for folder in (os.path.join(KIT, "core", "agents"), os.path.join(PROJECT, "overrides", "agents")):
        for f in sorted(os.listdir(folder)) if os.path.isdir(folder) else []:
            if f.endswith(".md"):
                out[f[:-3]] = os.path.join(folder, f)
    return out


def _quote(text):
    return json.dumps(text, ensure_ascii=False)


def build(quiet=False):
    cfg = config()
    tools, new = cfg["tools"], {}
    skills = skill_folders(cfg)
    homes = []
    if "claude" in tools or "cursor" in tools:
        homes.append(".claude/skills")
    if "antigravity" in tools:
        homes.append(".agents/skills")
    for name, folder in skills.items():
        must, _ = learn.skill_problems(folder, risky=False)
        if must:
            raise OmniError("Skill %s has a problem: %s" % (name, "; ".join(must)))
        for d, sub, files in os.walk(folder):
            sub[:] = [s for s in sub if s != "__pycache__"]
            for f in files:
                src = os.path.join(d, f)
                rel = os.path.relpath(src, folder).replace(os.sep, "/")
                with open(src, "rb") as h:
                    raw = h.read()
                if f.endswith(".md"):
                    text = _fill(raw.decode("utf-8"))
                    if rel == "SKILL.md":
                        text = re.sub(r"(?m)^name:.*$", "name: " + PREFIX + name, text, count=1)
                    raw = text.encode("utf-8")
                for home in homes:
                    new["%s/%s%s/%s" % (home, PREFIX, name, rel)] = raw
    for name, path in agent_files().items():
        meta, body = frontmatter(read(path))
        if meta.get("main") == "yes":
            continue
        body = _fill(body).strip() + "\n"
        edits = meta.get("edits", "none")
        own = [s.strip() for s in meta.get("skills", "").split(",") if s.strip() in skills]
        if "claude" in tools or "cursor" in tools:
            h = ["---", "name: " + PREFIX + name, "description: " + _quote(meta["description"]), "model: inherit",
                 "disallowedTools: " + ("Agent" if edits != "none" else "Agent, Edit, Write, NotebookEdit")]
            if edits == "none":
                h.append("readonly: true")
            if own:
                h += ["skills:"] + ["  - " + PREFIX + s for s in own]
            new[".claude/agents/%s%s.md" % (PREFIX, name)] = ("\n".join(h + ["---", ""]) + "\n" + body).encode("utf-8")
        if "antigravity" in tools:
            h = ["---", "name: " + PREFIX + name, "description: " + _quote(meta["description"]), "model: inherit",
                 "mainAgent: false", "subagent: true", "---", ""]
            lead = "First read these skills: %s.\n\n" % ", ".join(PREFIX + s for s in own) if own else ""
            new[".agents/agents/%s%s.md" % (PREFIX, name)] = ("\n".join(h) + "\n" + lead + body).encode("utf-8")
    rec = load(RECORD, {})
    old, kept = rec.get("files", {}), []
    for rel, h in old.items():
        p = os.path.join(ROOT, rel)
        if rel not in new and os.path.exists(p) and file_hash(p) == h:
            os.remove(p)
            _tidy(os.path.dirname(p))
    files = {}
    for rel, raw in new.items():
        p = os.path.join(ROOT, rel)
        if os.path.exists(p) and file_hash(p) != old.get(rel):
            with open(p, "rb") as h:
                if h.read() != raw:
                    kept.append(rel)
                    shutil.copy2(p, p + ".before-omniwright")
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "wb") as h:
            h.write(raw)
        files[rel] = file_hash(p)
    instructions = _fill(read(os.path.join(KIT, "core", "instructions.md")))
    write(os.path.join(PROJECT, "instructions.md"), instructions)
    _instructions(cfg, instructions)
    rec.update({"files": files, "built": now(), "version": read(os.path.join(KIT, "VERSION")).strip(), "claude_rules": claude_rules(),
                "tools": tools, "sharing": cfg["sharing"]})
    save(RECORD, rec)
    n_agents = len([a for a in agent_files().values() if frontmatter(read(a))[0].get("main") != "yes"])
    if not quiet:
        say("Built %d helper agents and %d skills for: %s" % (n_agents, len(skills), ", ".join(tools)))
        for k in kept:
            say("  %s had been edited by hand. Your version is saved next to it, ending in .before-omniwright" % k)
    return n_agents, len(skills)


def _instructions(cfg, text):
    tools = cfg["tools"]
    p = lambda *x: os.path.join(ROOT, *x)  # noqa: E731
    if cfg["sharing"] == "team":
        for f in ("CLAUDE.local.md",):
            strip_block(p(f))
        for f in (".cursor/rules/omniwright.mdc", ".agents/rules/omniwright.md"):
            if os.path.exists(p(f)):
                os.remove(p(f))
        put_block(p("AGENTS.md"), text)
        if "claude" in tools:
            where, imp = ("CLAUDE.md", "@AGENTS.md")
            if not os.path.exists(p("CLAUDE.md")) and os.path.exists(p(".claude", "CLAUDE.md")):
                where, imp = (".claude/CLAUDE.md", "@../AGENTS.md")
            if os.path.realpath(p(where)) != os.path.realpath(p("AGENTS.md")):
                outside = re.sub(re.escape(START) + ".*?" + re.escape(END), "", read(p(where), ""), flags=re.S)
                if not re.search(r"(?m)^\s*(?:[-*]\s*)?@(?:\.\.?/)?AGENTS\.md\b", outside):
                    put_block(p(where), imp)
        return
    for f in ("AGENTS.md", "CLAUDE.md", ".claude/CLAUDE.md"):
        strip_block(p(f))
    if "claude" in tools:
        extra = "@AGENTS.md\n" if os.path.exists(p("AGENTS.md")) and not os.path.exists(p("CLAUDE.md")) and not os.path.exists(p(".claude", "CLAUDE.md")) else ""
        put_block(p("CLAUDE.local.md"), extra + "@%s/project/instructions.md" % KIT_NAME)
    if "cursor" in tools:
        write(p(".cursor", "rules", "omniwright.mdc"), "---\ndescription: Omniwright team rules\nalwaysApply: true\n---\n\n" + text)
    if "antigravity" in tools:
        write(p(".agents", "rules", "omniwright.md"), "---\ntrigger: always_on\ndescription: \"Omniwright team rules\"\n---\n\n" + text)


def _tidy(folder):
    while os.path.isdir(folder) and os.path.realpath(folder) != os.path.realpath(ROOT) and not os.listdir(folder):
        os.rmdir(folder)
        folder = os.path.dirname(folder)


def ignore_lines(cfg):
    pre = "/" + git("rev-parse", "--show-prefix", check=False).strip()
    base = [".claude/agents/%s*" % PREFIX, ".claude/skills/%s*" % PREFIX, ".agents/agents/%s*" % PREFIX, ".agents/skills/%s*" % PREFIX]
    for f in (".claude/settings.local.json", ".cursor/hooks.json", ".agents/hooks.json", ".cursorignore"):
        if not tracked(f):
            base.append(f)
    if cfg["sharing"] == "me":
        base += [KIT_NAME + "/", "CLAUDE.local.md", ".cursor/rules/omniwright.mdc", ".agents/rules/omniwright.md"]
    return [pre + b for b in base] + ["*.before-omniwright"]


def git_side(cfg, notes):
    put_block(git_path("info/exclude"), "\n".join(ignore_lines(cfg)), "#")
    if git("config", "core.hooksPath", check=False).strip():
        notes.append("This project manages its own git hooks, so the password check was not added to commits. Agents still run: %s scan --staged" % omni_cmd())
        return
    path = git_path("hooks/pre-commit")
    if os.path.exists(path) and "omni.py" not in read(path):
        notes.append("There is already a pre-commit hook, so it was left alone. Agents still run: %s scan --staged" % omni_cmd())
        return
    rel = os.path.relpath(KIT, git_top()).replace(os.sep, "/")
    write(path, "#!/bin/sh\n# Added by Omniwright: looks for passwords before a commit\n[ -f \"%s/omni.py\" ] || exit 0\nexec %s \"%s/omni.py\" scan --staged\n" % (rel, python_cmd(), rel))
    os.chmod(path, os.stat(path).st_mode | stat.S_IXUSR | stat.S_IXGRP | stat.S_IXOTH)


# ---- setup ---------------------------------------------------------------

def _force_remove(folder):
    def fix(fn, path, _):
        os.chmod(path, stat.S_IWRITE)
        fn(path)
    if sys.version_info >= (3, 12):
        shutil.rmtree(folder, onexc=fix)
    else:
        shutil.rmtree(folder, onerror=fix)


def _unlink_core(sure):
    """A cloned kit carries its own .git. Remove it, so this project can never push to the core."""
    own = os.path.join(KIT, ".git")
    if not os.path.exists(own):
        return
    dirty = git("status", "--porcelain", cwd=KIT).strip()
    remote = git("remote", cwd=KIT).strip()
    ahead = git("log", "--branches", "--not", "--remotes", "--oneline", cwd=KIT, check=False).strip() if remote else "yes"
    if dirty or not remote or ahead or not os.path.isdir(own):
        raise OmniError("The %s folder is a git repository with work that exists only here. Is this your core repository? "
                        "Leave it where it is and run: %s %s setup --project <path of your project>" % (KIT_NAME, python_cmd(), os.path.join(KIT, "omni.py")))
    if not sure and tty_ask("This %s folder came from git. Is it a copy for this project, and NOT your core repository?" % KIT_NAME, ["yes", "no"], "no") != "yes":
        raise OmniError("Nothing changed. If %s is a copy for the project in %s, run setup again with --unlink. "
                        "If it is your core repository, leave it and run: setup --project <path of your project>" % (KIT, ROOT))
    _force_remove(own)
    say("Removed the link to the core repository from this copy.")


def _safe_place():
    home = os.path.realpath(os.path.expanduser("~"))
    here = os.path.realpath(ROOT)
    bad = {home, os.path.dirname(home), os.path.realpath(os.sep)} | {os.path.join(home, x) for x in ("Desktop", "Downloads", "Documents")}
    if here in bad or os.path.dirname(here) == here:
        raise OmniError("%s is not a project folder. Put the %s folder inside your project, or run setup with --project <path>." % (here, KIT_NAME))
    if os.path.exists(os.path.join(ROOT, "core", "instructions.md")) and os.path.exists(os.path.join(ROOT, "omni.py")):
        raise OmniError("This is inside another copy of the kit. Put it inside your project instead.")


def looks_old():
    ignore = {KIT_NAME, ".git", ".gitignore", ".gitattributes", "README.md", "readme.md", "LICENSE", "LICENSE.md", ".DS_Store",
              ".claude", ".cursor", ".agents", ".cursorignore", "AGENTS.md", "CLAUDE.md", "CLAUDE.local.md", ".vscode", ".idea"}
    return any(f not in ignore for f in os.listdir(ROOT))


def copy_to(target):
    target = os.path.abspath(os.path.expanduser(target))
    if not os.path.isdir(target):
        raise OmniError("There is no folder %s" % target)
    dest = os.path.join(target, "omniwright")
    if os.path.exists(dest):
        raise OmniError("%s already exists. To renew it, run inside the project: update --from %s" % (dest, KIT))
    shutil.copytree(KIT, dest, ignore=lambda d, names: [n for n in names if n in NOT_COPIED])
    return dest


def setup(a):
    if a.project:
        dest = copy_to(a.project)
        args = [sys.executable, os.path.join(dest, "omni.py"), "setup"] + a.passed
        return subprocess.call(args)
    _safe_place()
    first = not installed()
    if first:
        _unlink_core(a.unlink)
        mode = a.mode or tty_ask("Is this a new or an old project?", ["new", "old"], "old" if looks_old() else "new")
    else:
        mode = config()["mode"]
    if not git_top():
        if mode == "old" and not a.init_git and tty_ask("This project has no git. Create it here, so work can be undone?", ["yes", "no"], "no") != "yes":
            raise OmniError("This project has no git, so nothing could be undone. Ask the user, then run setup again with --init-git")
        git("init", "-q")
        say("Created git in this folder.")
    py = find_python()
    os.makedirs(PROJECT, exist_ok=True)
    local = load(os.path.join(PROJECT, "local.json"), {})
    local.update({"person": local.get("person") or person(), "python": py})
    save(os.path.join(PROJECT, "local.json"), local)
    if first:
        sharing = a.sharing or tty_ask("Who should see the Omniwright files?", ["me", "team"], "me" if mode == "old" else "team")
        allowed = "yes" if mode == "new" else (a.ai_allowed or tty_ask("May AI tools read this code? For company or client code, ask first", ["yes", "no", "unknown"], "unknown"))
        cfg = {"version": read(os.path.join(KIT, "VERSION")).strip(), "mode": mode, "sharing": sharing, "ai_allowed": allowed,
               "tools": a.tools or list(TOOLS), "packs": [], "regulated": False, "rules_confirmed": False,
               "permissions": {"push_main": False, "deploy": False, "spend": False, "delete_data": False, "message_people": False},
               "approved": None, "commands": {}, "created": now()}
        save_config(cfg)
        base = os.path.join(KIT, "core", "templates")
        for f in os.listdir(base):
            if f == "map.md" and mode == "new":
                continue
            dest = os.path.join(PROJECT, f)
            if not os.path.exists(dest):
                write(dest, _fill(read(os.path.join(base, f))))
    cfg = config()
    if a.tools:
        cfg["tools"] = a.tools
    if a.sharing:
        cfg["sharing"] = a.sharing
    save_config(cfg)
    notes, off, topics = [], [], []
    if first and cfg["ai_allowed"] != "no":
        found = packs.detect()
        known = packs.all_packs()
        topics = [n for n, s, _ in found if s == "fits" and known[n]["group"] == "topics"]
        cfg["packs"] = sorted(n for n, s, _ in found if s == "fits" and n not in topics)
        save_config(cfg)
        off = ["%s (%s)" % (n, why) for n, s, why in found if s == "too old"]
    build()
    tool_settings(cfg["tools"], notes)
    git_side(cfg, notes)
    from . import work
    work.write_status()
    say("Project: %s (%s project)" % (ROOT, cfg["mode"]))
    say("Seen by: " + ("only you" if cfg["sharing"] == "me" else "the whole team, through git"))
    say("Packs on: " + (", ".join(cfg["packs"]) or "none yet, they are chosen with the plan"))
    if topics:
        say("Also found, switched on when that part is worked on: " + ", ".join(topics))
    for o in off:
        say("Pack kept off: " + o)
    for n in notes:
        say("Note: " + n)
    say()
    bad = doctor(short=True)
    say()
    if bad:
        say("Fix the lines marked PROBLEM, then run: %s doctor" % omni_cmd())
        return 1
    if cfg["mode"] == "old" and cfg["ai_allowed"] != "yes":
        say("STOP: confirm that AI tools may read this code. Then run: %s set ai-allowed yes" % omni_cmd())
    say("Keep your laptop awake and plugged in while the agents work. If it sleeps, they stop.")
    say("Ready. Close and reopen your AI tool in this folder, then say: Omniwright health check")
    return 0


# ---- health check --------------------------------------------------------

def core_changes():
    known = load(MANIFEST, {})
    out = []
    for rel, h in known.items():
        p = os.path.join(KIT, rel)
        if rel.startswith("tests/") and not os.path.exists(p):
            continue
        if not os.path.exists(p):
            out.append(rel + " (missing)")
        elif file_hash(p) != h:
            out.append(rel + " (changed)")
    return out


def doctor(short=False):
    bad = [0]

    def row(ok, text, fix=""):
        if not ok:
            bad[0] += 1
        if not ok or not short:
            say("%s  %s%s" % ("OK     " if ok else "PROBLEM", text, "" if ok or not fix else "\n         Fix: " + fix))

    def warn(text):
        say("NOTE     " + text)

    o = omni_cmd()
    row(find_python()[0] != '"', "Python can be started with a short command", "Install Python 3.8 or newer and tick 'Add to PATH'")
    row(bool(git_top()), "Git works in this project", "Run: git init")
    row(not os.path.exists(os.path.join(KIT, ".git")), "This copy is not linked to the core repository", "Run: %s setup" % o)
    changed = core_changes()
    row(bool(load(MANIFEST, {})), "The list of core files is present", "Copy a fresh kit and run update")
    if changed:
        warn("Core files changed in this copy: %s. Put your own changes in %s/project/overrides instead." % (", ".join(changed[:6]), KIT_NAME))
    if not installed():
        row(False, "Setup has been run", "Run: %s setup" % o)
        return bad[0]
    cfg, rec = config(), load(RECORD, {})
    files = rec.get("files", {})
    missing = [f for f in files if not os.path.exists(os.path.join(ROOT, f))]
    edited = [f for f in files if f not in missing and file_hash(os.path.join(ROOT, f)) != files[f]]
    row(bool(files) and not missing, "All agent and skill files are in place (%d files)" % len(files),
        "Missing: %s. Run: %s build" % (", ".join(missing[:4]) or "all", o))
    row(not edited, "Nobody edited the generated files", "%s. Run: %s build" % (", ".join(edited[:4]), o))
    agents = len([a for a in agent_files().values() if frontmatter(read(a))[0].get("main") != "yes"])
    row(agents >= 19, "19 helper agents, plus the Orchestrator as your main chat", "Copy a fresh kit and run update")
    broken = [n for n, f in skill_folders(cfg).items() if learn.skill_problems(f, risky=False)[0]]
    row(not broken, "%d skills are readable" % len(skill_folders(cfg)), ", ".join(broken))
    if cfg["sharing"] == "team":
        text = read(os.path.join(ROOT, "AGENTS.md"), "")
        row(START in text, "AGENTS.md has the team rules", "Run: %s build" % o)
        row(len(text.encode("utf-8")) < 24000, "AGENTS.md is short enough for Antigravity", "Shorten the project's own part of AGENTS.md to stay under 24,000 bytes")
    else:
        need = {"claude": "CLAUDE.local.md", "cursor": ".cursor/rules/omniwright.mdc", "antigravity": ".agents/rules/omniwright.md"}
        gone = [need[t] for t in cfg["tools"] if not os.path.exists(os.path.join(ROOT, need[t]))]
        row(not gone, "Team rules are in your personal files", "Missing: %s. Run: %s build" % (", ".join(gone), o))
    sample = {"claude": '{"tool_input":{"command":"rm -rf /"}}', "cursor": '{"command":"rm -rf /"}',
              "antigravity": '{"toolCall":{"args":{"CommandLine":"rm -rf /"}}}'}
    row(all('"deny"' in guard.hook(t, sample[t]) for t in TOOLS), "The guard stops dangerous commands")
    for t, f in (("claude", ".claude/settings.local.json"), ("cursor", ".cursor/hooks.json"), ("antigravity", ".agents/hooks.json")):
        if t in cfg["tools"] and "omni.py" not in read(os.path.join(ROOT, f), ""):
            warn("The guard is not connected in %s (%s)." % (t, f))
    if git_top():
        try:
            undo.snapshot_tree()
            row(True, "Undo can save this project")
        except OmniError as e:
            row(False, "Undo can save this project", str(e))
        if cfg["sharing"] == "me" and git("ls-files", "--", KIT_NAME, check=False).strip():
            warn("The %s folder is already in git, so your team can see it." % KIT_NAME)
        if git("submodule", "status", check=False).strip():
            warn("This project has git submodules. Undo does not cover files inside them.")
    row(cfg["mode"] == "new" or cfg["ai_allowed"] == "yes", "Someone confirmed that AI tools may read this code",
        "Ask the user, then run: %s set ai-allowed yes" % o) if not short else None
    skills = skill_folders(cfg)
    size = sum(len(frontmatter(read(os.path.join(f, "SKILL.md")))[0].get("description", "")) + len(n) for n, f in skills.items())
    size += sum(len(frontmatter(read(f))[0].get("description", "")) for f in agent_files().values())
    if size / 4 > 6000:
        warn("Many skills are on, so a tool may leave some out of its list. Turn packs off that are not needed now: %s packs remove <name>" % o)
    cmds = cfg.get("commands", {})
    if not short:
        if not cmds:
            warn("No test command saved yet. After the study or plan, run: %s set test \"<command>\"" % o)
        for k, c in cmds.items():
            say("INFO     %s command: %s" % (k, c))
        say("\n%s" % ("All good." if not bad[0] else "%d problem(s) found. Do not start work until they are fixed." % bad[0]))
    elif not bad[0]:
        say("Health check: all good (%d helper agents, %d skills)." % (agents, len(skills)))
    return bad[0]


# ---- update and remove ---------------------------------------------------

def update(source, yes):
    source = os.path.abspath(os.path.expanduser(source))
    if not os.path.exists(os.path.join(source, "omni.py")) or not os.path.exists(os.path.join(source, "VERSION")):
        raise OmniError("%s is not an Omniwright folder." % source)
    if os.path.realpath(source) == os.path.realpath(KIT):
        raise OmniError("That is this same folder. Download the new version somewhere else first.")
    config()
    old, new = read(os.path.join(KIT, "VERSION")).strip(), read(os.path.join(source, "VERSION")).strip()
    say("Version %s to %s. Your project notes, answers, lessons and overrides stay." % (old, new))
    if not yes and tty_ask("Continue?", ["yes", "no"], "no") != "yes":
        say("Nothing changed. Add --yes to continue.")
        return 1
    backup = os.path.join(PROJECT, "backup-" + old + "-" + re.sub(r"\D", "", now()))
    for part in CORE_PARTS + CORE_FILES:
        s, d = os.path.join(source, part), os.path.join(KIT, part)
        if os.path.exists(d):
            os.makedirs(backup, exist_ok=True)
            shutil.move(d, os.path.join(backup, part))
        if os.path.isdir(s):
            shutil.copytree(s, d, ignore=lambda x, names: [n for n in names if n in NOT_COPIED])
        elif os.path.exists(s):
            shutil.copy2(s, d)
    cfg = config()
    cfg["version"] = new
    save_config(cfg)
    say("The old version is in %s" % os.path.relpath(backup, ROOT))
    return subprocess.call([sys.executable, os.path.join(KIT, "omni.py"), "setup"])


def remove(yes, folder):
    config()
    rec = load(RECORD, {})
    if not yes and tty_ask("Take Omniwright out of this project? Your own code stays", ["yes", "no"], "no") != "yes":
        say("Nothing changed. Add --yes to continue.")
        return 1
    kept = []
    for rel, h in rec.get("files", {}).items():
        p = os.path.join(ROOT, rel)
        if os.path.exists(p):
            if file_hash(p) == h:
                os.remove(p)
                _tidy(os.path.dirname(p))
            else:
                kept.append(rel)
    for f in ("AGENTS.md", "CLAUDE.md", ".claude/CLAUDE.md", "CLAUDE.local.md"):
        strip_block(os.path.join(ROOT, f))
    for f in (".cursor/rules/omniwright.mdc", ".agents/rules/omniwright.md"):
        if os.path.exists(os.path.join(ROOT, f)):
            os.remove(os.path.join(ROOT, f))
            _tidy(os.path.dirname(os.path.join(ROOT, f)))
    strip_block(os.path.join(ROOT, ".cursorignore"), "#")
    for f, fn in ((".claude/settings.local.json", unclaude), (".cursor/hooks.json", uncursor),
                  (".agents/hooks.json", lambda d: d.pop("omniwright-guard", None))):
        p = os.path.join(ROOT, f)
        if os.path.exists(p) and not tracked(f):
            try:
                d = json.loads(read(p))
            except ValueError:
                kept.append(f)
                continue
            fn(d)
            if d in ({}, {"version": 1}):
                os.remove(p)
                _tidy(os.path.dirname(p))
            else:
                save(p, d)
    if git_top():
        strip_block(git_path("info/exclude"), "#")
        hook = git_path("hooks/pre-commit")
        if os.path.exists(hook) and "Added by Omniwright" in read(hook):
            os.remove(hook)
        undo.drop_all()
    os.remove(RECORD)
    say("Omniwright is out of this project. Your code was not changed.")
    for k in kept:
        say("Left in place because it was edited: " + k)
    if folder:
        _force_remove(KIT)
        say("The %s folder, with its notes and lessons, is deleted." % KIT_NAME)
    else:
        say("You can now delete the %s folder. It still holds the notes and lessons." % KIT_NAME)
    return 0


# ---- for the owner of the core -------------------------------------------

def catalogue():
    """The list of all skills, made from the skills themselves so that it is never wrong."""
    def rows(folder):
        out = []
        for n in sorted(os.listdir(folder)):
            meta, _ = frontmatter(read(os.path.join(folder, n, "SKILL.md")))
            text = re.split(r"\.? (?=Use (?:for|when|before|after|while|at|in|to|it|only|this|whenever)\b)", meta.get("description", ""))[0]
            if len(text) > 260:
                text = re.split(r"(?<=[a-z)])\. ", text)[0]
            out.append("| `%s` | %s |" % (n, text.rstrip(".").replace("|", "/")))
        return out
    known = packs.all_packs()
    base = os.path.join(KIT, "core", "skills")
    total = len(os.listdir(base)) + sum(len(os.listdir(os.path.join(p["path"], "skills"))) for p in known.values())
    text = ["# All skills", "", "This list is made by `omni.py release`. Do not edit it by hand.", "",
            "**%d skills:** %d always on, the others in %d packs that are switched on when needed." % (total, len(os.listdir(base)), len(known)), "",
            "## Always on", "", "| Skill | What it teaches the agents |", "|---|---|"] + rows(base)
    for group, title in packs.GROUPS:
        text += ["", "## " + title]
        for n, p in known.items():
            if p["group"] == group:
                text += ["", "### %s (`%s`)" % (p["title"], n), "", "| Skill | What it teaches the agents |", "|---|---|"] + rows(os.path.join(p["path"], "skills"))
    return "\n".join(text) + "\n"


def release():
    """Check every agent and skill, then record what the core contains."""
    if installed():
        raise OmniError("This is a project. Releases are made in the core repository only.")
    problems = []
    folders = [os.path.join(KIT, "core", "skills", n) for n in sorted(os.listdir(os.path.join(KIT, "core", "skills")))]
    names = set()
    for p in packs.all_packs().values():
        base = os.path.join(p["path"], "skills")
        folders += [os.path.join(base, n) for n in sorted(os.listdir(base))]
    for f in folders:
        must, _ = learn.skill_problems(f, risky=False)
        n = os.path.basename(f)
        if n in names:
            must.append("there are two skills with this name")
        names.add(n)
        problems += ["%s: %s" % (n, m) for m in must]
    for n, f in agent_files().items():
        meta, body = frontmatter(read(f))
        if not meta.get("description") or len(body) < 200:
            problems.append("agent %s: needs a description and instructions" % n)
        for s in filter(None, [x.strip() for x in meta.get("skills", "").split(",")]):
            if s not in names:
                problems.append("agent %s: uses a skill that does not exist (%s)" % (n, s))
    if len(agent_files()) != AGENTS:
        problems.append("expected %d agents, found %d" % (AGENTS, len(agent_files())))
    if problems:
        raise OmniError("Not released:\n  - " + "\n  - ".join(problems))
    learn.index()
    write(os.path.join(KIT, "SKILLS.md"), catalogue())
    out = {}
    for part in CORE_PARTS:
        for d, sub, files in os.walk(os.path.join(KIT, part)):
            sub[:] = sorted(s for s in sub if s != "__pycache__")
            for f in sorted(files):
                p = os.path.join(d, f)
                if p != MANIFEST:
                    out[os.path.relpath(p, KIT).replace(os.sep, "/")] = file_hash(p)
    out["omni.py"] = file_hash(os.path.join(KIT, "omni.py"))
    save(MANIFEST, out)
    say("Checked %d agents and %d skills. Recorded %d core files for version %s." % (AGENTS, len(folders), len(out), read(os.path.join(KIT, "VERSION")).strip()))
