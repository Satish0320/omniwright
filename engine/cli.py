"""The command line. Every command works the same on Windows, Mac and Linux."""
import argparse
import os
import sys

from . import guard, install, learn, packs, undo, work
from .common import OmniError, config, lock, omni_cmd, reexec_utf8, save_config, say

HELP = """Omniwright {version}

For you
  setup                       Put Omniwright into this project
  status                      What is done, in progress, next and waiting for you
  questions                   What the agents need you to answer
  undo T-003                  Put one task's files back as they were before it
  undo --list                 Show all restore points
  doctor                      Health check
  resume                      Where to continue after a limit or a crash
  packs list                  Technology, topic and industry packs
  update --from <folder>      Move to a newer version
  remove                      Take Omniwright out of this project

For the agents
  task add | start | note | submit | review | files | need | reopen | unpark | drop | show
  prove T-001 -- <command>    Run a check and keep the result
  next                        Tasks that can start now
  ask | answer | detail | approve | set
  baseline [--compare] -- <command>
  lesson add | find | propose
  skill check | add
  scan [--staged] [paths]     Look for passwords and keys
  packs suggest [words]       Which packs fit a wish, or the written plan
  packs add | remove <names>  Switch packs on or off

For the owner of the core
  lesson accept <file>        Add an approved lesson to the shared memory
  release                     Check everything and record a new version

Add --help after any command for details."""


def parser():
    p = argparse.ArgumentParser(prog="omni.py", add_help=False)
    s = p.add_subparsers(dest="cmd")

    def cmd(name, *args, **kw):
        c = s.add_parser(name, **kw)
        for a in args:
            c.add_argument(*a[0], **a[1])
        return c

    A = lambda *n, **k: (n, k)  # noqa: E731
    cmd("help")
    cmd("version")
    cmd("setup", A("--project"), A("--new", dest="mode", action="store_const", const="new"),
        A("--old", dest="mode", action="store_const", const="old"), A("--sharing", choices=["me", "team"]),
        A("--tools", type=lambda v: [t.strip() for t in v.split(",") if t.strip()]), A("--ai-allowed", choices=["yes", "no", "unknown"]),
        A("--init-git", action="store_true"), A("--unlink", action="store_true"))
    cmd("build")
    cmd("doctor")
    cmd("status")
    cmd("next")
    cmd("resume")
    cmd("questions")
    cmd("ask", A("text"), A("--why"), A("--option", action="append", default=[]), A("--suggest"),
        A("--blocks", action="append", default=[]), A("--affects", action="append", default=[]))
    cmd("answer", A("id", nargs="?"), A("text", nargs="?"), A("--accept-suggestions", action="store_true"))
    cmd("detail", A("text"), A("--why"))
    cmd("approve", A("words"))
    cmd("set", A("name", choices=["ai-allowed", "test", "build", "run", "lint", "regulated", "rules-confirmed", "allow", "forbid"]), A("value"))
    t = s.add_parser("task").add_subparsers(dest="sub")
    x = t.add_parser("add")
    x.add_argument("title")
    x.add_argument("--agent", required=True)
    x.add_argument("--kind", choices=["study", "plan", "build", "test", "docs"], default="build")
    x.add_argument("--files", nargs="+", default=[])
    x.add_argument("--needs", nargs="+", default=[])
    x.add_argument("--waits", nargs="+", default=[])
    x.add_argument("--done-when")
    x.add_argument("--sensitive", action="store_true")
    x = t.add_parser("start")
    x.add_argument("id")
    x.add_argument("--files", nargs="+")
    x = t.add_parser("note")
    x.add_argument("id")
    x.add_argument("text")
    t.add_parser("submit").add_argument("id")
    x = t.add_parser("review")
    x.add_argument("id")
    x.add_argument("result", choices=["pass", "fail"])
    x.add_argument("--by", required=True)
    x.add_argument("--note", default="")
    for n in ("files", "need"):
        x = t.add_parser(n)
        x.add_argument("id")
        x.add_argument("items", nargs="+")
    for n in ("reopen", "unpark", "drop"):
        x = t.add_parser(n)
        x.add_argument("id")
        x.add_argument("--note", default="")
    t.add_parser("show").add_argument("id", nargs="?")
    cmd("prove", A("id"), A("--manual"), A("run", nargs=argparse.REMAINDER))
    cmd("baseline", A("--compare", action="store_true"), A("run", nargs=argparse.REMAINDER))
    cmd("undo", A("id", nargs="?"), A("--list", action="store_true"), A("--all-files", action="store_true"))
    cmd("save", A("label"))
    x = s.add_parser("packs")
    x.add_argument("sub", choices=["list", "detect", "suggest", "add", "remove"], nargs="?", default="list")
    x.add_argument("names", nargs="*")
    x.add_argument("--anyway", action="store_true")
    t = s.add_parser("lesson").add_subparsers(dest="sub")
    x = t.add_parser("add")
    for n in ("applies", "problem", "cause", "fix"):
        x.add_argument("--" + n, required=True)
    x.add_argument("--proof")
    t.add_parser("find").add_argument("words", nargs="+")
    t.add_parser("propose").add_argument("id")
    t.add_parser("accept").add_argument("file")
    t = s.add_parser("skill").add_subparsers(dest="sub")
    t.add_parser("check").add_argument("path")
    x = t.add_parser("add")
    x.add_argument("path")
    x.add_argument("--approved", default="")
    x.add_argument("--source", default="")
    cmd("scan", A("--staged", action="store_true"), A("paths", nargs="*"))
    cmd("guard", A("--tool", choices=["claude", "cursor", "antigravity"], required=True))
    cmd("update", A("--from", dest="source", required=True), A("--yes", action="store_true"))
    cmd("remove", A("--yes", action="store_true"), A("--delete-folder", action="store_true"))
    cmd("release")
    return p


def _tail(run):
    run = run[1:] if run[:1] == ["--"] else run
    return run[0] if len(run) == 1 else run


def set_value(name, value):
    with lock():
        cfg = config()
        yes = value.lower() in ("yes", "true", "on")
        if name == "ai-allowed":
            cfg["ai_allowed"] = "yes" if yes else "no"
        elif name in ("regulated", "rules-confirmed"):
            cfg[name.replace("-", "_")] = yes
        elif name in ("allow", "forbid"):
            if value not in cfg["permissions"]:
                raise OmniError("Use one of: " + ", ".join(cfg["permissions"]))
            cfg["permissions"][value] = name == "allow"
        else:
            cfg["commands"][name] = value
        save_config(cfg)
    say("Saved: %s = %s" % (name, value))


def run(argv):
    p = parser()
    if not argv or argv[0] in ("help", "-h", "--help"):
        from .common import KIT, read
        say(HELP.replace("{version}", read(os.path.join(KIT, "VERSION")).strip()))
        return 0
    if argv[0] in ("packs", "undo", "scan", "answer"):
        # Older Python versions do not accept an option before an optional name, so options go last.
        cut = argv.index("--") if "--" in argv else len(argv)
        flags = [x for x in argv[1:cut] if x.startswith("--")]
        argv = argv[:1] + [x for x in argv[1:cut] if x not in flags] + flags + argv[cut:]
    a = p.parse_args(argv)
    c, sub = a.cmd, getattr(a, "sub", None)
    if c == "version":
        from .common import KIT, read
        say(read(os.path.join(KIT, "VERSION")).strip())
    elif c == "setup":
        wrong = [t for t in (a.tools or []) if t not in install.TOOLS]
        if wrong:
            raise OmniError("Unknown tool %s. Use: %s" % (", ".join(wrong), ", ".join(install.TOOLS)))
        a.passed, skip = [], False
        for w in argv[1:]:
            if skip:
                skip = False
            elif w == "--project":
                skip = True
            elif not w.startswith("--project="):
                a.passed.append(w)
        return install.setup(a)
    elif c == "build":
        install.build()
    elif c == "doctor":
        return 1 if install.doctor() else 0
    elif c == "guard":
        return guard.run_hook(a.tool)
    elif c == "scan":
        found = guard.scan_staged() if a.staged else guard.scan_paths(a.paths or ["."])
        for f in found:
            print("Omniwright: " + f, file=sys.stderr)
        if found:
            print("Move the value to an environment setting. If this is a false alarm, ask the user.", file=sys.stderr)
        return 1 if found else 0
    elif c == "release":
        install.release()
    elif c == "packs":
        if a.sub == "list":
            packs.show()
        elif a.sub == "detect":
            config()
            for n, state, why in packs.detect():
                say("%-10s %-22s %s" % (state, n, why))
        elif a.sub == "suggest":
            config()
            packs.suggest(a.names)
        else:
            packs.change(a.sub, a.names, a.anyway)
            install.build()
    elif c == "update":
        return install.update(a.source, a.yes)
    elif c == "remove":
        return install.remove(a.yes, a.delete_folder)
    elif c == "skill" and sub == "check":
        return learn.skill_check(a.path)
    elif c == "skill" and sub == "add":
        learn.skill_add(a.path, a.approved, a.source)
    elif c == "lesson" and sub == "accept":
        learn.lesson_accept(a.file)
    else:
        config()
        return project_command(a, c, sub)
    return 0


def project_command(a, c, sub):
    if c == "status":
        work.status()
    elif c == "next":
        work.next_tasks()
    elif c == "resume":
        work.resume()
    elif c == "questions":
        work.show_questions()
    elif c == "ask":
        work.ask(a)
    elif c == "answer":
        if a.accept_suggestions:
            work.accept_suggestions()
        elif a.id and a.text:
            work.answer(a.id, a.text)
        else:
            raise OmniError("Use: answer Q-001 \"the user's answer\", or answer --accept-suggestions")
    elif c == "detail":
        work.detail(a.text, a.why)
    elif c == "approve":
        work.approve(a.words)
    elif c == "set":
        set_value(a.name, a.value)
    elif c == "prove":
        if a.run[:1] == ["--manual"]:  # allow the option after the id
            a.manual, a.run = " ".join(a.run[1:]), []
        return work.prove(a.id, _tail(a.run), a.manual)
    elif c == "baseline":
        if not a.run or a.run == ["--"]:
            raise OmniError("Give the command to run, for example: baseline -- npm test")
        return work.baseline(_tail(a.run), a.compare)
    elif c == "save":
        with lock():
            say("Restore point " + undo.make(a.label))
    elif c == "undo":
        if a.list or not a.id:
            for x in undo.points()[-30:]:
                say("%s  %s  %s" % (x["id"], x["when"], x["label"]))
            return 0
        if a.id.upper().startswith("T-"):
            safety, back, gone = work.undo_task(a.id)
        elif a.all_files:
            with lock():
                safety, back, gone = undo.restore(a.id.upper())
        else:
            raise OmniError("Going back to %s changes every file in the project. If that is what the user wants, add --all-files" % a.id)
        say("Put back %d files and removed %d new files." % (len(back), len(gone)))
        for f in (back + gone)[:20]:
            say("  " + f)
        say("Changed your mind? Run: %s undo %s --all-files" % (omni_cmd(), safety))
        say("Not covered: databases, ignored files, password files and commits already made.")
    elif c == "task":
        if sub == "add":
            work.add(a)
        elif sub == "start":
            work.start(a.id, a.files)
        elif sub == "note":
            work.note(a.id, a.text)
        elif sub == "submit":
            work.submit(a.id)
        elif sub == "review":
            work.review(a.id, a.by, a.result, a.note)
        elif sub in ("files", "need"):
            work.change(a.id, sub, files=a.items)
        elif sub in ("reopen", "unpark", "drop"):
            work.change(a.id, sub, text=a.note)
        elif sub == "show":
            for t in work._tasks():
                if not a.id or t["id"] == a.id.upper():
                    say("%s [%s] %s (%s, %s)" % (t["id"], t["state"], t["title"], t["agent"], t["kind"]))
                    if a.id:
                        for k in ("files", "needs", "waits", "done_when", "sensitive", "note", "reviews", "proofs", "log"):
                            say("  %s: %s" % (k, t.get(k)))
        else:
            raise OmniError("Use: task add, start, note, submit, review, files, need, reopen, unpark, drop or show")
    elif c == "lesson":
        if sub == "add":
            learn.lesson_add(a)
        elif sub == "find":
            learn.lesson_find(a.words)
        elif sub == "propose":
            learn.lesson_propose(a.id)
        else:
            raise OmniError("Use: lesson add, find, propose or accept")
    else:
        raise OmniError("Unknown command. Run: help")
    return 0


def main(argv):
    reexec_utf8()
    try:
        return run(argv) or 0
    except OmniError as e:
        print("Omniwright: %s" % e, file=sys.stderr)
        return 2
    except KeyboardInterrupt:
        return 130
