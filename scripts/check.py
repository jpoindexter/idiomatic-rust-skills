#!/usr/bin/env python3
"""Check routing, navigation, installation and opt-in Rust/PDF behavior."""
import argparse
from pathlib import Path
import subprocess
import sys
import tempfile

from catalog import ROOT, indexes
from run import LABS, catalog, validate, search


def call(*args, expected="", fail=False):
    result = subprocess.run([sys.executable, "-B", *args], text=True,
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=150)
    if (result.returncode != 0) != fail or expected not in result.stdout:
        raise SystemExit(f"Unexpected result from {args[0]}\n{result.stdout}")
    return result.stdout


def check_install(count):
    with tempfile.TemporaryDirectory(prefix="rust skills ") as tmp:
        root = Path(tmp)
        install = (ROOT / "scripts/install.py", "--root", root)
        runner = root / "idiomatic-rust/scripts/run.py"
        collision = root / "idr-borrow-window"
        collision.write_text("existing")
        call(*install, fail=True, expected="Occupied name")
        if list(root.iterdir()) != [collision]:
            raise SystemExit("Partial installation on conflict")
        call(*install, "--router-only", expected="Found 1 linked")
        call(runner, "show", "idr-borrow-window", expected="## Check")
        call(*install, "--remove", expected="Removed 1 matching")
        if collision.read_text() != "existing":
            raise SystemExit("Changed unrelated destination")
        collision.unlink()
        call(*install)
        call(*install, "--check", expected=f"Found {count} linked")
        call(runner, "flow", "deck", expected="idr-reject-stale-commands")
        call(*install, "--remove", expected=f"Removed {count} matching")
        if list(root.iterdir()):
            raise SystemExit("Unexpected files left behind")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--rust", action="store_true")
    parser.add_argument("--pdf", type=Path)
    args = parser.parse_args()
    rows = catalog()
    print(validate(rows))
    for file, text in indexes().items():
        if file.read_text(encoding="utf-8") != text:
            raise SystemExit(f"Regenerate {file.name} with scripts/catalog.py")
    cases = {
        "the playlist clone is shorter but still equal": "check-zip-tails",
        "flat_map Result": "trace-flattened-errors",
        "?Sized": "relax-sized-bound",
        "Option::and_then": "chain-dependent-lookups",
        "why does a cache hit rebuild the waveform?": "defer-fallback-work",
        "newtype": "separate-domain-values", "E0502": "borrow-window",
        "Cow::to_mut": "defer-cow-write", "command pattern": "queue-deferred-commands",
        "queued Play after replacement": "reject-stale-commands",
        "a closure that consumes its captured value": "audit-move-capture",
        "avoid copying unedited playlist names": "choose-cow-granularity",
        "remove playlist entry in order": "vec-removal",
        "Rc::try_unwrap": "handle-shared-extraction", "FnOnce": "choose-callable-bound",
        "const generics": "encode-array-width", "orphan rule": "wrap-foreign-trait",
    }
    for query, slug in cases.items():
        if search(rows, query)[:1] != [slug]:
            raise SystemExit(f"Unexpected first result for {query}")
    run = ROOT / "run.py"
    call(run, "section", "9.7", expected="idr-choose-cow-granularity")
    call(run, "page", "219", expected="printed page 198")
    call(run, "page", "83", expected="nonblank", fail=True)
    call(run, "show", "../run.py", expected="Unknown procedure", fail=True)
    call(run, "lab", "missing", expected="invalid choice", fail=True)
    call(run, "find", "newtype", expected="idr-separate-domain-values")
    check_install(len(rows) + 1)
    print("Catalog, routes, CLI, installation and removal checked.")
    if args.rust:
        print(call(run, "lab", "all", expected=f"{len(LABS)} passed").strip().splitlines()[-1])
    if args.pdf:
        for term, span in [("Cow", "198–201 → 219–222"), ("newtype pattern", "124–127 → 145–148")]:
            call(run, "index", args.pdf, term, expected=span+" · start link confirmed")
        print("Two local index ranges and start links checked.")


if __name__ == "__main__":
    main()
