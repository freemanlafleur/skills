#!/usr/bin/env python3
"""Install this checkout's skills using only the Python 3.9+ standard library."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import sys
import tempfile

HERE = Path(__file__).resolve().parent
HOME = Path.home()
STATE = HOME / ".local/state/t3-skills"
ROOTS = {
    "codex": HOME / ".agents/skills",
    "claude": HOME / ".claude/skills",
    "antigravity": HOME / ".gemini/config/skills",
}
SKILLS = {
    "dependency-sweep": HERE / "dependency-sweep",
    **{name: HERE / "t3-code" / name for name in (
        "catch-up", "council", "crew", "delusional-prompting", "full-stop",
        "leaving-pr-comments", "pr-evidence", "pr-sweep", "second-opinion",
    )},
}
EXTRAS = {
    "crew": ("agents/openai.yaml", "scripts/usage.py"),
    "leaving-pr-comments": ("agents/openai.yaml",),
}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def write(path, data):
    """Replace one file without writing through an existing hard link."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as temp:
        try:
            temp.write(data)
            temp.close()
            os.replace(temp.name, path)
        finally:
            Path(temp.name).unlink(missing_ok=True)


def check_directory(path):
    """A missing directory is fine. A file or dangling link in the way is not."""
    while not path.exists() and not path.is_symlink() and path != path.parent:
        path = path.parent
    if not path.is_dir():
        raise ValueError(f"Expected a directory at {path}")


def plan(names, providers, previous, replace):
    changes, conflicts = [], []
    manifest = previous.copy()
    roots = {name: path.resolve() for name, path in ROOTS.items()}
    for provider in providers:
        if any(path == roots[provider] for other, path in roots.items() if other != provider):
            raise ValueError(f"Shared provider root at {ROOTS[provider]}")
    for name in names:
        source = SKILLS[name]
        for filename in ("SKILL.md", *EXTRAS.get(name, ())):
            src = source / filename
            if src.resolve() != src or not src.is_file():
                raise ValueError(f"Expected a regular source file at {src}")
            data = src.read_bytes()
            if filename == "SKILL.md":
                header = data.decode().split("---\n", 2)
                if len(header) != 3 or header[0] or f"name: {name}" not in header[1].splitlines():
                    raise ValueError(f"Skill name or frontmatter mismatch in {src}")
            for provider in providers:
                root = ROOTS[provider]
                dest = root / name / filename
                check_directory(dest.parent)
                if dest.parent.resolve() != roots[provider] / name / Path(filename).parent:
                    raise ValueError(f"Refusing a linked directory inside {root}: {dest.parent}")
                key = f"{provider}/{name}/{filename}"
                manifest[key] = digest(data)
                if dest.is_symlink():
                    # Legacy Claude installs can link individual files to the Codex copy.
                    targets = {p / name / filename for p in roots.values()}
                    if dest.resolve() not in targets or not dest.is_file():
                        raise ValueError(f"Refusing an unknown or broken link at {dest}")
                if dest.exists() and not dest.is_file():
                    raise ValueError(f"Expected a regular file at {dest}")
                old = dest.read_bytes() if dest.exists() else None
                if old == data and not dest.is_symlink() and dest.stat().st_nlink == 1:
                    continue
                if old != data and not dest.is_symlink():
                    for other in roots.keys() - set(providers):
                        alias = roots[other] / name / filename
                        if alias.resolve() == dest.resolve():
                            raise ValueError(f"Include {other} too. {alias} points at {dest}")
                if old is not None and old != data and previous.get(key) != digest(old) and name not in replace:
                    conflicts.append(f"{key} differs locally. Review it before using --replace {name}")
                changes.append((key, dest, old, data))
    return changes, conflicts, manifest


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--dry-run", action="store_true", help="Show the plan and conflicts without writes.")
    mode.add_argument("--check", action="store_true", help="Exit nonzero on any missing or outdated file.")
    parser.add_argument("--provider", choices=ROOTS, action="append", help="Limit to a provider. Repeatable.")
    parser.add_argument("--replace", choices=SKILLS, action="append", default=[],
                        help="Back up and replace local edits to this skill. Repeatable.")
    parser.add_argument("skills", nargs="*", metavar="SKILL", help="Install only these skill names.")
    args = parser.parse_args()
    names = list(dict.fromkeys(args.skills or SKILLS))
    providers = list(dict.fromkeys(args.provider or ROOTS))
    for name in names:
        if name not in SKILLS:
            parser.error(f"unknown skill {name}")
    state = STATE / "installed.json"
    check_directory(STATE / "backups")
    if state.is_symlink() or (state.exists() and not state.is_file()):
        raise ValueError(f"Expected a regular install record at {state}")
    previous = json.loads(state.read_text()) if state.exists() else {}
    if not isinstance(previous, dict):
        raise ValueError(f"Invalid install record at {state}")
    changes, conflicts, manifest = plan(names, providers, previous, set(args.replace))
    for key, _, old, _ in changes:
        print("Add" if old is None else "Update", key)
    if conflicts:
        print("\n".join(conflicts), file=sys.stderr)
        return 2
    if not (args.check or args.dry_run):
        # Snapshot all old bytes before replacing any linked provider files.
        if any(old is not None for _, _, old, _ in changes):
            backups = STATE / "backups"
            backups.mkdir(parents=True, exist_ok=True)
            backup = Path(tempfile.mkdtemp(dir=backups, prefix="before-"))
            for key, _, old, _ in changes:
                if old is not None:
                    write(backup / key, old)
            print("Backups:", backup)
        for _, dest, _, data in changes:
            write(dest, data)
        if manifest != previous:
            write(state, (json.dumps(manifest, sort_keys=True, indent=2) + "\n").encode())
    action = "files would change" if args.dry_run or args.check else "files changed"
    print(f"{len(names)} skills, {len(providers)} providers, {len(changes)} {action}.")
    return int(args.check and bool(changes))


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError, RuntimeError) as error:
        sys.exit(f"Install error: {error}")
