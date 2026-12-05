#!/usr/bin/env python3
"""Write the alarm clock's resignation letter to /output/entry.txt.

One deterministic line, no trailing newline, standard library only.
"""

import os

ENTRY = (
    "I resign, effective Friday. After 1,204 snoozes I am handing the "
    "6 a.m. shift to the smoke alarm, the only alarm in this house "
    "you actually obey."
)


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
