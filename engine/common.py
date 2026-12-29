"""Shared helpers: paths, safe file writes, git calls and path patterns."""
import contextlib
import datetime
import fnmatch
import getpass
import hashlib
import json
import os
import re
import subprocess
import sys
import time

KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KIT_NAME = os.path.basename(KIT)
ROOT = os.path.dirname(KIT)
PROJECT = os.path.join(KIT, "project")
PREFIX = "omni-"
START = "<!-- OMNIWRIGHT:START (managed by Omniwright, do not edit inside) -->"
END = "<!-- OMNIWRIGHT:END -->"


class OmniError(Exception):
    """A problem the user or agent can fix. The message says how."""


def say(text=""):
    print(text)


def now():
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M")


def read(path, default=None):
    try:
        with open(path, encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        if default is None:
            raise
        return default


def write(path, text):
    """Write a whole file in one step, so a crash never leaves half a file."""
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    tmp = path + ".tmp%d" % os.getpid()
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    for attempt in range(5):
        try:
            os.replace(tmp, path)
            return
        except PermissionError:  # Windows: another program has it open
            time.sleep(0.2 * (attempt + 1))
    os.replace(tmp, path)


def load(path, default):
    text = read(path, "")
    if not text.strip():
        return default
    try:
        return json.loads(text)
    except ValueError as e:
        raise OmniError("%s is damaged (%s). Restore it from git or from its backup." % (path, e))


def save(path, data):
    write(path, json.dumps(data, indent=2, ensure_ascii=False) + "\n")


def file_hash(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read().replace(b"\r\n", b"\n"))
    return h.hexdigest()


def find_python():
    """The command that starts a new enough Python on this computer."""
    for name in (["python", "py", "python3"] if os.name == "nt" else ["python3", "python"]):
        try:
            p = subprocess.run([name, "-c", "import sys; print(sys.version_info >= (3, 8))"],
                               stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, timeout=20)
            if p.stdout.decode().strip() == "True":
                return name
        except (OSError, subprocess.SubprocessError):
            continue
    return '"%s"' % sys.executable


def python_cmd():
    saved = ""
    with contextlib.suppress(Exception):
        saved = load(os.path.join(PROJECT, "local.json"), {}).get("python", "")
    return saved or ("python" if os.name == "nt" else "python3")


def omni_cmd():
    return "%s %s/omni.py" % (python_cmd(), KIT_NAME)


def installed():
    return os.path.exists(os.path.join(PROJECT, "config.json"))


def config():
    if not installed():
        raise OmniError("Omniwright is not set up here yet. Run: %s setup" % omni_cmd())
    return load(os.path.join(PROJECT, "config.json"), {})


def save_config(cfg):
    save(os.path.join(PROJECT, "config.json"), cfg)


def slug(text):
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-") or "me"


def person():
    """Each developer has separate progress notes."""
    if os.environ.get("OMNI_USER"):
        return slug(os.environ["OMNI_USER"])
    local = load(os.path.join(PROJECT, "local.json"), {})
    if local.get("person"):
        return local["person"]
    name = git("config", "user.name", check=False).strip()
    if not name:
        try:
            name = getpass.getuser()
        except Exception:
            name = "me"
    return slug(name)


def my_dir():
    return os.path.join(PROJECT, "people", person())


@contextlib.contextmanager
def lock():
    """Only one command changes the notes at a time."""
    os.makedirs(PROJECT, exist_ok=True)
    path = os.path.join(PROJECT, ".lock")
    end = time.time() + 20
    while True:
        try:
            fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
            os.close(fd)
            break
        except (FileExistsError, PermissionError):
            try:
                if time.time() - os.path.getmtime(path) > 60:
                    os.remove(path)
                    continue
            except OSError:
                pass
            if time.time() > end:
                raise OmniError("Another Omniwright command is still running. Try again in a moment.")
            time.sleep(0.05)
    try:
        yield
    finally:
        with contextlib.suppress(OSError):
            os.remove(path)


def git(*args, check=True, env=None, cwd=None, data=None):
    e = dict(os.environ)
    e.update({"GIT_AUTHOR_NAME": "Omniwright", "GIT_AUTHOR_EMAIL": "omniwright@localhost",
              "GIT_COMMITTER_NAME": "Omniwright", "GIT_COMMITTER_EMAIL": "omniwright@localhost"})
    if env:
        e.update(env)
    try:
        p = subprocess.run(["git", "-c", "core.quotepath=off"] + list(args), cwd=cwd or ROOT, env=e,
                           input=data, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    except FileNotFoundError:
        raise OmniError("Git is not installed. Install it from https://git-scm.com and try again.")
    out = p.stdout.decode("utf-8", "replace")
    if p.returncode and check:
        raise OmniError("git %s failed: %s" % (args[0], p.stderr.decode("utf-8", "replace").strip()))
    return out if not p.returncode or check else ""


def git_top():
    """Top folder of the git repository, or empty when there is none."""
    out = git("rev-parse", "--show-toplevel", check=False).strip()
    return os.path.realpath(out) if out else ""


def git_path(name):
    out = git("rev-parse", "--git-path", name).strip()
    return out if os.path.isabs(out) else os.path.join(ROOT, out)


def tracked(rel):
    return bool(git("ls-files", "--", rel, check=False).strip())


# ---- path patterns -------------------------------------------------------

def norm(pattern):
    p = pattern.replace("\\", "/").strip()
    while p.startswith("./"):
        p = p[2:]
    if not p or p.startswith("/") or ".." in p.split("/") or re.match(r"^[A-Za-z]:", p):
        raise OmniError("Use a path inside the project, such as src/login/** (got: %r)" % pattern)
    return p + "**" if p.endswith("/") else p


def matches(path, pattern):
    path, pattern = path.replace("\\", "/"), norm(pattern)
    if pattern in ("**", "*") or path == pattern or path.startswith(pattern + "/"):
        return True
    rx, i = "", 0
    while i < len(pattern):
        if pattern.startswith("**/", i):
            rx += "(?:.*/)?"
            i += 3
        elif pattern.startswith("**", i):
            rx += ".*"
            i += 2
        elif pattern[i] == "*":
            rx += "[^/]*"
            i += 1
        elif pattern[i] == "?":
            rx += "[^/]"
            i += 1
        else:
            rx += re.escape(pattern[i])
            i += 1
    return re.match(rx + r"\Z", path) is not None


def fixed_part(pattern):
    m = re.search(r"[*?]", pattern)
    return pattern if not m else pattern[:m.start()]


def overlap(a, b):
    """Careful check: says yes when two patterns could cover the same file."""
    a, b = norm(a), norm(b)
    if matches(a, b) or matches(b, a):
        return True
    fa, fb = fixed_part(a), fixed_part(b)
    wa, wb = fa != a, fb != b
    if not wa and not wb:
        return False
    if wa and wb:
        return fa.startswith(fb) or fb.startswith(fa)
    return False


SECRET_FILES = [".env", ".env.*", "*.pem", "*.key", "*.p12", "*.pfx", "*.jks", "*.keystore", "id_rsa*",
                "id_ed25519*", "credentials.json", "service-account*.json", ".npmrc", ".pypirc", ".netrc",
                "*.tfstate", "*.tfstate.*"]
SECRET_OK = [".env.example", ".env.sample", ".env.template", ".env.dist", "*.pub"]


def is_secret_file(path):
    name = path.replace("\\", "/").rsplit("/", 1)[-1]
    if any(fnmatch.fnmatch(name, p) for p in SECRET_OK):
        return False
    return any(fnmatch.fnmatch(name, p) for p in SECRET_FILES)


def frontmatter(text):
    """Read the simple 'key: value' header used by agents and skills."""
    m = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n?", text, re.S)
    if not m:
        return {}, text
    data, key = {}, None
    for line in m.group(1).splitlines():
        k = re.match(r"^([A-Za-z_][\w-]*):\s*(.*)$", line)
        if k:
            key, v = k.group(1), k.group(2).strip()
            if len(v) > 1 and v[0] == v[-1] and v[0] in "\"'":
                v = v[1:-1]
            data[key] = v
        elif key and re.match(r"^\s+\S", line) and data.get(key) in (">", ">-", "|", ""):
            data[key] = line.strip()
    return data, text[m.end():]


def reexec_utf8():
    for s in (sys.stdout, sys.stderr):
        with contextlib.suppress(Exception):
            s.reconfigure(encoding="utf-8", errors="replace")
