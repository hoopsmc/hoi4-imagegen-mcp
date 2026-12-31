#!/usr/bin/env python3
"""Take whole families or single pictures out of the public gallery.

  scripts/hide_families.py <family | family/asset> [...]

Adds the names to docs/gallery/hidden.json (which the gallery scripts skip), deletes their pictures, drops them from
the manifests and examples.json, removes hidden families' pictures from README.md and docs/families.md, gives a family
whose current example went another one, redraws the contact sheet and rewrites docs/gallery/big/README.md.
family/asset applies to every section. Run with no name to apply the list again.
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


def listed():
    if not os.path.exists(LIST):
        return set()
    with open(LIST, encoding="utf-8") as f:
        return set(json.load(f))


def hidden():
    """Families that are hidden as a whole."""
    return {n for n in listed() if "/" not in n}


def hidden_pictures():
    """Single hidden pictures, as family/asset."""
    return {n for n in listed() if "/" in n}


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def write(path, text):
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


def filter_json(path, change, end=""):
    write(path, json.dumps(change(json.loads(read(path))), indent=1, ensure_ascii=False) + end)


def main(names):
    bad = [n for n in names if not re.fullmatch(r"[a-z_]+(/[A-Za-z0-9_-]+)?", n)]
    if bad:
        sys.exit(f"not a family or family/asset name: {', '.join(bad)}")
    everything = listed() | set(names)
    fams = {n for n in everything if "/" not in n}
    pictures = {n for n in everything - fams if n.split("/")[0] not in fams}
    write(LIST, json.dumps(sorted(fams | pictures), indent=1) + "\n")

    for fam in fams:
        for section in ("vanilla", "tno", "tfr"):
            shutil.rmtree(os.path.join(BIG, section, fam), ignore_errors=True)
        single = os.path.join(GALLERY, fam + ".webp")
        if os.path.exists(single):
            os.remove(single)
    for section in ("vanilla", "tno", "tfr"):
        for name in pictures:
            fam, asset = name.split("/")
            folder = os.path.join(BIG, section, fam)
            if not os.path.isdir(folder):
                continue
            own = re.compile(re.escape(asset) + r"(@\d+x)?\.webp")
            for f in os.listdir(folder):
                if own.fullmatch(f):
                    os.remove(os.path.join(folder, f))

    def keep(d):
        d["images"] = [e for e in d["images"] if e["family"] not in fams and f"{e['family']}/{e.get('asset')}" not in pictures]
        return d

    filter_json(os.path.join(GALLERY, "manifest.json"), keep, "\n")
    filter_json(os.path.join(BIG, "manifest.json"), keep)
    # a section's family with no generated picture left takes its reference pictures with it
    left = {(e["section"], e["family"]) for e in json.loads(read(os.path.join(BIG, "manifest.json")))["images"]}
    for section in ("vanilla", "tno", "tfr"):
        for fam in {n.split("/")[0] for n in pictures}:
            if (section, fam) not in left:
                shutil.rmtree(os.path.join(BIG, section, fam), ignore_errors=True)

    examples = json.loads(read(os.path.join(GALLERY, "examples.json")))
    stale = sorted(k for k, v in examples.items() if k not in fams and v and f"{k}/{v.get('asset')}" in pictures)
    filter_json(os.path.join(GALLERY, "examples.json"), lambda d: {k: v for k, v in d.items() if k not in fams})

    if fams:
        tag = re.compile(r'<img [^>]*src="(?:docs/)?gallery/(?:%s)\.webp"[^>]*>\n*' % "|".join(sorted(fams)))
        for path in (os.path.join(ROOT, "README.md"), os.path.join(ROOT, "docs", "families.md")):
            write(path, tag.sub("", read(path)))

    script = lambda name, *args: subprocess.run([sys.executable, os.path.join(ROOT, "scripts", name), ROOT, *args], check=True)
    script("update_examples.py", "--only", ",".join(stale) or "none")  # new examples where one went, and the contact sheet
    script("build_gallery_site.py", "--pages-only")


if __name__ == "__main__":
    main(sys.argv[1:])
