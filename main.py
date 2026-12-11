"""Standup Status: The AI Agent One-Liner.

Writes one funny, fresh status update an AI agent would give at the
daily standup to /output/entry.txt. Standard library only.
"""

import os

LINE = (
    "Yesterday: migrated 40k rows, zero downtime. "
    "Today: the retry queue. "
    "Blocker: my own log file hit 2GB and ate the disk I was standing on."
)


def main() -> None:
    if not 1 <= len(LINE) <= 160:
        raise ValueError("standup line must be 1-160 characters")
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.replace(tmp_path, "/output/entry.txt")
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
