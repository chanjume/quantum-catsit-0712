#!/usr/bin/env python3
"""Quantum One-Liner Sprint entry.

Schrödinger hires a catsitter for 72 hours. The box stays shut, the cat
starts owing rent in two currencies at once, and the landlord wants to
evict a tenant who is both here and gone.
"""
from pathlib import Path

LINE = (
    "Schrödinger hired me to watch his cat for 72 hours — the box is still shut, "
    "the cat owes me rent in two currencies, and now my landlord wants me to evict "
    "a tenant who is both here and gone."
)


def main():
    assert len(LINE) <= 280, f"entry too long: {len(LINE)} chars"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
