"""Restore points. They are stored inside git without touching your branch or commits."""
import os
import shutil
import tempfile

from .common import (KIT_NAME, OmniError, PROJECT, ROOT, git, git_path, git_top, is_secret_file,
                     load, matches, now, save)

REF = "refs/omniwright/"
SKIP = ["node_modules", ".venv", "venv", "__pycache__", ".next", ".gradle", "Pods", "DerivedData"]


def _file():
    return os.path.join(PROJECT, "points.json")


def points():
    return load(_file(), [])


def _need_git():
    if not git_top():
        raise OmniError("Undo needs git. Run 'git init' in the project folder first.")


def snapshot_tree():
    """Record every project file (not secrets, not ignored files) and return its tree id."""
    _need_git()
    fd, index = tempfile.mkstemp(prefix="omni-index-")
    os.close(fd)
    os.remove(index)
    env = {"GIT_INDEX_FILE": index}
    try:
        real = git_path("index")
        if os.path.exists(real):  # a copy of the real list is much faster in large projects
            shutil.copyfile(real, index)
        elif git("rev-parse", "--verify", "-q", "HEAD", check=False).strip():
            git("read-tree", "HEAD", env=env)
        known = [f for f in git("ls-files", "-z", "--cached", env=env).split("\0") if f]
        fresh = [f for f in git("ls-files", "-z", "--others", "--exclude-standard", env=env).split("\0")
                 if f and not f.endswith("/") and not set(f.split("/")[:-1]) & set(SKIP)]
        out = [f for f in known if _leave_out(f)]
        take = sorted({f for f in known + fresh if not _leave_out(f)})
        if out:
            git("update-index", "-z", "--force-remove", "--stdin", env=env, data=("\0".join(out) + "\0").encode("utf-8", "surrogateescape"))
        if take:
            git("update-index", "-z", "--add", "--remove", "--replace", "--stdin", env=env, data=("\0".join(take) + "\0").encode("utf-8", "surrogateescape"))
        return git("write-tree", env=env).strip()
    finally:
        for p in (index, index + ".lock"):
            if os.path.exists(p):
                os.remove(p)


def _leave_out(path):
    return path.startswith(KIT_NAME + "/") or is_secret_file(path)


def _prefix():
    return git("rev-parse", "--show-prefix").strip()


def changed(tree_a, tree_b):
    """Files that differ, as {path in project: 'A' | 'D' | 'M'}."""
    out = git("diff-tree", "-r", "-z", "--no-renames", "--name-status", tree_a, tree_b)
    parts, result, pre = out.split("\0"), {}, _prefix()
    for i in range(0, len(parts) - 1, 2):
        path = parts[i + 1]
        if pre and not path.startswith(pre):
            continue
        path = path[len(pre):]
        if path == KIT_NAME or path.startswith(KIT_NAME + "/") or is_secret_file(path):
            continue
        result[path] = parts[i][0]
    return result


def fingerprint(patterns):
    """Id of the current content of some files. Used to see if a proof is out of date."""
    tree = snapshot_tree()
    rows = git("ls-tree", "-r", "-z", tree).split("\0")
    keep = sorted(r for r in rows if r and any(matches(r.split("\t", 1)[1], p) for p in patterns))
    import hashlib
    return hashlib.sha256("\n".join(keep).encode("utf-8")).hexdigest()[:20]


def make(label):
    tree = snapshot_tree()
    pts = points()
    pid = "P-%03d" % (max([int(p["id"][2:]) for p in pts] or [0]) + 1)
    args = ["commit-tree", tree, "-m", "Omniwright restore point %s: %s" % (pid, label)]
    head = git("rev-parse", "--verify", "-q", "HEAD", check=False).strip()
    if head:
        args += ["-p", head]
    commit = git(*args).strip()
    git("update-ref", REF + pid, commit)
    pts.append({"id": pid, "commit": commit, "label": label, "when": now(), "head": head})
    save(_file(), pts)
    return pid


def find(pid):
    for p in points():
        if p["id"] == pid:
            return p
    raise OmniError("There is no restore point %s. See them with: undo --list" % pid)


def restore(pid, patterns=None):
    """Put files back as they were. Saves the present state first, so undo can be undone."""
    target = find(pid)["commit"]
    safety = make("before undo to " + pid)
    diff = changed(target, find(safety)["commit"])
    top, pre, put_back, removed = git_top(), _prefix(), [], []
    for path, kind in sorted(diff.items()):
        if patterns and not any(matches(path, p) for p in patterns):
            continue
        if kind == "A":
            full = os.path.join(ROOT, path)
            if os.path.lexists(full):
                os.remove(full)
                folder = os.path.dirname(full)
                while os.path.realpath(folder) != os.path.realpath(ROOT) and not os.listdir(folder):
                    os.rmdir(folder)
                    folder = os.path.dirname(folder)
            removed.append(path)
        else:
            put_back.append(path)
    if put_back:
        fd, index = tempfile.mkstemp(prefix="omni-index-")
        os.close(fd)
        os.remove(index)
        env = {"GIT_INDEX_FILE": index}
        try:
            git("read-tree", target, env=env)
            names = "\0".join(pre + p for p in put_back) + "\0"
            git("checkout-index", "-f", "-z", "--stdin", env=env, cwd=top, data=names.encode("utf-8"))
        finally:
            if os.path.exists(index):
                os.remove(index)
    return safety, put_back, removed


def drop_all():
    for line in git("for-each-ref", "--format=%(refname)", REF, check=False).splitlines():
        git("update-ref", "-d", line.strip(), check=False)
