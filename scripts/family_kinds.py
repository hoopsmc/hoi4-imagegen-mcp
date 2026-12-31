#!/usr/bin/env python3
"""Copy each family's "what it is" and "never" sentences into the docs.

  scripts/family_kinds.py

The sentences live in crates/imagegen-core/data/family-kinds.toml. This writes the table of docs/reference.md and the
lines under each family heading of docs/families.md. A family without sentences is left out.
"""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
START, END = "<!-- family-kinds -->", "<!-- /family-kinds -->"


def read(*parts):
    with open(os.path.join(ROOT, *parts), encoding="utf-8") as f:
        return f.read()


def write(text, *parts):
    with open(os.path.join(ROOT, *parts), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def main():
    # the file holds only [family] tables of two one-line strings, so no TOML library is needed (Python 3.11 has one)
    entry = re.compile(r'^\[([a-z_]+)\]\nis = "([^"\n]+)"\nnever = "([^"\n]+)"$', re.M)
    text = read("crates", "imagegen-core", "data", "family-kinds.toml")
    kinds = {name: {"is": a, "never": b} for name, a, b in entry.findall(text)}

    rows = "".join(f"| `{name}` | {k['is']} | {k['never']} |\n" for name, k in kinds.items())
    table = f"{START}\n| Family | What it is | Never |\n|---|---|---|\n{rows}{END}"
    text = read("docs", "reference.md")
    block = re.compile(re.escape(START) + ".*?" + re.escape(END), re.S)
    write(block.sub(lambda _: table, text), "docs", "reference.md")

    text = read("docs", "families.md")
    text = re.sub(r"\*\*What it is:\*\* [^\n]*\n\n\*\*Never:\*\* [^\n]*\n\n", "", text)
    for name, k in kinds.items():
        lines = f"### {name}\n\n**What it is:** {k['is']}.\n\n**Never:** {k['never']}.\n\n"
        text = text.replace(f"### {name}\n\n", lines, 1)
    write(text, "docs", "families.md")


if __name__ == "__main__":
    main()
