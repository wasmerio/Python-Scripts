# Forgotten Files Scanner
A small script that helps to find files that might have been forgotten about in the projects.

It scans a directory and looks for empty files, duplicates, old files, and temporary files that may no longer be needed.

## Features
- Find empty files
- Detects duplicate files
- Shows files that haven't been modified in a while. (90 days by default)
- Find temporary files like `.tmp`, `.bak` and `.swp`.
- Displays summary after scanning.

## Usage:
### Scan the current directory:
```bash
python forgotten.py
```

### Scan a specific project folder:
```bash
python forgotten.py ./my-project
```

### Find files older than 30 days:
```bash
python forgotten.py --days 30
```