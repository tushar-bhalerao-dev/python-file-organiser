"""Organise files in a folder into category subfolders by extension.

Usage:
    python organiser.py <folder> [--dry-run]

Examples:
    python organiser.py ~/Downloads --dry-run   # preview only, moves nothing
    python organiser.py ~/Downloads             # organise for real
"""

import argparse
import shutil
import sys
from collections import Counter
from pathlib import Path

CATEGORIES = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg"},
    "Documents": {".pdf", ".doc", ".docx", ".txt", ".md", ".xls", ".xlsx", ".ppt", ".pptx", ".csv"},
    "Audio": {".mp3", ".wav", ".ogg", ".flac"},
    "Video": {".mp4", ".mkv", ".mov", ".avi", ".webm"},
    "Archives": {".zip", ".rar", ".7z", ".tar", ".gz"},
    "Code": {".py", ".js", ".html", ".css", ".json", ".java", ".c", ".cpp"},
}

EXTENSION_TO_CATEGORY = {
    extension: category
    for category, extensions in CATEGORIES.items()
    for extension in extensions
}


def category_for(path: Path) -> str:
    """Return the category folder name for a file."""
    return EXTENSION_TO_CATEGORY.get(path.suffix.lower(), "Others")


def unique_destination(destination: Path) -> Path:
    """Avoid overwriting: report.pdf -> report (1).pdf, report (2).pdf, ..."""
    if not destination.exists():
        return destination
    counter = 1
    while True:
        candidate = destination.with_name(
            f"{destination.stem} ({counter}){destination.suffix}"
        )
        if not candidate.exists():
            return candidate
        counter += 1


def organise(folder: Path, dry_run: bool = False) -> Counter:
    """Move every file in *folder* into its category subfolder.

    Returns a Counter of how many files went to each category.
    Subfolders themselves are left untouched.
    """
    counts: Counter = Counter()
    for item in sorted(folder.iterdir()):
        if not item.is_file():
            continue
        category = category_for(item)
        target_dir = folder / category
        destination = unique_destination(target_dir / item.name)
        if dry_run:
            print(f"[dry-run] {item.name} -> {category}/{destination.name}")
        else:
            target_dir.mkdir(exist_ok=True)
            shutil.move(str(item), str(destination))
            print(f"Moved {item.name} -> {category}/{destination.name}")
        counts[category] += 1
    return counts


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Organise files by category.")
    parser.add_argument("folder", help="Folder to organise, e.g. ~/Downloads")
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview the changes without moving any files",
    )
    args = parser.parse_args(argv)

    folder = Path(args.folder).expanduser()
    if not folder.is_dir():
        print(f"Error: {folder} is not a folder.", file=sys.stderr)
        return 1

    counts = organise(folder, dry_run=args.dry_run)

    print("\nSummary")
    print("-------")
    if not counts:
        print("No files found to organise.")
    for category, total in sorted(counts.items()):
        print(f"{category}: {total} file(s)")
    print(f"Total: {sum(counts.values())} file(s)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
