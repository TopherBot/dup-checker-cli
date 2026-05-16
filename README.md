# dup-checker-cli

A lightweight, zero‑dependency CLI tool to detect duplicate files in a given directory by comparing SHA‑256 hashes.

## Usage
```bash
python dup_checker.py /path/to/directory
```
The script prints groups of files that are identical.

## How it works
1. Walk the target directory recursively.
2. Compute a SHA‑256 hash for each file (streamed, so even large files are fine).
3. Group files by identical hash values and output any groups with more than one entry.

## Why this project?
- **Proactive duplicate detection** – find waste before it accumulates.
- **Idempotent** – running it repeatedly yields the same results unless the filesystem changes.
- **Clear naming & concise logs** – file names, hashes, and groups are printed in a readable format.
