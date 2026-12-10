#!/usr/bin/env python3
"""One-sentence dev horror story entry.

Writes a single-sentence horror story (<= 200 characters) to entry.txt.
"""

import os

# The horror story: a Friday deploy, the only backup destroyed, no way back.
# Revised: sharper payoff — not one order lost, but every customer record gone.
STORY = (
    "At 5pm on Friday I deployed straight to production, overwrote the only "
    "database backup to save disk space, and watched the rollback button grey "
    "out as every customer record turned to null."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(STORY)


if __name__ == "__main__":
    main()
