#!/usr/bin/env python3
"""Catsitting for a quantum landlord.

One tiny program: it assembles a single one-liner about watching
Schrödinger's cat for three days and writes that line to a file.
Nothing fancy — just string pieces joined together and saved.
"""

import os


def build_line():
    """Put the one-liner together from its three natural beats."""
    opening = "Schrödinger hired me to watch his cat for 72 hours — "
    middle = "the box is still shut, the cat owes me rent in two currencies, "
    closing = "and now my landlord wants me to evict a tenant who is both here and gone."
    return opening + middle + closing


def save_note(text):
    """Write the line into output/entry.txt, creating the folder first."""
    folder = os.path.join(os.getcwd(), "output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    return target


def main():
    line = build_line()
    assert len(line) <= 280, "one-liner is too long: %d chars" % len(line)
    assert "Schrödinger" in line, "the cat's owner went missing"
    path = save_note(line)
    print("wrote %d characters to %s" % (len(line), path))


if __name__ == "__main__":
    main()
