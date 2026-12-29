"""Technology, topic and industry packs: find what the project uses, suggest what the wish needs, switch on only that."""
import json
import os
import re

from .common import KIT, OmniError, PROJECT, ROOT, config, load, read, save, save_config, say

BASE = os.path.join(KIT, "packs")
GROUPS = (("stacks", "Technology packs"), ("topics", "Topic packs"), ("industries", "Industry packs"))


def all_packs():
    out = {}
    for group, _ in GROUPS:
        folder = os.path.join(BASE, group)
        for name in sorted(os.listdir(folder)) if os.path.isdir(folder) else []:
            info = load(os.path.join(folder, name, "pack.json"), None)
            if info:
                info.update({"name": name, "group": group, "path": os.path.join(folder, name)})
                out[name] = info
    return out


def _walk(limit=4000):
    skip = {".git", "node_modules", ".venv", "venv", "vendor", "Pods", "build", "dist", ".next", "target", os.path.basename(KIT)}
    n = 0
    for d, sub, files in os.walk(ROOT):
        sub[:] = sorted(s for s in sub if s not in skip)
        if os.path.relpath(d, ROOT).count(os.sep) >= 3:
            sub[:] = []
        for f in files:
            n += 1
            if n > limit:
                return
            yield os.path.relpath(os.path.join(d, f), ROOT).replace(os.sep, "/")


def _number(text):
    m = re.search(r"\d+(?:\.\d+)?", str(text))
    return float(m.group(0)) if m else None


def facts():
    """Names and versions of the libraries the project says it uses."""
    libs, files = {}, []
    for f in _walk():
        files.append(f)
        name, full = f.rsplit("/", 1)[-1], os.path.join(ROOT, f)
        try:
            if name == "package.json":
                d = json.loads(read(full))
                for k in ("dependencies", "devDependencies"):
                    libs.update({"npm:" + a: str(b) for a, b in (d.get(k) or {}).items()})
                libs["file:package.json"] = ""
            elif name in ("requirements.txt", "pyproject.toml", "Pipfile", "setup.py"):
                libs["file:python"] = ""
                for m in re.finditer(r"(?im)^\s*[\"']?([a-z][\w.-]+)(?:\[[^\]]*\])?[\"']?\s*(?:=\s*[\"']|[=~><!^]=?\s*)?([\d.]*)", read(full)):
                    libs.setdefault("py:" + m.group(1).lower(), m.group(2))
                for m in re.finditer(r"[\"']([a-zA-Z][\w.-]+)(?:\[[^\]]*\])?\s*(?:[=~><!^]=?\s*([\d.]+))?[^\"']*[\"']", read(full)):
                    libs.setdefault("py:" + m.group(1).lower(), m.group(2) or "")
            elif name in ("pom.xml", "build.gradle", "build.gradle.kts", "libs.versions.toml"):
                t = read(full)
                libs["file:java"] = ""
                for key, rx in (("spring", r"spring-boot[^\d]{0,120}?(\d+\.\d+)"), ("android", r"com\.android\.(?:application|library)[^\d]{0,60}(\d+\.\d+)?")):
                    m = re.search(rx, t, re.S)
                    if m:
                        libs["jvm:" + key] = m.group(1) or ""
                if name != "pom.xml" and "kotlin" in t:
                    libs["jvm:kotlin"] = ""
            elif name.endswith(".csproj"):
                m = re.search(r"<TargetFramework>net([\d.]+)", read(full))
                libs["net:dotnet"] = m.group(1) if m else ""
            elif name == "go.mod":
                m = re.search(r"(?m)^go\s+([\d.]+)", read(full))
                libs["go:go"] = m.group(1) if m else ""
            elif name == "composer.json":
                d = json.loads(read(full))
                libs.update({"php:" + a: str(b) for a, b in (d.get("require") or {}).items()})
            elif name in ("Gemfile", "Gemfile.lock"):
                for m in re.finditer(r"(?m)^\s*(?:gem\s+[\"'])?(rails)[\"']?[\s,(\"'~>=]*([\d.]*)", read(full)):
                    if m.group(2) or "rb:rails" not in libs:
                        libs["rb:rails"] = m.group(2)
            elif name == "pubspec.yaml" and re.search(r"(?m)^\s+flutter:\s*$|sdk:\s*flutter", read(full)):
                libs["dart:flutter"] = ""
            elif name == "Package.swift" or ".xcodeproj/" in f or name.endswith(".swift"):
                libs["swift:swift"] = ""
            elif name == "Cargo.toml":
                libs["file:rust"] = ""
            elif name == "tauri.conf.json":
                libs["file:tauri"] = ""
            elif name in ("wrangler.toml", "wrangler.json", "wrangler.jsonc"):
                libs["file:cloudflare"] = ""
            elif name in ("pnpm-workspace.yaml", "turbo.json", "nx.json", "lerna.json"):
                libs["file:monorepo"] = ""
            elif name in ("theme.liquid", "settings_schema.json"):
                libs["file:shopify-theme"] = ""
            elif name in ("wp-config.php", "wp-config-sample.php") or "/wp-content/" in "/" + f or (
                    name == "style.css" and re.search(r"(?im)^\W*Theme Name\s*:", read(full)[:3000])) or (
                    name.endswith(".php") and f.count("/") <= 1 and re.search(r"(?im)^\W*Plugin Name\s*:", read(full)[:3000])):
                libs["file:wordpress"] = libs["file:website"] = ""
            elif name == "manifest.json" and "manifest_version" in json.loads(read(full)):
                libs["file:browser-extension"] = ""
            elif name in ("index.html", "index.htm"):
                libs["file:website"] = ""
                # Old sites load libraries with a script tag and no package.json.
                for lib, ver in re.findall(r"(?i)(?:/|@)(gsap|three|lenis|phaser)@?(\d+[\d.]*)?[^\"'\s]*\.js", read(full)):
                    libs.setdefault("npm:" + lib.lower(), ver)
            elif f.startswith(".storybook/") or "/.storybook/" in f:
                libs["file:storybook"] = ""
            elif name.endswith(".tf"):
                libs["file:terraform"] = ""
                for cloud, rx in (("aws", r"provider\s+\"aws\""), ("gcp", r"provider\s+\"google"), ("azure", r"provider\s+\"azurerm")):
                    if re.search(rx, read(full)):
                        libs["cloud:" + cloud] = ""
            elif name in ("Dockerfile", "docker-compose.yml", "docker-compose.yaml", "compose.yaml", "compose.yml", "Chart.yaml"):
                libs["file:docker"] = ""
                t = read(full)
                for db in ("postgres", "mysql", "mariadb", "mongo", "redis"):
                    if re.search(r"image:\s*[\"']?(?:[\w./-]*/)?%s" % db, t):
                        libs["db:" + {"mariadb": "mysql"}.get(db, db)] = ""
            elif f.startswith(".github/workflows/") and name.endswith((".yml", ".yaml")):
                libs["file:github-actions"] = ""
            elif name.endswith((".graphql", ".gql")):
                libs["file:graphql"] = ""
            elif name == "schema.prisma":
                m = re.search(r"provider\s*=\s*\"(postgresql|mysql|mongodb)\"", read(full))
                if m:
                    libs["db:" + {"postgresql": "postgres", "mongodb": "mongo"}.get(m.group(1), m.group(1))] = ""
        except (ValueError, OSError, UnicodeDecodeError):
            continue
    return libs, files


def detect():
    """Return [(pack, status, reason)]. Status is 'fits' or 'too old'."""
    libs, _ = facts()
    out = []
    for name, p in all_packs().items():
        hit = [k for k in p.get("detect", []) if k in libs]
        if not hit:
            continue
        old = []
        for lib, low in p.get("needs_version", {}).items():
            have = _number(libs.get(lib, ""))
            if have is not None and have < float(low):
                old.append("%s is version %s, this pack is for %s or newer" % (lib.split(":")[1], libs[lib], low))
        out.append((name, "too old" if old else "fits", "; ".join(old) or "found " + ", ".join(h.split(":", 1)[1] for h in hit)))
    save(os.path.join(PROJECT, "stack.json"), {k: v for k, v in sorted(libs.items()) if not k.startswith("file:")})
    return out


def _plain(text):
    """Lower case words, joined with single spaces, so that 'Log-in' and 'log in' are the same."""
    text = re.sub(r"[-/\u2010-\u2015]", " ", str(text).lower())
    return " " + " ".join(re.findall(r"[^\W_]+(?:\.[^\W_]+)*#?", text)) + " "


def sounds_like(text):
    """Packs whose words appear in a text. Returns {pack: [words]}."""
    text, out = _plain(text), {}
    for name, p in all_packs().items():
        hit = [w for w in p.get("words", []) if _plain(w) in text or _plain(w + "s") in text]
        if hit:
            out[name] = hit
    return out


def suggest(words=()):
    """Suggest packs for a wish, or for the written plan and its tasks. Changes nothing."""
    text = " ".join(words)
    if not text:
        for f in ("spec.md", "design.md"):
            path = os.path.join(PROJECT, f)
            text += "\n" + (re.sub(r"<!--.*?-->", "", read(path), flags=re.S) if os.path.exists(path) else "")
        for d, _, files in os.walk(PROJECT):
            if "tasks.json" in files:
                text += "\n" + "\n".join(str(t.get("title", "")) for t in load(os.path.join(d, "tasks.json"), []))
    known, on = all_packs(), set(config().get("packs", []))
    state = {n: (s, why) for n, s, why in detect()}
    found = sounds_like(text)
    old = [n for n in found if state.get(n, ("",))[0] == "too old"]
    good = [n for n in found if n not in on and n not in old]
    also = [n for n in state if state[n][0] == "fits" and n not in on and n not in good]
    if good:
        say("The wish mentions these. Read the list and switch on only what the next work really needs:")
        for n in good:
            say("  %-22s %s (because of: %s)" % (n, known[n]["title"], ", ".join(w.replace("-", " ") for w in found[n][:4])))
        say("  Switch on: packs add " + " ".join(good))
    else:
        say("No further pack fits these words. See all of them: packs list")
    already = [n for n in found if n in on]
    if already:
        say("Already on: " + ", ".join(already))
    for n in old:
        say("Kept off, %s: %s" % (n, state[n][1]))
    if also:
        say("The project also uses, only needed when that part is changed: " + ", ".join(also))
    return good


def change(action, names, anyway=False):
    cfg, known = config(), all_packs()
    on = set(cfg.get("packs", []))
    old = {n: why for n, s, why in detect() if s == "too old"}
    for n in names:
        if n not in known:
            raise OmniError("No pack called %s. See: packs list. For something new, use the Skill Scout." % n)
        if action == "add":
            if n in old and not anyway:
                raise OmniError("%s stays off: %s. Follow the official guide for that version instead." % (n, old[n]))
            on.add(n)
        else:
            on.discard(n)
    cfg["packs"] = sorted(on)
    save_config(cfg)
    say("Packs on: " + (", ".join(cfg["packs"]) or "none"))


def show():
    on = set(config().get("packs", [])) if os.path.exists(os.path.join(PROJECT, "config.json")) else set()
    for group, title in GROUPS:
        say(title + ":")
        for n, p in all_packs().items():
            if p["group"] == group:
                say("  %s %-22s %s" % ("[on]" if n in on else "[  ]", n, p["title"]))
