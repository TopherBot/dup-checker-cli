#!/usr/bin/env python3
"""dup_checker.py – Detect duplicate files in a given directory.

Prints groups of duplicate files (same SHA‑256). Works on any OS.
"""

import sys
import os
import hashlib

def hash_file(path, blocksize=65536):
    """Return SHA‑256 hex digest of *path*.
    Reads the file in chunks to keep memory usage low.
    """
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(blocksize), b""):
            h.update(block)
    return h.hexdigest()

def find_duplicates(root):
    """Walk *root* and return a list of duplicate groups.
    Each group is a list of file paths that share the same hash.
    """
    hashes = {}
    for dirpath, _, filenames in os.walk(root):
        for name in filenames:
            fp = os.path.join(dirpath, name)
            try:
                file_hash = hash_file(fp)
            except OSError as e:
                print(f"[WARN] Skipping {fp}: {e}", file=sys.stderr)
                continue
            hashes.setdefault(file_hash, []).append(fp)
    return [paths for paths in hashes.values() if len(paths) > 1]

def main():
    if len(sys.argv) != 2:
        print("Usage: python dup_checker.py <directory>", file=sys.stderr)
        sys.exit(1)
    root = sys.argv[1]
    if not os.path.isdir(root):
        print(f"Error: {root} is not a directory", file=sys.stderr)
        sys.exit(1)
    dup_groups = find_duplicates(root)
    if not dup_groups:
        print("No duplicates found.")
        return
    print("Duplicate files:")
    for i, group in enumerate(dup_groups, 1):
        print(f"Group {i}:")
        for p in group:
            print(f"  {p}")

if __name__ == "__main__":
    main()
