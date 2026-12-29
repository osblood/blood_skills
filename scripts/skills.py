#!/usr/bin/env python3
"""Checks and (as a standalone fallback without `lab`) installs the skills of this repo.

    skills.py check | install | uninstall

Normally `lab skills sync` installs `blood_skills` alongside `hero_skills` into
`~/.claude/skills` and `~/.gemini/config/skills`. `install` here is a fallback
that writes to `$PATH_VAR/blood_skills/<name>` with a link in `~/.claude/skills`.
"""
import json, os, re, shutil, sys
from pathlib import Path

try: import tomllib
except ModuleNotFoundError:
    # The python3 of macOS is 3.9, and tomllib came with 3.11: go on with a newer one, when it is there.
    newer = next((p for n in range(20, 10, -1) for d in ("", "/opt/homebrew/bin/", "/usr/local/bin/") if (p := shutil.which(f"{d}python3.{n}"))), None)
    if not newer: sys.exit("this needs Python 3.11 or newer: brew install python")
    os.execv(newer, [newer, *sys.argv])

ROOT = Path(__file__).resolve().parent.parent
HOME = Path.home()
OUT = Path(os.environ.get("PATH_VAR", HOME / "hero/var")) / "blood_skills"
LINKS = HOME / ".claude/skills"
PARTS = ("references", "scripts", "examples", "resources")
TAGS = set("core storage ai network ui tool web testing build agent security docs config git data infra".split())


HERO = {p.stem for p in (ROOT.parent / "hero_skills/skills").glob("**/*.toml") if p.stem == p.parent.name}


def skills():
    return {p.stem: p.parent for p in sorted(ROOT.glob("skills/**/*.toml")) if p.stem == p.parent.name}


def check():
    wrong, all_ = [], skills()
    for name, d in all_.items():
        say = lambda what: wrong.append(f"{name}: {what}")
        meta, body = tomllib.loads((d / f"{name}.toml").read_text()), d / f"{name}.md"
        if not body.is_file(): say("no body"); continue
        if not re.fullmatch(r"[a-z0-9]+(_[a-z0-9]+)*", name): say("the name is not snake_case")
        if not meta.get("description"): say("no description")
        if not 5 <= len(meta.get("purposes", [])) <= 30: say("5 to 30 purposes")
        for t in set(meta.get("tags", [])) - TAGS: say(f"unknown tag {t}")
        for l in set(meta.get("links", [])) - set(all_) - HERO: say(f"links to {l}, which is nowhere")
        if not body.read_text().startswith("# "): say("does not start with its heading")
        for extra in {p.name for p in d.iterdir()} - {f"{name}.md", f"{name}.toml", *PARTS}: say(f"{extra} does not belong here")
        for md in [body, *d.glob("references/*.md")]:
            text = md.read_text()
            for l in re.findall(r"/skill:([a-z0-9_]+)", text):
                if l not in all_ and l not in HERO: say(f"{md.name} names /skill:{l}, which is nowhere")
            for l in re.findall(r"\]\((?!https?:|#)([^)#\s]+)", text):
                if not (md.parent / l).exists(): say(f"{md.name}: {l} is not there")
    print("\n".join(wrong) or f"ok: {len(all_)} skills")
    return not wrong


def install():
    LINKS.mkdir(parents=True, exist_ok=True)
    for name, d in skills().items():
        link, to = LINKS / name, OUT / name
        if link.exists() and not link.is_symlink(): sys.exit(f"{link} is there already, and not from here")
        shutil.rmtree(to, ignore_errors=True)
        to.mkdir(parents=True)
        about = tomllib.loads((d / f"{name}.toml").read_text())["description"]
        (to / "SKILL.md").write_text(f"---\nname: {name}\ndescription: {json.dumps(about, ensure_ascii=False)}\n---\n\n" + (d / f"{name}.md").read_text())
        for part in PARTS:
            if (d / part).is_dir(): shutil.copytree(d / part, to / part, symlinks=True)
        link.unlink(missing_ok=True)
        link.symlink_to(to)
        print(f"{link} -> {to}")


def uninstall():
    for name in skills():
        link = LINKS / name
        if link.is_symlink() and link.readlink() == OUT / name:
            link.unlink()
            print(f"removed {link}")
        shutil.rmtree(OUT / name, ignore_errors=True)


what = sys.argv[1] if len(sys.argv) == 2 else ""
if what == "check": sys.exit(0 if check() else 1)
elif what in ("install", "uninstall"): globals()[what]()
else: sys.exit(__doc__)
