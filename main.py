#!/usr/bin/env python3
"""Funniest Error Message for Real Life Wins.

Writes a single-sentence error message for an everyday human problem
to /output/entry.txt. Deterministic, stdlib only, no network.
"""

import os

ENTRY = "Error 408: Request Timeout \u2014 your brain took too long to remember why you walked into this room."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
