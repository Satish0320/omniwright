"""The work engine: tasks, questions, proofs, reviews, status and resume."""
import datetime
import os
import shlex
import subprocess

from . import packs, undo
from .guard import judge, scan_text
from .common import (OmniError, PROJECT, ROOT, config, git, load, lock, my_dir, norm, now, omni_cmd, overlap,
                     matches, person, read, save, save_config, say, write)

BUILDERS = ["frontend", "backend", "database", "mobile", "devops", "documentation", "designer", "tester",
            "motion", "integrations", "growth"]
CHECKERS = ["verifier", "tester", "security", "compliance"]
OTHERS = ["orchestrator", "clarifier", "memory", "scout", "planner", "architect"]
ROLES = sorted(set(BUILDERS + CHECKERS + OTHERS))
MAX_WORKING = 3
MAX_FAILS = 3
EARLY = ("study", "plan")  # allowed before the user approves the plan


def _tasks():
    return load(os.path.join(my_dir(), "tasks.json"), [])


def _questions():
    return load(os.path.join(my_dir(), "questions.json"), [])


def _save(tasks=None, questions=None):
    if tasks is not None:
        save(os.path.join(my_dir(), "tasks.json"), tasks)
    if questions is not None:
        save(os.path.join(my_dir(), "questions.json"), questions)
    write_status()


def _find(items, key, what):
    for x in items:
        if x["id"].upper() == key.upper():
            return x
    raise OmniError("There is no %s %s. Known: %s" % (what, key, ", ".join(x["id"] for x in items) or "none"))


def _next_id(items, letter):
    return "%s-%03d" % (letter, max([int(x["id"][2:]) for x in items] or [0]) + 1)


def _log(task, text):
    task.setdefault("log", []).append("%s %s" % (now(), text))


def open_questions(task, questions):
    waiting = {q["id"] for q in questions if q["state"] == "open"}
    return [q for q in task.get("waits", []) if q in waiting]


def blockers(task, tasks, questions):
    by = {t["id"]: t for t in tasks}
    out = ["answer to " + q for q in open_questions(task, questions)]
    out += [n for n in task.get("needs", []) if by.get(n, {}).get("state") != "done"]
    return out


def _blocked_by_question(qid, tasks):
    """Every task that has to wait for this answer, directly or through another task."""
    hit = {t["id"] for t in tasks if qid in t.get("waits", []) and t["state"] != "done"}
    grew = True
    while grew:
        more = {t["id"] for t in tasks if t["state"] != "done" and set(t.get("needs", [])) & hit} - hit
        grew = bool(more)
        hit |= more
    return hit


# ---- tasks ---------------------------------------------------------------

def add(a):
    with lock():
        tasks, questions = _tasks(), _questions()
        if a.agent not in ROLES:
            raise OmniError("Unknown agent %r. Use one of: %s" % (a.agent, ", ".join(ROLES)))
        for n in a.needs:
            _find(tasks, n, "task")
        for q in a.waits:
            _find(questions, q, "question")
        if a.kind == "build" and not a.files:
            raise OmniError("Say which files this task may change, for example --files \"src/login/**\"")
        if not a.done_when:
            raise OmniError("Say how we will know it works, for example --done-when \"login test passes\"")
        t = {"id": _next_id(tasks, "T"), "title": a.title, "agent": a.agent, "kind": a.kind, "state": "todo",
             "needs": [n.upper() for n in a.needs], "waits": [q.upper() for q in a.waits],
             "files": [norm(f) for f in a.files], "done_when": a.done_when, "sensitive": a.sensitive,
             "fails": 0, "reviews": {}, "proofs": [], "log": []}
        _log(t, "added")
        tasks.append(t)
        _save(tasks)
    say("Added %s (%s): %s" % (t["id"], t["agent"], t["title"]))
    on = set(config().get("packs", []))
    help_ = [n for n in packs.sounds_like(t["title"]) if n not in on]
    if help_:
        say("Packs that may help and are off: %s. Switch on with: %s packs add <name>" % (", ".join(help_), omni_cmd()))
    return t["id"]


def _branch():
    return git("symbolic-ref", "--short", "-q", "HEAD", check=False).strip()


def start(tid, files=None):
    cfg = config()
    if cfg.get("mode") == "old" and cfg.get("ai_allowed") != "yes":
        raise OmniError("Nobody has confirmed that AI tools may read this code. Ask the user, then run: "
                        "%s set ai-allowed yes" % omni_cmd())
    with lock():
        tasks, questions = _tasks(), _questions()
        t = _find(tasks, tid, "task")
        if files:
            t["files"] = [norm(f) for f in files]
        if t["state"] != "todo":
            raise OmniError("%s is %s, so it can not be started." % (t["id"], t["state"]))
        if t["kind"] not in EARLY and not cfg.get("approved"):
            raise OmniError("The user has not approved the plan yet. Show it, wait for their answer, then run: %s approve \"their words\"" % omni_cmd())
        wait = blockers(t, tasks, questions)
        if wait:
            raise OmniError("%s must wait for: %s. Pick another task with: %s next" % (t["id"], ", ".join(wait), omni_cmd()))
        busy = [x for x in tasks if x["state"] in ("working", "checking")]
        if len([x for x in busy if x["state"] == "working"]) >= MAX_WORKING:
            raise OmniError("%d tasks are already being worked on. Finish one first." % MAX_WORKING)
        for x in busy:
            for f in t["files"]:
                for g in x["files"]:
                    if overlap(f, g):
                        raise OmniError("%s may change %s, but %s is using %s. Wait for it, or use narrower paths."
                                        % (t["id"], f, x["id"], g))
        if t["kind"] not in EARLY and cfg.get("mode") == "old" and _branch() in ("main", "master", "production", "develop"):
            raise OmniError("You are on the branch %s of an existing project. Make a work branch first: git switch -c omni/%s"
                            % (_branch(), t["id"].lower()))
        t["point"] = undo.make("before %s %s" % (t["id"], t["title"]))
        t["state"], t["started"], t["proofs"], t["reviews"] = "working", now(), [], {}
        _log(t, "started, restore point %s" % t["point"])
        _save(tasks)
    say("Started %s. Restore point: %s. To go back: %s undo %s" % (t["id"], t["point"], omni_cmd(), t["id"]))
    if t["files"]:
        say("May change only: " + ", ".join(t["files"]))


def note(tid, text):
    with lock():
        tasks = _tasks()
        t = _find(tasks, tid, "task")
        t["note"], t["note_at"] = text, now()
        _log(t, "note: " + text)
        _save(tasks)
    say("Saved.")


def _run(command):
    """Run the project's own command and keep the result as proof."""
    started = datetime.datetime.now()
    line = command if isinstance(command, str) else (
        subprocess.list2cmdline(command) if os.name == "nt" else " ".join(shlex.quote(c) for c in command))
    decision, why = judge(line)
    if decision != "ok":
        raise OmniError("This command was not run. %s" % why)
    p = subprocess.run(line, shell=True, cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    out = p.stdout.decode("utf-8", "replace")
    return line, p.returncode, out, (datetime.datetime.now() - started).total_seconds()


def prove(tid, command, manual=None):
    if not manual and not command:
        raise OmniError("Give the check to run, for example: prove %s -- npm test" % tid)
    t = _find(_tasks(), tid, "task")
    if t["state"] != "working":
        raise OmniError("%s is %s. Proof is for a task that is being worked on." % (t["id"], t["state"]))
    proof = {"when": now()}
    if manual:
        proof.update({"manual": manual, "ok": True})
    else:
        line, code, out, secs = _run(command)
        tail = "\n".join(out.splitlines()[-200:])
        name = "%s-%s.txt" % (t["id"], datetime.datetime.now().strftime("%Y%m%d-%H%M%S-%f"))
        if scan_text(tail):
            tail = "(output hidden, because it looks like it contains a password or key)"
        write(os.path.join(PROJECT, "evidence", name),
              "Command: %s\nResult: %s (exit code %d)\nTime: %.1f seconds\nWhen: %s\n\n%s\n"
              % (line, "PASS" if code == 0 else "FAIL", code, secs, now(), tail))
        proof.update({"command": line, "ok": code == 0, "file": name})
        say("\n".join(out.splitlines()[-40:]))
    proof["content"] = undo.fingerprint(t["files"]) if t["files"] else ""
    with lock():
        tasks = _tasks()
        t = _find(tasks, tid, "task")
        t["proofs"].append(proof)
        _log(t, "proof %s: %s" % ("passed" if proof["ok"] else "FAILED", proof.get("command") or manual))
        _save(tasks)
    say("%s: %s" % ("PASS" if proof["ok"] else "FAIL", proof.get("command") or manual))
    return 0 if proof["ok"] else 1


def _strays(t, tasks):
    """Files changed since the task began that no active or finished task was allowed to change."""
    if not t.get("point"):
        return []
    diff = undo.changed(undo.find(t["point"])["commit"], undo.snapshot_tree())
    areas = [g for x in tasks if x.get("started") for g in x["files"]]
    return sorted(p for p in diff if not any(matches(p, g) for g in areas))


def submit(tid):
    with lock():
        tasks, questions = _tasks(), _questions()
        t = _find(tasks, tid, "task")
        if t["state"] != "working":
            raise OmniError("%s is %s, so it can not be handed in." % (t["id"], t["state"]))
        if open_questions(t, questions):
            raise OmniError("%s still waits for: %s" % (t["id"], ", ".join(open_questions(t, questions))))
        if not t["proofs"] or not t["proofs"][-1]["ok"]:
            raise OmniError("No passing proof yet. Run: %s prove %s -- <test command>" % (omni_cmd(), t["id"]))
        if t["files"] and t["proofs"][-1]["content"] != undo.fingerprint(t["files"]):
            raise OmniError("The files changed after the last proof. Run the proof again.")
        stray = _strays(t, tasks)
        if stray:
            raise OmniError("These files were changed but belong to no task: %s. Put them back, or widen the task with: "
                            "%s task files %s <paths>" % (", ".join(stray[:10]), omni_cmd(), t["id"]))
        t["state"] = "checking"
        _log(t, "handed in for checking")
        _save(tasks)
        need = _needed(t)
    say("%s is ready to be checked by: %s" % (t["id"], ", ".join(need)))


def _needed(t):
    if t["kind"] in EARLY:
        return ["verifier"]
    need = ["verifier"]
    if t.get("sensitive"):
        need.append("security")
        if config().get("regulated"):
            need.append("compliance")
    need = ["tester" if (r == "verifier" and t["agent"] == "verifier") else r for r in need]
    return [r for r in need if r != t["agent"]]


def review(tid, by, result, text):
    with lock():
        tasks = _tasks()
        t = _find(tasks, tid, "task")
        if t["state"] != "checking":
            raise OmniError("%s is %s. Only a task that was handed in can be checked." % (t["id"], t["state"]))
        if by not in CHECKERS:
            raise OmniError("Checks are done by: %s" % ", ".join(CHECKERS))
        if by == t["agent"]:
            raise OmniError("An agent can not check its own work.")
        if not text:
            raise OmniError("Say what was checked and what was found, with --note.")
        if result == "pass" and t["files"] and t["proofs"][-1]["content"] != undo.fingerprint(t["files"]):
            t["state"] = "working"
            _log(t, "files changed during checking, sent back for a new proof")
            _save(tasks)
            raise OmniError("The files changed after the proof. %s is back to working. Prove it again." % t["id"])
        t["reviews"][by] = {"result": result, "note": text, "when": now()}
        _log(t, "%s: %s, %s" % (by, result, text))
        if result == "fail":
            t["fails"] += 1
            t["note"], t["note_at"] = "Fix this first: " + text, now()
            if t["fails"] >= MAX_FAILS:
                t["state"] = "parked"
                msg = "%s failed %d times, so it is parked. Tell the user in the next update and continue with other work." % (t["id"], t["fails"])
            else:
                t["state"] = "working"
                t["reviews"] = {}
                msg = "%s goes back to %s. Attempt %d of %d." % (t["id"], t["agent"], t["fails"] + 1, MAX_FAILS)
        elif all(t["reviews"].get(r, {}).get("result") == "pass" for r in _needed(t)):
            t["state"], t["finished"] = "done", now()
            _log(t, "done")
            msg = "%s is done." % t["id"]
        else:
            left = [r for r in _needed(t) if r not in t["reviews"]]
            msg = "Recorded. Still to check: " + ", ".join(left)
        _save(tasks)
    say(msg)
    if t["state"] == "done" and t["kind"] not in EARLY:
        say("Now commit it, then run: %s next" % omni_cmd())


def change(tid, what, text=None, files=None):
    """Small corrections to a task: files, unpark, reopen, drop, wait-for."""
    with lock():
        tasks = _tasks()
        t = _find(tasks, tid, "task")
        if what == "files":
            if not files:
                raise OmniError("Give at least one path.")
            new = [norm(f) for f in files]
            for x in tasks:
                if x["id"] != t["id"] and x["state"] in ("working", "checking") and any(overlap(f, g) for f in new for g in x["files"]):
                    raise OmniError("%s is using some of these files." % x["id"])
            t["files"] = new
        elif what in ("unpark", "reopen"):
            if t["state"] != {"unpark": "parked", "reopen": "done"}[what]:
                raise OmniError("%s is %s." % (t["id"], t["state"]))
            if not text:
                raise OmniError("Say why.")
            t["state"], t["fails"], t["reviews"], t["note"], t["note_at"] = "todo", 0, {}, text, now()
        elif what == "drop":
            users = [x["id"] for x in tasks if t["id"] in x["needs"] and x["state"] != "done"]
            if users:
                raise OmniError("%s still needs it." % ", ".join(users))
            if not text:
                raise OmniError("Say why.")
            t["state"] = "dropped"
        elif what == "need":
            for f in files or []:
                n = _find(tasks, f, "task")["id"]
                if n == t["id"] or t["id"] in _chain(n, tasks):
                    raise OmniError("That would make the tasks wait for each other forever.")
                if n not in t["needs"]:
                    t["needs"].append(n)
        _log(t, "%s %s" % (what, text or ", ".join(files or [])))
        _save(tasks)
    say("%s updated: %s" % (t["id"], what))


def _chain(tid, tasks):
    by, seen, todo = {t["id"]: t for t in tasks}, set(), [tid]
    while todo:
        x = todo.pop()
        if x not in seen:
            seen.add(x)
            todo += by.get(x, {}).get("needs", [])
    return seen


def next_tasks(quiet=False):
    tasks, questions = _tasks(), _questions()
    cfg = config()
    working = [t for t in tasks if t["state"] in ("working", "checking")]
    ready = [t for t in tasks if t["state"] == "todo" and not blockers(t, tasks, questions)
             and (cfg.get("approved") or t["kind"] in EARLY)]
    used = {t["id"]: len(_dependents(t["id"], tasks)) for t in ready}
    ready.sort(key=lambda t: (-used[t["id"]], t["id"]))
    free = [t for t in ready if not any(overlap(f, g) for w in working for f in t["files"] for g in w["files"])]
    if quiet:
        return free
    for t in working:
        say("In progress: %s %s (%s, %s)" % (t["id"], t["title"], t["agent"], t["state"]))
    for t in free:
        say("Ready: %s %s (%s)" % (t["id"], t["title"], t["agent"]))
    if not working and not free:
        left = [t for t in tasks if t["state"] == "todo"]
        opened = [q for q in questions if q["state"] == "open"]
        if not tasks:
            say("No tasks yet. Plan the work first.")
        elif not left:
            say("All tasks are finished or parked. Send the final update.")
        elif not cfg.get("approved"):
            say("Waiting for the user to approve the plan.")
        elif opened:
            say("Everything left needs an answer. Send one update with the open questions, then wait. Do not guess and do not invent work.")
            say("See them with: %s questions" % omni_cmd())
        else:
            say("Everything left depends on parked or dropped tasks: " + ", ".join(t["id"] for t in left))
    return free


def _dependents(tid, tasks):
    return {t["id"] for t in tasks if tid in _chain(t["id"], tasks) - {t["id"]}}


# ---- questions -----------------------------------------------------------

def ask(a):
    with lock():
        tasks, questions = _tasks(), _questions()
        if not a.why:
            raise OmniError("Say why you are asking, with --why.")
        if a.suggest and a.option and a.suggest not in a.option:
            raise OmniError("The suggestion must be one of the options.")
        same = [q for q in questions if q["text"].strip().lower() == a.text.strip().lower()]
        if same:
            raise OmniError("Already asked as %s (%s%s)." % (same[0]["id"], same[0]["state"],
                            ": " + same[0]["answer"] if same[0].get("answer") else ""))
        q = {"id": _next_id(questions, "Q"), "text": a.text, "why": a.why, "options": a.option, "suggest": a.suggest,
             "state": "open", "shown": False, "asked": now()}
        for b in a.blocks:
            t = _find(tasks, b, "task")
            if t["state"] == "done":
                raise OmniError("%s is already done. Use --affects for finished work." % t["id"])
            t["waits"] = sorted(set(t.get("waits", []) + [q["id"]]))
            if t["state"] in ("working", "checking"):
                t["state"], t["reviews"] = "todo", {}
                _log(t, "paused, waits for " + q["id"])
        q["affects"] = [_find(tasks, x, "task")["id"] for x in a.affects]
        questions.append(q)
        _save(tasks, questions)
        held = sorted(_blocked_by_question(q["id"], tasks))
    say("Added %s. It holds: %s. Everything else continues." % (q["id"], ", ".join(held) or "nothing yet"))
    return q["id"]


def show_questions():
    with lock():
        tasks, questions = _tasks(), _questions()
        opened = [q for q in questions if q["state"] == "open"]
        opened.sort(key=lambda q: (-len(_blocked_by_question(q["id"], tasks)), q["id"]))
        for q in opened:
            q["shown"] = True
        if opened:
            _save(tasks, questions)
    if not opened:
        say("No open questions.")
        return
    say("Show these to the user, in this order:\n")
    for q in opened:
        say("%s. %s" % (q["id"], q["text"]))
        say("   Why I'm asking: " + q["why"])
        if q["options"]:
            say("   Options: " + " | ".join("%s) %s" % (chr(65 + i), o) for i, o in enumerate(q["options"])))
        if q["suggest"]:
            say("   My suggestion: %s (I will not start until you choose)" % q["suggest"])
        held = [t for t in tasks if t["id"] in _blocked_by_question(q["id"], tasks)]
        say("   Waiting for this: " + (", ".join(t["title"] for t in held) or "nothing"))
        say()


def _record_answer(q, text, tasks):
    q["state"], q["answer"], q["answered"] = "answered", text, now()
    path = os.path.join(PROJECT, "decisions.md")
    body = read(path, "# Decisions\n")
    write(path, body.rstrip() + "\n\n## %s (%s, %s)\n\n- Question: %s\n- **Chosen by the user:** %s\n"
          % (q["id"], person(), now(), q["text"], text))
    held = [t for t in tasks if q["id"] in t.get("waits", []) and t["state"] == "todo"]
    others_moved = any(t["state"] == "done" and t["kind"] not in EARLY for t in tasks)
    built = [t for t in held if t["kind"] not in EARLY]
    if built and others_moved:
        j = {"id": _next_id(tasks, "T"), "title": "Join and test everything that waited for " + q["id"], "agent": "tester",
             "kind": "test", "state": "todo", "needs": [t["id"] for t in built], "waits": [], "files": [],
             "done_when": "The new part and the finished parts work together from start to finish",
             "sensitive": any(t["sensitive"] for t in built), "fails": 0, "reviews": {}, "proofs": [], "log": []}
        _log(j, "added automatically")
        tasks.append(j)
        held.append(j)
    return held


def answer(qid, text):
    if not text:
        raise OmniError("Give the user's answer in their own words.")
    with lock():
        tasks, questions = _tasks(), _questions()
        q = _find(questions, qid, "question")
        changed = q["state"] == "answered"
        if changed:
            q["affects"] = sorted(set(q.get("affects", []) + [t["id"] for t in tasks if q["id"] in t["waits"] and t["state"] in ("done", "working", "checking")]))
        held = _record_answer(q, text, tasks)
        _save(tasks, questions)
    say("Saved the user's choice for %s." % q["id"])
    if held:
        say("Can move on: " + ", ".join(t["id"] for t in held))
    if q.get("affects"):
        say("Work this may change: %s. Check each one. For a finished task run: %s task reopen <id> --note \"why\""
            % (", ".join(q["affects"]), omni_cmd()))


def accept_suggestions():
    with lock():
        tasks, questions = _tasks(), _questions()
        done, left = [], []
        for q in questions:
            if q["state"] != "open":
                continue
            if q["shown"] and q["suggest"]:
                _record_answer(q, q["suggest"] + " (accepted the suggestion)", tasks)
                done.append(q["id"])
            else:
                left.append(q["id"])
        _save(tasks, questions)
    say("Accepted the shown suggestions for: %s" % (", ".join(done) or "none"))
    if left:
        say("Still open, because the user has not seen them or there was no suggestion: " + ", ".join(left))


def detail(text, why):
    """A small internal choice made by an agent. The user can see and change it."""
    if not why:
        raise OmniError("Say why, with --why.")
    with lock():
        path = os.path.join(PROJECT, "details.md")
        body = read(path, "# Small internal choices made by agents\n\nNothing here changes what the user sees, pays or decided.\n\n")
        write(path, body.rstrip() + "\n- %s: %s. Why: %s\n" % (now(), text, why))
    say("Noted.")


def approve(words):
    if not words:
        raise OmniError("Write the user's own words of approval.")
    with lock():
        cfg = config()
        spec = os.path.join(PROJECT, "spec.md")
        if "(not written yet)" in read(spec, "(not written yet)"):
            raise OmniError("Write %s first, so the user knows what they are approving." % os.path.relpath(spec, ROOT))
        opened = [q["id"] for q in _questions() if q["state"] == "open"]
        cfg["approved"] = {"words": words, "when": now(), "by": person()}
        save_config(cfg)
        write_status()
    say("Plan approved. Building can start.")
    if opened:
        say("Still open: %s. Only the tasks that need them will wait." % ", ".join(opened))


# ---- status and resume ---------------------------------------------------

def status_text():
    tasks, questions, cfg = _tasks(), _questions(), config()
    live = [t for t in tasks if t["state"] != "dropped"]

    def names(state):
        return [t for t in live if t["state"] == state]
    done, working, checking, parked = names("done"), names("working"), names("checking"), names("parked")
    opened = [q for q in questions if q["state"] == "open"]
    waiting = [t for t in live if t["state"] == "todo" and open_questions(t, questions)]
    ready = next_tasks(quiet=True)
    if not live:
        stage = "Starting"
    elif not cfg.get("approved"):
        stage = "Planning, not approved yet"
    elif len(done) + len(parked) == len(live):
        stage = "Finished" if not parked else "Finished, with parked tasks"
    elif not working and not checking and not ready:
        stage = "Waiting for the user"
    else:
        stage = "Building"
    L = ["# Status", "", "**%s.** %d of %d tasks done. Updated %s by %s." % (stage, len(done), len(live), now(), person()), ""]
    if cfg.get("regulated") and not cfg.get("rules_confirmed"):
        L += ["**Compliance not confirmed.** Use made-up data only.", ""]

    def block(title, rows):
        if rows:
            L.extend(["## " + title, ""] + rows + [""])
    block("Waiting for you", ["- **%s** %s (holds %d task%s)" % (q["id"], q["text"], len(_blocked_by_question(q["id"], live)),
          "" if len(_blocked_by_question(q["id"], live)) == 1 else "s") for q in opened])
    block("Working on", ["- %s %s (%s, since %s)%s" % (t["id"], t["title"], t["agent"], t["started"],
          "\n  - Last note (%s): %s" % (t["note_at"], t["note"]) if t.get("note") else "\n  - No note saved yet") for t in working])
    block("Being checked", ["- %s %s" % (t["id"], t["title"]) for t in checking])
    block("Next", ["- %s %s (%s)" % (t["id"], t["title"], t["agent"]) for t in ready[:5]])
    block("Paused until you answer", ["- %s %s: %s%s" % (t["id"], t["title"], ", ".join(open_questions(t, questions)),
          "\n  - Last note: " + t["note"] if t.get("note") else "") for t in waiting])
    block("Parked after %d failed attempts" % MAX_FAILS, ["- %s %s: %s" % (t["id"], t["title"], t.get("note", "")) for t in parked])
    block("Done", ["- %s %s%s" % (t["id"], t["title"], " (checked by hand, not by a test)" if t["proofs"] and t["proofs"][-1].get("manual") else "") for t in done])
    return "\n".join(L).rstrip() + "\n"


def write_status():
    write(os.path.join(my_dir(), "status.md"), status_text())


def status():
    write_status()
    say(status_text())


def resume():
    """What to do after a limit, a crash or a change of tool."""
    status()
    tasks = _tasks()
    say("## Check before you continue\n")
    say("- Branch: " + (_branch() or "none"))
    dirty = [x for x in git("status", "--porcelain", check=False).splitlines() if x]
    say("- Files not committed: %d" % len(dirty))
    for t in tasks:
        if t["state"] in ("working", "checking"):
            diff = undo.changed(undo.find(t["point"])["commit"], undo.snapshot_tree())
            mine = sorted(p for p in diff if any(matches(p, g) for g in t["files"]))
            say("- %s %s (%s): files changed since it began: %s" % (t["id"], t["title"], t["state"], ", ".join(mine[:15]) or "none"))
            if t.get("note"):
                say("  Last note: " + t["note"])
            say("  Look at these files first. The note may be older than the code. Then continue, or go back with: %s undo %s" % (omni_cmd(), t["id"]))
    say("\nRead spec.md and decisions.md in %s, then run: %s next" % (os.path.relpath(PROJECT, ROOT), omni_cmd()))


def undo_task(tid):
    with lock():
        tasks = _tasks()
        t = _find(tasks, tid, "task")
        if not t.get("point"):
            raise OmniError("%s was never started." % t["id"])
        if not t["files"]:
            raise OmniError("%s changed no files of its own." % t["id"])
        safety, back, gone = undo.restore(t["point"], t["files"])
        t["state"], t["reviews"], t["proofs"] = "todo", {}, []
        _log(t, "undone to %s" % t["point"])
        _save(tasks)
    return safety, back, gone


def baseline(command, compare):
    path = os.path.join(PROJECT, "baseline.json")
    data = load(path, {})
    line, code, out, secs = _run(command)
    tail = out.splitlines()[-60:]
    if scan_text("\n".join(tail)):
        tail = ["(output hidden, because it looks like it contains a password or key)"]
    say("\n".join(tail[-30:]))
    if compare:
        old = data.get(line)
        if not old:
            raise OmniError("There is no first record for this command. Known: %s" % (", ".join(data) or "none"))
        say("\nBefore we started: %s. Now: %s." % ("passed" if old["code"] == 0 else "failed", "passed" if code == 0 else "failed"))
        if old["code"] == 0 and code != 0:
            say("Something that worked before is now broken. Fix it or undo it.")
            return 1
        if old["code"] != 0 and code != 0:
            say("It already failed before we started. Compare the lists of failures in %s." % os.path.relpath(path, ROOT))
        return 0
    data[line] = {"code": code, "when": now(), "seconds": round(secs, 1), "output": tail}
    save(path, data)
    say("\nRecorded: this command %s before we changed anything." % ("passed" if code == 0 else "FAILED"))
    return 0
