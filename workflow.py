#!/usr/bin/env python3
"""Bootstrap a project without replacing files. Python 3.9+, standard library."""
import argparse
from pathlib import Path
import re
from urllib.parse import unquote, urlsplit

HERE = Path(__file__).resolve().parent
TEMPLATES = HERE / "templates"
FILES = ("AGENTS.md", "CLAUDE.md", "CURRENT.md", "README.md",
         "knowledge/README.md", "knowledge/mission.md")
FIELDS = ("goal", "why", "success", "next", "state", "limits")


def plan(root):
    if not root.is_dir():
        raise SystemExit("Choose an existing project directory.")
    tree = root / "knowledge"
    if tree.is_symlink() or (tree.exists() and not tree.is_dir()):
        raise SystemExit("Review the existing knowledge path manually.")
    missing = []
    for name in FILES:
        path = root / name
        if path.is_symlink() or path.exists():
            print("keep  ", name)
        else:
            print("create", name)
            missing.append(name)
    return missing


def create(root, mode, values):
    if mode == "init" and ((root / ".git").is_file() or
                           any(p.name not in {".git", ".DS_Store"} for p in root.iterdir())):
        raise SystemExit("Existing files found. Review with plan before adopting.")
    missing = plan(root)
    rendered = {}
    for name in missing:
        source = (TEMPLATES / name).read_text(encoding="utf-8")
        rendered[name] = re.sub(r"{{(\w+)}}", lambda m: values[m[1]], source)
    for name, body in rendered.items():
        path = root / name
        path.parent.mkdir(exist_ok=True)
        with path.open("x", encoding="utf-8") as out:
            out.write(body)


def check(root):
    errors = []
    for name in FILES:
        path = root / name
        if not path.is_file() or not path.stat().st_size:
            errors.append(f"Missing or empty: {name}")
    pages = [root / name for name in ("AGENTS.md", "CURRENT.md")]
    pages += sorted((root / "knowledge").rglob("*.md"))
    for page in pages:
        if not page.is_file():
            continue
        body = page.read_text(encoding="utf-8")
        if re.search(r"{{(project|goal|why|success|state|limits|next)}}", body):
            errors.append(f"Unfilled template in {page}")
        for ref in re.findall(r"\]\(([^)\s]+)\)", body):
            url = urlsplit(ref)
            if not url.scheme and not url.netloc and url.path:
                if not (page.parent / unquote(url.path)).exists():
                    errors.append(f"{page}: missing {ref}")
    if errors:
        raise SystemExit("\n".join(errors))
    print("Core files and simple local Markdown link targets checked.")


def install():
    home = Path.home()
    links = {home / ".agents/project-workflow": HERE}
    for base in (".codex", ".claude"):
        for skill in ("init-project", "migrate-project"):
            links[home / base / "skills" / skill] = HERE / "skills" / skill
    for link, source in links.items():
        if link.is_symlink() and link.resolve() == source:
            continue
        if link.exists() or link.is_symlink():
            raise SystemExit(f"Existing path, left unchanged: {link}")
    for link, source in links.items():
        if not link.is_symlink():
            link.parent.mkdir(parents=True, exist_ok=True)
            link.symlink_to(source, target_is_directory=True)
        print(link, "->", source)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("install", help="link checkout and both skills into user directories")
    for mode in ("plan", "init", "adopt", "check"):
        sub = commands.add_parser(mode)
        sub.add_argument("root", type=Path)
        if mode in ("init", "adopt"):
            for field in FIELDS:
                default = {"state": "Project structure initialized. Implementation pending.",
                           "limits": "No work launched by initialization."}.get(field) if mode == "init" else None
                sub.add_argument("--" + field, required=default is None, default=default)
    args = parser.parse_args()
    if args.command == "install":
        return install()
    root = args.root.resolve()
    if not root.is_dir():
        parser.error("Choose an existing project directory.")
    if args.command == "check":
        return check(root)
    if args.command == "plan":
        return plan(root)
    if root in (Path.home(), Path.home() / "dev", Path.home() / "dev/team", Path(root.anchor)):
        parser.error("Select a dedicated project directory.")
    values = {key: getattr(args, key).strip() for key in FIELDS}
    if not all(values.values()):
        parser.error("Project details cannot be blank.")
    create(root, args.command, dict(values, project=root.name))


if __name__ == "__main__":
    main()
