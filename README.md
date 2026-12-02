# File Organizer CLI

A lightweight Python command-line utility that sorts files in a target directory into categories based on their file extensions.

## Installation

1. Clone the repository or download the `v0.1.0` source archive:

```bash
git clone [https://github.com/Cinar63/file-organizer-cli.git](https://github.com/Cinar63/file-organizer-cli.git)
cd file-organizer-cli
```

2. Ensure Python 3 is installed (no external packages required):

```bash
python --version
```

## Quickstart

Preview planned moves first with `--dry-run`:

```bash
python organizer.py /path/to/target-folder --dry-run
```

Apply changes with a custom configuration and remove empty subdirectories:

```bash
python organizer.py /path/to/target-folder --config config.json --clean-empty
```

## Features

- Uses only the Python standard library with zero external dependencies.
- Supports `--dry-run` to preview planned file moves without modifying files.
- Prevents overwrites on name collisions by appending numeric suffixes (`file_1.ext`).
- Supports custom JSON category mappings via `--config`.
- Optionally removes empty subdirectories after organizing with `--clean-empty`.

## Usage

```bash
# Organize the current directory
python organizer.py

# Preview changes in a specific folder without moving files
python organizer.py /path/to/folder --dry-run

# Organize using a custom JSON configuration and remove empty folders
python organizer.py /path/to/folder --config config.json --clean-empty
```
