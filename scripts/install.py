"""Install the four skills together. Python 3.10+, standard library only."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
FILES = (
    "j-mode/references/principles.md",
    "j-mode/references/delegation.md",
    "j-mode/references/workflow.md",
    "j-mode/references/orchestration.md",
    "j-mode/references/verification.md",
    "j-mode/references/handoff.md",
    "j-mode/references/pstack.md",
    "j-mode/templates/Plan.md",
    "j-mode/templates/Review.md",
    "j-mode/templates/ReviewPack.md",
    "j-mode/SKILL.md",
    "planner/SKILL.md",
    "implementer/SKILL.md",
    "reviewer/SKILL.md",
)
STATE = ".j-workflow.json"


def digest(data):
    return hashlib.sha256(data).hexdigest()


def package():
    source = ROOT / "skills"
    data = {}
    for name in FILES:
        path = source / name
        raw = path.read_bytes()
        text = raw.decode("utf-8").replace("\r\n", "\n")
        if text.startswith("\ufeff") or not text.strip():
            raise ValueError(f"Invalid UTF-8 document: {name}")
        if path.name == "SKILL.md":
            header = text.split("---\n", 2)
            if (len(header) != 3 or header[0] or
                    f"name: {path.parent.name}" not in header[1].splitlines() or
                    not re.search(r"^description: \S", header[1], re.M)):
                raise ValueError(f"Invalid skill metadata: {name}")
        for link in re.findall(r"\]\(([^)]+)\)", text):
            target = (path.parent / link).resolve().relative_to(source).as_posix()
            if target not in FILES:
                raise ValueError(f"Unpackaged link: {name} -> {link}")
        data[name] = raw
    state = {"version": (ROOT / "VERSION").read_text().strip(),
             "files": {k: digest(v) for k, v in data.items()}}
    data[STATE] = (json.dumps(state, indent=2) + "\n").encode()
    return data


def replace(path, raw):
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent, delete=False) as stream:
        temp = Path(stream.name)
        stream.write(raw)
    try:
        temp.replace(path)
    finally:
        temp.unlink(missing_ok=True)


def install(args):
    project = args.project.resolve(strict=True)
    if not project.is_dir():
        raise ValueError("Expected a project directory")
    data = package()
    pending = []
    conflicts = []
    for folder in ((".agents", ".kiro") if args.kiro else (".agents",)):
        base = project / folder / "skills"
        for name in data:
            path = base / name
            if path.resolve() != path or path.is_symlink():
                raise ValueError(f"Linked destination: {path}")
        state = base / STATE
        saved = json.loads(state.read_bytes()) if state.exists() else {}
        if not isinstance(saved, dict) or not isinstance(saved.get("files", {}), dict):
            raise ValueError(f"Invalid manifest: {state}")
        for name, raw in data.items():
            path = base / name
            before = path.read_bytes() if path.exists() else None
            if before == raw:
                continue
            if before is not None and (not args.update or
                    (name != STATE and saved.get("files", {}).get(name) != digest(before))):
                conflicts.append(path)
            pending.append((path, raw))
    for path in conflicts:
        print("CONFLICT", path)
    if args.check or args.dry_run or conflicts:
        for path, _ in pending:
            print("DIFF", path)
        if conflicts or (args.check and pending):
            return 1
    else:
        for path, raw in pending:
            replace(path, raw)
            if path.read_bytes() != raw:
                raise OSError(f"Write verification failed: {path}")
    print("Files per target:", len(FILES), "Changes:", len(pending))
    return 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--project", required=True, type=Path)
    parser.add_argument("--kiro", action="store_true", help="Also install .kiro/skills")
    parser.add_argument("--update", action="store_true", help="Upgrade unmodified files")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--dry-run", action="store_true")
    mode.add_argument("--check", action="store_true")
    try:
        sys.exit(install(parser.parse_args()))
    except (OSError, ValueError) as error:
        sys.exit(str(error))
