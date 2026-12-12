#!/usr/bin/env python3
"""Funniest Loading Screen Tip for Real Life — make.fun entry.

Writes one loading-screen tip for surviving everyday adult life to
/output/entry.txt.
"""

import os

TIP = (
    "Tip: Pressing 'Remind Me Tomorrow' does not skip the boss fight; "
    "it only schedules it for when your health bar is lower."
)


def main() -> None:
    os.umask(0o022)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(TIP + "\n")
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
