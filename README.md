# File Organizer CLI

[![Tests](https://img.shields.io/github/actions/workflow/status/Cinar63/file-organizer-cli/tests.yml?branch=main&label=Tests)](https://github.com/Cinar63/file-organizer-cli/actions/workflows/tests.yml)

A lightweight Python command-line utility that sorts files in a target directory into categories based on their file extensions.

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
