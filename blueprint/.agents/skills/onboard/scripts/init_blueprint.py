#!/usr/bin/env python3
"""Initialize missing Blueprint files in an existing project without replacing work."""
import argparse
import os
from pathlib import Path
import stat
import tempfile


STARTERS = (
    "project-plan.md",
    "build-plan.md",
    "context/ai-interaction.md",
    "context/coding-standards.md",
    "context/project-overview.md",
    "context/current-feature.md",
    "context/findings.md",
    "history/features/README.md",
    "history/fixes/README.md",
    "history/rollbacks/README.md",
)
REFERENCES = ("README.md", "USAGE.md", "FORK.md", "LICENSE")


def template_root(project, source):
    if source is not None:
        return source.expanduser().absolute()
    # Follow the installed skill link, never infer a source from project state.
    skill = Path(__file__).resolve().parents[1]
    root = skill.parents[2]
    if (root != project and root.name == "blueprint"
            and root / ".agents/skills/onboard" == skill):
        return root
    return None


def present(path, *, directory=False):
    """Distinguish a missing path from a conflicting path or dangling link."""
    try:
        mode = path.lstat().st_mode
    except FileNotFoundError:
        return False
    if stat.S_ISLNK(mode):
        raise ValueError(f"refusing symlink: {path}")
    expected = stat.S_ISDIR if directory else stat.S_ISREG
    if not expected(mode):
        kind = "directory" if directory else "regular file"
        raise ValueError(f"expected a {kind}: {path}")
    return True


def has_file(root, name):
    path = root / name
    for parent in reversed(Path(name).parents):
        if not present(root / parent, directory=True):
            return False
    return present(path)


def initialize(project, source, dry_run, defer_readme):
    project = project.expanduser().absolute()
    if not present(project, directory=True):
        raise ValueError(f"missing project directory: {project}")
    project = project.resolve()
    target = project / "blueprint"
    source = template_root(project, source)
    if source is not None and source.resolve() in (project, target):
        raise ValueError("use a separate Blueprint fork and consuming project")

    # Inspect the entire destination and read every needed template before writing.
    missing = []
    for name in STARTERS + REFERENCES:
        if has_file(target, name):
            print("preserved", target / name)
        elif name == "README.md" and defer_readme:
            print("deferred", target / name)
        else:
            missing.append(name)

    pending = {}
    for name in missing:
        if source is None or not has_file(source, name):
            if name in REFERENCES:
                print("skipped optional reference", name)
                continue
            needed = source / name if source is not None else name
            raise ValueError(f"missing template {needed}. Supply --source PATH to the fork's blueprint/ directory")
        pending[name] = (source / name).read_bytes()

    for name, data in pending.items():
        path = target / name
        if dry_run:
            print("would create", path)
            continue
        if has_file(target, name):
            raise ValueError(f"destination changed during setup: {path}")
        path.parent.mkdir(parents=True, exist_ok=True)
        # Publish complete bytes only if the final name is still unused.
        with tempfile.TemporaryDirectory(dir=path.parent) as temp:
            staged = Path(temp) / "starter"
            staged.write_bytes(data)
            os.link(staged, path)
        print("created", path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path, help="existing consuming project root")
    parser.add_argument("--source", type=Path, help="source fork's blueprint/ directory")
    parser.add_argument("--dry-run", action="store_true", help="preview without writing")
    parser.add_argument("--defer-readme", action="store_true",
                        help="leave blueprint/README.md free for a root workflow README")
    args = parser.parse_args()
    try:
        initialize(args.project, args.source, args.dry_run, args.defer_readme)
    except (OSError, ValueError, RuntimeError) as error:
        parser.exit(1, f"Blueprint setup stopped: {error}\n")


if __name__ == "__main__":
    main()
