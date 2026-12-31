#!/usr/bin/env python3
"""Take whole families out of the public gallery.

  scripts/hide_families.py <family> [family ...]

Adds the names to docs/gallery/hidden.json (which the gallery scripts skip), deletes their pictures, drops them from
the manifests and examples.json, removes their pictures from README.md and docs/families.md, redraws the contact sheet
and rewrites docs/gallery/big/README.md. Run with no name to apply the list again.
"""
import json
import os
import re
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GALLERY = os.path.join(ROOT, "docs", "gallery")
BIG = os.path.join(GALLERY, "big")
LIST = os.path.join(GALLERY, "hidden.json")


def hidden():
    if not os.path.exists(LIST):
        return set()
    with open(LIST, encoding="utf-8") as f:
        return set(json.load(f))


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def write(path, text):
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def filter_json(path, change, end=""):
    write(path, json.dumps(change(json.loads(read(path))), indent=1, ensure_ascii=False) + end)


def main(names):
    bad = [n for n in names if not re.fullmatch(r"[a-z_]+", n)]
    if bad:
        sys.exit(f"not a family name: {', '.join(bad)}")
    fams = hidden() | set(names)
    write(LIST, json.dumps(sorted(fams), indent=1) + "\n")

    for fam in fams:
        for section in ("vanilla", "tno", "tfr"):
            shutil.rmtree(os.path.join(BIG, section, fam), ignore_errors=True)
        single = os.path.join(GALLERY, fam + ".webp")
        if os.path.exists(single):
            os.remove(single)

    def keep(d):
        d["images"] = [e for e in d["images"] if e["family"] not in fams]
        return d

    filter_json(os.path.join(GALLERY, "manifest.json"), keep, "\n")
    filter_json(os.path.join(BIG, "manifest.json"), keep)
    filter_json(os.path.join(GALLERY, "examples.json"), lambda d: {k: v for k, v in d.items() if k not in fams})

    tag = re.compile(r'<img [^>]*src="(?:docs/)?gallery/(?:%s)\.webp"[^>]*>\n*' % "|".join(sorted(fams)))
    for path in (os.path.join(ROOT, "README.md"), os.path.join(ROOT, "docs", "families.md")):
        write(path, tag.sub("", read(path)))

    script = lambda name, *args: subprocess.run([sys.executable, os.path.join(ROOT, "scripts", name), ROOT, *args], check=True)
    script("update_examples.py", "--only", "none")  # keeps every example, redraws the contact sheet
    script("build_gallery_site.py", "--pages-only")


if __name__ == "__main__":
    main(sys.argv[1:])
