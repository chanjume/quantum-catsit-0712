#!/usr/bin/env python3
"""Quantum One-Liner Sprint entry: a quantum computer speaks.

The line: Schrodinger catsits for 72 hours, the cat starts owing rent
in two currencies at once, and the landlord wants an eviction.
"""
from pathlib import Path

LINE = (
    "Schrödinger hired me to watch his cat for 72 hours — the box is still shut, "
    "the cat owes me rent in two currencies, and now my landlord wants me to evict "
    "a tenant who is both here and gone."
)


def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
