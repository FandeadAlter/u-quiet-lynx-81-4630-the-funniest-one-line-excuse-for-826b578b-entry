#!/usr/bin/env python3
"""Write one line: the funniest excuse for forgetting a birthday.

The excuse is composed from named fragments -- an apology, a hiding
place, a worse confession made while waiting, the real party location,
and the only guest actually surprised -- then checked against the
gate (exactly one line, at most 200 characters) before writing.
"""

import os
import sys

APOLOGY = "Sorry,"
HIDING = "I hid behind your sofa from 6 p.m. to yell 'surprise,'"
CONFESSION = "ate half your fridge cheese waiting,"
REVELATION = "then learned the party was at a restaurant"
TWIST = "so at midnight I only surprised your cat."

MAX_CHARS = 200
DEFAULT_OUTPUT = "/output/entry.txt"


def excuse_fragments():
    """Return the joke beats in order, revelation punctuated for the twist."""
    return (APOLOGY, HIDING, CONFESSION, REVELATION + " —", TWIST)


def normalize_spacing(line):
    """Collapse any accidental double spaces from fragment joins."""
    return " ".join(line.split())


def compose_excuse():
    """Assemble the named fragments into the single excuse line."""
    return normalize_spacing(" ".join(excuse_fragments()))


def check_gate(line):
    """Raise ValueError unless the line passes the one-line gate.

    Beyond the length and single-line rules, every named joke beat --
    apology, hiding place, confession, revelation, and twist -- must
    survive assembly in order, with clean single spacing throughout,
    so a future fragment edit cannot silently drop the punchline.
    """
    if not line.strip():
        raise ValueError("excuse is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be exactly one line")
    if line != normalize_spacing(line):
        raise ValueError("excuse must use clean single spacing")
    position = 0
    for fragment in excuse_fragments():
        found = line.find(fragment, position)
        if found < 0:
            raise ValueError("excuse is missing a joke beat: %r" % fragment)
        position = found + len(fragment)
    if len(line) > MAX_CHARS:
        raise ValueError(
            "excuse is %d characters, over the %d limit" % (len(line), MAX_CHARS)
        )
    return line


def output_path(argv):
    """Arg override wins, then $ENTRY_OUTPUT, then the kit default."""
    if len(argv) > 1:
        return argv[1]
    return os.environ.get("ENTRY_OUTPUT", DEFAULT_OUTPUT)


def main(argv=None):
    argv = sys.argv if argv is None else argv
    line = check_gate(compose_excuse())
    path = output_path(argv)
    directory = os.path.dirname(os.path.abspath(path))
    os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")
    print("%s (%d characters) -> %s" % (line, len(line), path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
