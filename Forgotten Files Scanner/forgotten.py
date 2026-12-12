import os
import time
import hashlib
import argparse

SKIP_DIRS = {".git", "__pycache__", ".venv", "venv", "node_modules"}
TEMP_EXTENSIONS = {".tmp", ".temp", ".bak", ".old", ".swp"}

def scan(root, days):
    now = time.time()
    seen = {}
    stats = {
        "scanned": 0,
        "empty": 0,
        "duplicates": 0,
        "old": 0,
        "temporary": 0
    }

    print("\n" + "#"*10 + " FORGOTTEN FILES SCANNER " + "#"*10)
    print("=" * 40)

    for folder, dirs, files in os.walk(root):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]

        for filename in files:
            path = os.path.join(folder, filename)

            try:
                if os.path.islink(path):
                    continue

                stats["scanned"] += 1
                size = os.path.getsize(path)
                modified = os.path.getmtime(path)
                extension = os.path.splitext(filename)[1].lower()

                if size == 0:
                    print(f"Empty: {path}")
                    stats["empty"] += 1

                if now - modified > days * 86400:
                    print(f"Old: {path}")
                    stats["old"] += 1

                if extension in TEMP_EXTENSIONS:
                    print(f"Temporary: {path}")
                    stats["temporary"] += 1

                digest = hashlib.sha256()

                with open(path, "rb") as file:
                    for chunk in iter(lambda: file.read(8192), b""):
                        digest.update(chunk)

                file_hash = digest.hexdigest()

                if file_hash in seen:
                    print(f"Duplicate: {path} == {seen[file_hash]}")
                    stats["duplicates"] += 1
                else:
                    seen[file_hash] = path

            except (OSError, PermissionError) as error:
                print(f"Skipped: {path} ({error})")

    print("\n" + "=" * 40)
    print("SCAN SUMMARY")
    print("=" * 40)

    for key, value in stats.items():
        print(f"{key.capitalize():<15}: {value}")

    print("\nScan completed successfully!")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Find forgotten files in your project."
    )

    parser.add_argument(
        "path", nargs="?", default=".",
        help="Project directory to scan"
    )

    parser.add_argument(
        "--days", type=int, default=90,
        help="Mark files older than this many days"
    )

    args = parser.parse_args()

    if args.days < 0:
        parser.error("--days must be zero or greater")

    if not os.path.isdir(args.path):
        parser.error("The specified directory does not exist")

    scan(args.path, args.days)
