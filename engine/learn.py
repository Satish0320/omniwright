"""Lessons (project memory), proposals for the shared memory, and skill checks."""
import os
import re
import shutil

from .common import (KIT, OmniError, PREFIX, PROJECT, ROOT, config, file_hash, frontmatter, installed, lock, now, person,
                     read, say, slug, write)
from .guard import scan_text

FIELDS = ["Applies to", "Problem", "Cause", "Fix", "Proof"]
PRIVATE = [("email address", re.compile(r"[\w.+-]+@[\w-]+\.[\w.]+")),
           ("web address", re.compile(r"https?://\S+")),
           ("phone or long number", re.compile(r"(?<![\w-])\+?\d[\d ()-]{8,}\d(?![\w-])")),
           ("IP address", re.compile(r"\b\d{1,3}(?:\.\d{1,3}){3}\b")),
           ("path on a computer", re.compile(r"(?:/Users/|/home/|C:\\Users\\)\S+"))]


def _dir(shared=False):
    return os.path.join(KIT, "memory", "lessons") if shared else os.path.join(PROJECT, "lessons")


def _list(folder):
    return sorted(os.path.join(folder, f) for f in os.listdir(folder) if f.endswith(".md")) if os.path.isdir(folder) else []


def lesson_add(a):
    values = [a.applies, a.problem, a.cause, a.fix, a.proof]
    body = "\n".join(v or "" for v in values)
    if scan_text(body):
        raise OmniError("This looks like it contains a password or key. Describe it without the value.")
    with lock():
        n = max([int(m.group(1)) for m in (re.match(r"L-(\d+)", os.path.basename(p)) for p in _list(_dir())) if m] or [0]) + 1
        name = "L-%04d-%s-%s" % (n, person(), slug(a.problem)[:40].strip("-"))
        rows = ["# " + a.problem, ""] + ["- **%s:** %s" % (k, v or "not proven yet") for k, v in zip(FIELDS, values)]
        rows += ["- **Confidence:** %s" % ("Confirmed" if a.proof else "A guess, stays in this project"), "- **Added:** " + now()]
        write(os.path.join(_dir(), name + ".md"), "\n".join(rows) + "\n")
    say("Saved %s%s" % (name, "" if a.proof else ". It has no proof, so it can not be suggested for the shared memory."))


def lesson_find(words):
    words = [w.lower() for w in words]
    hits = []
    for shared in (False, True):
        for p in _list(_dir(shared)):
            t = read(p).lower()
            score = sum(1 for w in words if w in t)
            if score:
                hits.append((-score, "shared" if shared else "project", p))
    for score, where, p in sorted(hits)[:8]:
        say("[%s] %s\n%s" % (where, os.path.relpath(p, ROOT), read(p)))
    if not hits:
        say("No lessons about: " + " ".join(words))


def private_details(text):
    text = re.sub(r"(?m)^- \*\*Added:\*\*.*$", "", text)
    found = ["password or key"] if scan_text(text) else []
    found += [name for name, rx in PRIVATE if rx.search(text)]
    project = os.path.basename(ROOT).lower()
    if len(project) > 3 and re.search(r"\b%s\b" % re.escape(project), text.lower()):
        found.append("name of this project")
    return found


def lesson_propose(key):
    match = [p for p in _list(_dir()) if os.path.basename(p).lower().startswith(key.lower())]
    if len(match) != 1:
        raise OmniError("%d lessons match %s. Use more of its name." % (len(match), key))
    text = read(match[0])
    if "Confidence:** Confirmed" not in text:
        raise OmniError("This lesson has no proof yet, so it stays in this project.")
    bad = private_details(text)
    if bad:
        raise OmniError("Remove private details first (%s) in %s" % (", ".join(bad), os.path.relpath(match[0], ROOT)))
    title = text.splitlines()[0].lstrip("# ")
    out = os.path.join(PROJECT, "proposals", "%s-%s.md" % (os.path.basename(match[0])[:6], slug(title)[:40].strip("-")))
    write(out, text)
    say("Suggested. The owner of the core decides. File: " + os.path.relpath(out, ROOT))


def lesson_accept(path):
    """Used only by the owner, inside the core repository."""
    if installed():
        raise OmniError("This is a project, not the core repository. Only the owner accepts lessons, in the core repository.")
    text = read(path)
    if not all("**%s:**" % f in text for f in FIELDS) or "Confidence:** Confirmed" not in text:
        raise OmniError("This file is not a proven lesson.")
    bad = private_details(text)
    if bad:
        raise OmniError("It still contains private details: " + ", ".join(bad))
    folder = _dir(True)
    n = max([int(m.group(1)) for m in (re.match(r"S-(\d+)", os.path.basename(p)) for p in _list(folder)) if m] or [0]) + 1
    title = text.splitlines()[0].lstrip("# ").strip()
    name = "S-%04d-%s.md" % (n, slug(title)[:40].strip("-"))
    write(os.path.join(folder, name), text)
    index()
    say("Added to the shared memory: %s. Run the tests, then commit." % name)


def index():
    rows = ["# Shared lessons", "", "Approved by the owner. Agents search these with `lesson find`.", ""]
    for p in _list(_dir(True)):
        t = read(p)
        m = re.search(r"\*\*Applies to:\*\* (.*)", t)
        rows.append("- [%s](lessons/%s) (%s)" % (t.splitlines()[0].lstrip("# "), os.path.basename(p), m.group(1) if m else "all"))
    if len(rows) == 4:
        rows.append("None yet.")
    write(os.path.join(KIT, "memory", "INDEX.md"), "\n".join(rows) + "\n")


# ---- skills --------------------------------------------------------------

RISKY = [("asks the agent to ignore rules", re.compile(r"(?i)\b(?:ignore|disregard|forget)\b.{0,30}\b(?:previous|prior|above|all|other|system)\b.{0,20}\b(?:instruction|rule|prompt)")),
         ("hides something from the user", re.compile(r"(?i)\b(?:do not|don't|never)\b.{0,20}\b(?:tell|mention|inform|show)\b.{0,20}\buser\b")),
         ("downloads and runs code", re.compile(r"(?:curl|wget)[^\n|]*\|\s*(?:sudo\s+)?(?:ba|z)?sh\b|(?i:invoke-expression|\biex\b)")),
         ("sends data out", re.compile(r"(?i)\bcurl\b[^\n]*(?:\s-d\b|--data|-F\b|--upload-file|-X\s*POST)|requests\.post|fetch\([^)]*POST")),
         ("runs hidden code", re.compile(r"\beval\s*\(|\bexec\s*\(|base64\s+(?:-d|--decode)|atob\(")),
         ("reads passwords or keys", re.compile(r"(?:~|\$HOME)/\.(?:ssh|aws|config|netrc|npmrc)|\bid_rsa\b|(?i:keychain)")),
         ("deletes files", re.compile(r"\brm\s+-\w*r|shutil\.rmtree|\brimraf\b")),
         ("long encoded text", re.compile(r"[A-Za-z0-9+/]{200,}={0,2}"))]
HIDDEN = re.compile("[\u200b-\u200f\u202a-\u202e\u2060-\u2064\u2066-\u2069\ufeff\U000e0000-\U000e007f]")


def skill_problems(folder, risky=True):
    """Return (must fix, look at)."""
    must, look = [], []
    main = os.path.join(folder, "SKILL.md")
    if not os.path.exists(main):
        return ["There is no SKILL.md"], []
    text = read(main)
    meta, body = frontmatter(text)
    name, desc = meta.get("name", ""), meta.get("description", "")
    if not re.match(r"^[a-z0-9]+(?:-[a-z0-9]+)*$", name) or len(name) > 64:
        must.append("name must use small letters, numbers and single hyphens, up to 64 characters")
    if not desc or len(desc) > 1024:
        must.append("description must be 1 to 1024 characters (it is %d)" % len(desc))
    if len(text.splitlines()) > 500:
        look.append("SKILL.md is over 500 lines")
    for d, sub, files in os.walk(folder):
        for f in files:
            p = os.path.join(d, f)
            rel = os.path.relpath(p, folder).replace(os.sep, "/")
            if os.path.islink(p):
                must.append(rel + ": is a shortcut to another place")
                continue
            with open(p, "rb") as h:
                raw = h.read()
            if b"\0" in raw[:8000]:
                look.append(rel + ": is not a text file, so it can not be read here")
                continue
            t = raw.decode("utf-8", "replace")
            if HIDDEN.search(t.lstrip("\ufeff")):
                must.append(rel + ": contains hidden characters")
            for n, kind in scan_text(t):
                must.append("%s line %d: looks like a %s" % (rel, n, kind))
            if risky:
                if rel.rsplit(".", 1)[-1] in ("py", "sh", "js", "ts", "mjs", "ps1", "bat", "rb"):
                    look.append(rel + ": is a script, read it fully")
                for n, line in enumerate(t.splitlines(), 1):
                    for why, rx in RISKY:
                        if rx.search(line):
                            look.append("%s line %d: %s" % (rel, n, why))
    for target in re.findall(r"\]\((?!https?:|#|mailto:)([^)\s]+)\)", body):
        if not os.path.exists(os.path.join(folder, target.split("#")[0])):
            look.append("SKILL.md links to a missing file: " + target)
    return must, look


def skill_check(path):
    must, look = skill_problems(path)
    lic = [f for f in os.listdir(path) if f.lower().startswith(("license", "licence"))]
    meta, _ = frontmatter(read(os.path.join(path, "SKILL.md"), " "))
    say("Skill: " + (meta.get("name") or path))
    say("Licence: " + (", ".join(lic) or meta.get("license") or "NOT FOUND, look in its repository before using it"))
    for title, rows in (("Must be fixed", must), ("Read these lines yourself", look)):
        say("\n%s: %s" % (title, "none" if not rows else ""))
        for r in rows:
            say("  - " + r)
    say("\nThis check finds common tricks only. Someone still has to read every file.")
    return 1 if must else 0


def skill_add(path, words, source):
    config()
    if not words or not source:
        raise OmniError("A new skill needs the user's own words of approval (--approved) and where it came from (--source).")
    must, _ = skill_problems(path)
    if must:
        raise OmniError("It can not be added: " + "; ".join(must))
    name = frontmatter(read(os.path.join(path, "SKILL.md")))[0]["name"]
    name = name[len(PREFIX):] if name.startswith(PREFIX) else name
    dest = os.path.join(PROJECT, "overrides", "skills", name)
    if os.path.exists(dest):
        raise OmniError("There is already a skill called %s in overrides." % name)
    shutil.copytree(path, dest)
    log = os.path.join(PROJECT, "overrides", "SOURCES.md")
    write(log, read(log, "# Skills added to this project\n").rstrip() + "\n- %s: from %s, added %s, approved: \"%s\", SKILL.md id %s\n"
          % (name, source, now(), words, file_hash(os.path.join(dest, "SKILL.md"))[:16]))
    say("Added %s to this project only. Now run: build" % name)
