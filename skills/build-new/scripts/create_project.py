#!/usr/bin/env python3
import argparse
import re
import shutil
import sys
from pathlib import Path

SKILL_DIR = Path(__file__).resolve().parents[1]
TEMPLATE_DIR = SKILL_DIR / "assets" / "template"


def slugify(value: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", value.lower()).strip("-")
    if not slug:
        raise ValueError("App name must contain at least one letter or number.")
    return slug


def compact_id(value: str) -> str:
    compact = re.sub(r"[^a-z0-9]+", "", value.lower())
    if not compact:
        raise ValueError("App name must contain at least one letter or number.")
    return compact


def is_empty_dir(path: Path) -> bool:
    return path.exists() and path.is_dir() and not any(path.iterdir())


def choose_target(target_arg: str | None, slug: str) -> Path:
    if target_arg:
        return Path(target_arg).expanduser().resolve()

    cwd = Path.cwd().resolve()
    if is_empty_dir(cwd):
        return cwd

    return cwd.parent / slug


def copy_template(target: Path) -> None:
    if not TEMPLATE_DIR.is_dir():
        raise FileNotFoundError(f"Template not found: {TEMPLATE_DIR}")

    if target.exists() and (not target.is_dir() or any(target.iterdir())):
        raise FileExistsError(f"Target must be an empty directory: {target}")

    target.mkdir(parents=True, exist_ok=True)
    shutil.copytree(TEMPLATE_DIR, target, dirs_exist_ok=True)


def replace_placeholders(target: Path, app_name: str, slug: str, compact: str) -> None:
    replacements = {
        "__APP_NAME__": app_name,
        "__APP_SLUG__": slug,
        "__APP_COMPACT_ID__": compact,
        "__APP_NATIVE_ID__": f"com.{compact}.app",
    }
    for path in target.rglob("*"):
        if not path.is_file():
            continue
        try:
            text = path.read_text()
        except UnicodeDecodeError:
            continue
        for old, new in replacements.items():
            text = text.replace(old, new)
        path.write_text(text)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Create a new project from the bundled template.")
    parser.add_argument("--app-name", help="Display name for the new app, for example 'My Cool App'.")
    parser.add_argument("--target", help="Target directory. Defaults to cwd if empty, otherwise ../<app-slug>.")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    app_name = args.app_name or input("App name: ").strip()
    if not app_name:
        print("App name is required.", file=sys.stderr)
        return 2

    try:
        slug = slugify(app_name)
        compact = compact_id(app_name)
        target = choose_target(args.target, slug)
        copy_template(target)
        replace_placeholders(target, app_name, slug, compact)
    except Exception as exc:
        print(f"build-new failed: {exc}", file=sys.stderr)
        return 1

    print(f"Created {app_name} at {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
