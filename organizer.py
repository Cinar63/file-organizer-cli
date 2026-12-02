import argparse
import shutil
from pathlib import Path

CATEGORIES = {
    "Belgeler": {".pdf", ".doc", ".docx", ".txt", ".md", ".xlsx", ".csv"},
    "Gorseller": {".png", ".jpg", ".jpeg", ".webp", ".gif"},
    "Arsivler": {".zip", ".rar", ".7z", ".tar", ".gz"},
    "Kod": {".py", ".js", ".ts", ".html", ".css", ".json", ".ini"},
    "Medya": {".mp4", ".mkv", ".mp3", ".wav"},
}


def find_category(ext: str) -> str:
    ext = ext.lower()
    for category, extensions in CATEGORIES.items():
        if ext in extensions:
            return category
    return "Diger"


def organize_folder(target_dir: Path, dry_run: bool = False) -> dict[str, int]:
    if not target_dir.exists() or not target_dir.is_dir():
        raise FileNotFoundError(f"Gecerli bir klasor bulunamadi: {target_dir}")

    summary: dict[str, int] = {}

    for item in target_dir.iterdir():
        if item.is_dir():
            continue

        category = find_category(item.suffix)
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

    return summary


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Belirtilen klasordeki dosyalari uzantilarina gore kategorilere ayirir."
    )
    parser.add_argument("path", help="Duzenlenecek hedef klasor yolu")
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Dosyalari tasimadan hangi klasore gideceklerini listeler",
    )
    args = parser.parse_args()

    target = Path(args.path).expanduser().resolve()
    result = organize_folder(target, dry_run=args.dry_run)

    mode_label = "Onizleme (Dry-Run)" if args.dry_run else "Tamamlanan Islemler"
    print(f"=== {mode_label}: {target} ===")
    if not result:
        print("Tasinacak dosya bulunamadi.")
        return

    for category, count in sorted(result.items()):
        print(f"- {category}: {count} dosya")


if __name__ == "__main__":
    main()
