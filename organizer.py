import argparse
import json
import shutil
from pathlib import Path

DEFAULT_CATEGORIES: dict[str, set[str]] = {
    "Documents": {".pdf", ".doc", ".docx", ".txt", ".md", ".xlsx", ".csv"},
    "Images": {".png", ".jpg", ".jpeg", ".webp", ".gif"},
    "Archives": {".zip", ".rar", ".7z", ".tar", ".gz"},
    "Code": {".py", ".js", ".ts", ".html", ".css", ".json", ".ini"},
    "Media": {".mp4", ".mkv", ".mp3", ".wav"},
}


def load_categories(config_path: Path | None) -> dict[str, set[str]]:
    if config_path is None:
        return DEFAULT_CATEGORIES

    resolved = config_path.expanduser().resolve()
    if not resolved.exists():
        raise FileNotFoundError(f"Config file not found: {resolved}")

    data = json.loads(resolved.read_text(encoding="utf-8"))
    raw_categories = data.get("categories", data)
    if not isinstance(raw_categories, dict):
        raise ValueError("Invalid configuration format: 'categories' must be an object.")

    parsed: dict[str, set[str]] = {}
    for category, extensions in raw_categories.items():
        if not isinstance(extensions, list):
            raise ValueError(f"Invalid extensions list for category '{category}'.")
        parsed[str(category)] = {
            ext.lower() if str(ext).startswith(".") else f".{str(ext).lower()}"
            for ext in extensions
        }

    return parsed


def find_category(ext: str, categories: dict[str, set[str]]) -> str:
    ext = ext.lower()
    for category, extensions in categories.items():
        if ext in extensions:
            return category
    return "Other"


def remove_empty_dirs(target_dir: Path, dry_run: bool = False) -> int:
    removed_count = 0
    for subdir in sorted(target_dir.rglob("*"), key=lambda p: len(p.parts), reverse=True):
        if subdir.is_dir() and not any(subdir.iterdir()):
            if not dry_run:
                subdir.rmdir()
            removed_count += 1
    return removed_count


def organize_folder(
    target_dir: Path,
    categories: dict[str, set[str]],
    dry_run: bool = False,
    clean_empty: bool = False,
) -> tuple[dict[str, int], int]:
    if not target_dir.exists() or not target_dir.is_dir():
        raise FileNotFoundError(f"Target directory not found: {target_dir}")

    summary: dict[str, int] = {}

    for item in target_dir.iterdir():
        if item.is_dir():
            continue

        category = find_category(item.suffix, categories)
        dest_folder = target_dir / category
        dest_path = dest_folder / item.name

        if dest_path.exists():
            stem = item.stem
            suffix = item.suffix
            counter = 1
            while dest_path.exists():
                dest_path = dest_folder / f"{stem}_{counter}{suffix}"
                counter += 1

        if not dry_run:
            dest_folder.mkdir(parents=True, exist_ok=True)
            shutil.move(str(item), str(dest_path))

        summary[category] = summary.get(category, 0) + 1

    removed_dirs = remove_empty_dirs(target_dir, dry_run=dry_run) if clean_empty else 0
    return summary, removed_dirs


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Sort files in a target directory into categories by file extension."
    )
    parser.add_argument("path", help="Path to the target directory")
    parser.add_argument(
        "--config",
        type=Path,
        default=None,
        help="Optional path to a JSON configuration file",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview planned moves without modifying files",
    )
    parser.add_argument(
        "--clean-empty",
        action="store_true",
        help="Remove empty subdirectories after organizing",
    )
    args = parser.parse_args()

    categories = load_categories(args.config)
    target = Path(args.path).expanduser().resolve()
    summary, removed_dirs = organize_folder(
        target,
        categories=categories,
        dry_run=args.dry_run,
        clean_empty=args.clean_empty,
    )

    mode_label = "Dry-Run Preview" if args.dry_run else "Completed"
    print(f"=== {mode_label}: {target} ===")
    if not summary:
        print("No files to organize.")
    else:
        for category, count in sorted(summary.items()):
            print(f"- {category}: {count} file(s)")

    if args.clean_empty:
        print(f"- Empty folders removed: {removed_dirs}")


if __name__ == "__main__":
    main()
