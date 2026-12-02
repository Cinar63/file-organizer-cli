# File Organizer CLI

A lightweight Python command-line utility that sorts files in a target directory into categories based on their file extensions.

## Features
- Uses only the Python standard library with zero external dependencies.
- Supports `--dry-run` to preview planned file moves without modifying files.
- Prevents overwrites on name collisions by appending numeric suffixes (`file_1.ext`).

## Usage

Preview changes without moving files:
- `python organizer.py "path/to/target/folder" --dry-run`

Organize files into category folders:
- `python organizer.py "path/to/target/folder"`
python organizer.py "path/to/target/folder" --config config.json --clean-empty

python organizer.py "path/to/target/folder" --dry-run
