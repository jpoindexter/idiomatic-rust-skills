"""Look up terms in the supplied edition without saving an index or following URLs."""
from pathlib import Path
import re

PAGES = range(250, 256)
OFFSET = 21
NUMBERS = re.compile(r"(?:^|\s)(\d{1,3}(?:\s*[-–,]\s*\d{1,3})*)\s*$")


def terms(text):
    return re.findall(r"[a-z0-9_]+|[?*]", text.casefold())


def lines(document, module):
    for number in PAGES:
        page = document[number-1]
        links = [(link["from"], link["page"] + 1) for link in page.get_links()
                 if 0 <= link.get("page", -1) < 248]
        columns = [[], [], []]
        margin = 66 if number % 2 == 0 else 57
        for block in page.get_text("dict", flags=0)["blocks"]:
            for line in block.get("lines", []):
                box = module.Rect(line["bbox"])
                if box.y0 < (210 if number == 250 else 45) or box.y0 >= 590:
                    continue
                column = min(2, max(0, int((box.x0-margin+1) // 140)))
                indent = round((box.x0 - margin - 140 * column) / 9)
                targets = {dest for rect, dest in links
                           if abs((box.y0 + box.y1 - rect.y0 - rect.y1) / 2) < 5
                           and box.x0-2 <= (rect.x0+rect.x1)/2 <= box.x1+3}
                text = "".join(s["text"] for s in line["spans"]).strip()
                columns[column].append((box.y0, indent, text, targets))
        for column in columns:
            for _, indent, text, targets in sorted(column, key=lambda row: row[0]):
                yield number, indent, text, targets


def records(stream):
    pending = ""
    for number, indent, text, links in stream:
        if not text or len(text) == 1 or text == "Symbols":
            pending = ""
            continue
        if pending and (indent >= depth + 2 or text[0].isdigit()):
            text = pending + " " + text
            links = previous | links
            number = start
        pending = ""
        match = NUMBERS.search(text)
        if not match:
            pending, previous, depth, start = text, links, indent, number
            continue
        label = text[:match.start()].strip()
        for span in match[1].split(","):
            pair = [int(x) for x in re.split("[-–]", span)]
            if label and 1 <= pair[0] <= pair[-1] <= 227:
                yield number, label, pair[0], pair[-1], pair[0]+OFFSET in links


def find_records(stream, term):
    wanted = terms(term)
    if not wanted or all(w.isdecimal() for w in wanted):
        raise ValueError("Supply an index term")
    hits = []
    for row in records(stream):
        name = terms(row[1])
        for pos in range(len(name) - len(wanted) + 1):
            if name[pos:pos+len(wanted)] == wanted:
                hits.append(((name != wanted, pos, len(name)), row))
                break
    return [row for _, row in sorted(hits, key=lambda result: result[0])]


def lookup_term(file, term, sections, rows, ranked):
    try:
        import pymupdf
    except ImportError as exc:
        raise ValueError("Use a Python environment with PyMuPDF for local index lookup.") from exc
    path = Path(file).expanduser()
    if not path.is_file():
        raise ValueError("Supply a local PDF file.")
    try:
        with pymupdf.open(path) as doc:
            if not doc.is_pdf or doc.needs_pass or len(doc) != 256:
                raise ValueError("Expected the readable 256-page Matthews PDF.")
            starts = {t.split()[0]: p for _, t, p in doc.get_toc() if t.split()}
            if any(starts.get(k) != p for k, p in sections.items()):
                raise ValueError("Section layout differs from the supported edition.")
            hits = find_records(lines(doc, pymupdf), term)
    except (RuntimeError, pymupdf.FileDataError) as exc:
        raise ValueError("Could not read the PDF") from exc
    if not hits:
        raise ValueError("No index match. Try find or a shorter term.")
    print("Printed → PDF pages. Nearby procedures are suggestions.")
    for page, title, first, last, linked in hits[:6]:
        title = "".join(c for c in title if c.isprintable())[:80]
        lo, hi = first+OFFSET, last+OFFSET
        span = f"{first}–{last} → {lo}–{hi}" if first != last else f"{first} → {lo}"
        print(f"{title} · index p. {page} · {span} · " +
              ("start link confirmed" if linked else "offset only"))
        prior = next((k for k in reversed(sections) if sections[k] < lo), None)
        keys = {k for k, start in sections.items() if lo <= start <= hi}
        candidates = [s for s, row in rows.items() if keys.intersection(row["refs"])]
        candidates.extend(s for s, row in rows.items() if prior in row["refs"])
        order = dict.fromkeys([s for s in ranked if s in candidates] + candidates)
        for key in list(order)[:3]:
            print(f"  idr-{key} — {rows[key]['title']}")
    if len(hits) > 6:
        print(f"Showing 6 of {len(hits)} references.")
