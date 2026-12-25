#!/usr/bin/env python3
"""Find Rust decision guides and run bundled, isolated Rust examples."""
import argparse
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from routes import CHAPTERS, STARTS, FLOWS, LABS, HINTS

SECTIONS = json.loads((ROOT / "sections.json").read_text(encoding="utf-8"))


def catalog():
    rows = {}
    for path in sorted((ROOT / "skills").glob("idr-*/SKILL.md")):
        name = path.parent.name
        header, body = path.read_text(encoding="utf-8").split("\n---\n", 1)
        fields = dict(line.split(": ", 1) for line in header.splitlines()[1:])
        if fields["name"] != name or not body.strip().startswith("# "):
            raise ValueError(f"Bad skill header in {name}")
        refs = body.split("Sections — ")[1].strip().split()
        rows[name[4:]] = dict(title=body.strip().splitlines()[0][2:], body=body.strip(),
                              refs=refs, trigger=json.loads(fields["description"]))
    if not rows:
        raise ValueError("Keep the full checkout together.")
    return rows


def validate(rows):
    required = set(HINTS) | set(LABS.values())
    for name, flow in FLOWS.items():
        steps = flow.split()
        if not steps or len(set(steps)) != len(steps):
            raise ValueError(f"Invalid flow {name}")
        required.update(steps)
    if required - rows.keys():
        raise ValueError(f"Missing routes {required - rows.keys()}")
    refs = set()
    for slug, row in rows.items():
        if not row["refs"] or len(set(row["refs"])) != len(row["refs"]):
            raise ValueError(f"Invalid reading anchors in {slug}")
        refs.update(row["refs"])
        for h in ["Procedure", "Check", "Watch for", "Deliver"]:
            if not row["body"].partition("## " + h + "\n")[2].split("##")[0].strip():
                raise ValueError(f"Missing {h} in {slug}")
    if refs != SECTIONS.keys() or len(refs) != 126:
        raise ValueError(f"Section mismatch {refs ^ SECTIONS.keys()}")
    return f"{len(rows)} procedures · {len(refs)} sections · {len(FLOWS)} workflows · {len(LABS)} Rust examples"


def words(text):
    skip = set("a an and or the i why use when in it to my is for of with rust idiomatic can how do on as".split())
    items = set(re.findall(r"[a-z0-9_]+", text.casefold()))
    if "?" in text.split():
        items.update(["question", "mark"])
    return items - skip


def search(rows, query):
    exact = query.casefold().strip().removeprefix("idr-")
    if exact in rows:
        return [exact]
    terms = words(query)
    scores = []
    for key, row in rows.items():
        title = words(key + " " + row["title"])
        trigger = words(row["trigger"])
        body = words(row["body"].split("## Reading")[0])
        score = (9 * len(terms & words(HINTS.get(key, ""))) + 6 * len(terms & title)
                 + 3 * len(terms & trigger) + len(terms & body))
        if score:
            scores.append((-score, key))
    return [key for _, key in sorted(scores)[:6]]


def nearby(page):
    if not 22 <= page <= 248 or page in {23, 83, 85, 171, 207, 209}:
        raise ValueError("Use a nonblank PDF body page or appendix page between 22 and 248.")
    chapter = next((c for c in reversed(STARTS) if STARTS[c] <= page), None)
    if page in {22, 84, 170, 208}:
        print("Part divider. See the following chapter.")
        return
    print(f"PDF page {page}, printed page {page-21}. Chapter {chapter} · {CHAPTERS[chapter]}")
    before = None
    for ref, p in SECTIONS.items():
        if ref.split(".")[0] != chapter:
            continue
        if p < page:
            before = ref
        elif p == page:
            yield ref, "starts"
    if before:
        yield before, "possible continuation"


def print_section(rows, key, kind="starts"):
    if key not in SECTIONS:
        raise ValueError("Unknown section. Try 5.6.1 or A.2.")
    print(f"{key} ({kind}, start on PDF page {SECTIONS[key]})")
    for slug, row in rows.items():
        if key in row["refs"]:
            print(f"  idr-{slug} — {row['title']}")


def lab(name):
    with tempfile.TemporaryDirectory(prefix="idr-") as work:
        binary = Path(work) / "examples"
        subprocess.run(["rustc", "--edition=2021", "--test", "-D", "warnings",
                        ROOT / "labs/idioms.rs", "-o", binary], check=True, timeout=90)
        listing = subprocess.check_output([binary, "--list"], text=True, timeout=10)
        if set(re.findall(r"^([a-z_]+): test$", listing, re.M)) != LABS.keys():
            raise ValueError("The compiled test list does not match the advertised examples.")
        args = [] if name == "all" else ["--exact", name]
        subprocess.run([binary, *args], check=True, timeout=30)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_subparsers(dest="cmd", required=True)
    for name in ("flows", "labs", "check"):
        modes.add_parser(name)
    modes.add_parser("list").add_argument("--chapter", choices=CHAPTERS)
    modes.add_parser("find").add_argument("term", nargs="+")
    modes.add_parser("flow").add_argument("name", choices=sorted(FLOWS))
    modes.add_parser("lab").add_argument("name", choices=["all", *sorted(LABS)])
    modes.add_parser("show").add_argument("slug")
    modes.add_parser("section").add_argument("key")
    modes.add_parser("page").add_argument("number", type=int)
    lookup = modes.add_parser("index", help="read the supplied local PDF index with PyMuPDF")
    lookup.add_argument("file")
    lookup.add_argument("term", nargs="+")
    args = parser.parse_args()
    cmd = args.cmd
    try:
        if cmd == "lab":
            return lab(args.name)
        rows = catalog()
        if cmd == "check":
            return print(validate(rows))
        if cmd == "section":
            return print_section(rows, args.key.upper())
        if cmd == "page":
            for key, kind in nearby(args.number):
                print_section(rows, key, kind)
            return
        if cmd == "index":
            from study_index import lookup_term
            term = " ".join(args.term)
            return lookup_term(args.file, term, SECTIONS, rows, search(rows, term))
        if cmd == "flows":
            for name, steps in FLOWS.items():
                print(f"{name:<12} {steps}")
            return
        if cmd == "labs":
            for name, task in LABS.items():
                print(f"{name:<18} idr-{task} — {rows[task]['title']}")
            return
        if cmd == "show":
            slug = args.slug.removeprefix("idr-")
            if slug not in rows:
                parser.error("Unknown procedure. Try find.")
            print(rows[slug]["body"])
            for name, task in LABS.items():
                if slug == task:
                    print(f"\nOffline example: python3 run.py lab {name}")
            return
        if cmd == "flow":
            for i, key in enumerate(FLOWS[args.name].split(), 1):
                print(f"{i}. idr-{key} — {rows[key]['title']}")
                print("   " + rows[key]["body"].split("## Deliver")[1].split("##")[0].strip())
            return
        if cmd == "find":
            hits = search(rows, " ".join(args.term))
        else:
            hits = [k for k, r in rows.items() if not args.chapter or
                    any(x.startswith(args.chapter + ".") for x in r["refs"])]
        if not hits:
            parser.error("No matches. Try an API name or symptom.")
        for key in hits:
            print(f"idr-{key:<34} {rows[key]['title']}")
    except (OSError, ValueError, subprocess.SubprocessError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
