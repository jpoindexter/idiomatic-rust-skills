#!/usr/bin/env python3
"""Regenerate the two public indexes from the installed procedures."""
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from run import CHAPTERS, FLOWS, LABS, SECTIONS, catalog, validate


def link(key, label=None):
    return f"[{label or key}](skills/idr-{key}/SKILL.md)"


def indexes():
    rows = catalog()
    skills = ["# Procedure catalog", "", validate(rows), "",
              "Each guide appears under its first reference. See the [section map](SECTIONS.md) for cross-references.",
              "", "## Workflows", "", "Use `python3 run.py flow NAME` for the expected output of each step.", ""]
    for name, steps in FLOWS.items():
        skills.append(f"- **{name}** " + " → ".join(map(link, steps.split())))
    skills.extend(["", "## Compiled examples", "", "Use `python3 run.py lab NAME`.", ""])
    for name, slug in LABS.items():
        skills.append(f"- `{name}` — " + link(slug, rows[slug]['title']))
    sections = ["# Reading map", "", "Numbers refer to the 256-page edition. Each row gives the start page and related original guides.",
                "A reference indicates a related concept. Some exercises extend it to new situations.", ""]
    for chapter, title in CHAPTERS.items():
        heading = f"## {chapter} · {title}"
        skills.extend(["", heading, ""])
        for slug, row in rows.items():
            if row["refs"][0].split(".")[0] == chapter:
                skills.append(f"- {link(slug, row['title'])} · `idr-{slug}`")
        sections.extend([heading, "", "| Section | Printed | PDF | Guides |", "|---|---:|---:|---|"])
        for ref, page in SECTIONS.items():
            if ref.split(".")[0] == chapter:
                links = ", ".join(link(k) for k, row in rows.items() if ref in row["refs"])
                sections.append(f"| {ref} | {page-21} | {page} | {links} |")
        sections.append("")
    return {ROOT/name: "\n".join(lines).strip()+"\n" for name, lines in
            [("CATALOG.md", skills), ("SECTIONS.md", sections)]}


if __name__ == "__main__":
    for path, content in indexes().items():
        path.write_text(content, encoding="utf-8")
