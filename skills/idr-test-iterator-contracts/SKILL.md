---
name: idr-test-iterator-contracts
description: "Use when a collection exposes borrowed, mutable and consuming iteration."
---

# Test all supported iteration modes

Use when a collection exposes borrowed, mutable and consuming iteration.

## Procedure

1. Specify traversal order, item ownership and expected cardinality for each supported mode.
2. Use separate fixtures for shared inspection, exclusive edits and consuming traversal.
3. Compare full sequences including duplicate values and check the first end-of-sequence result.

## Check

Start with 2, 2 and 5, double through mutable iteration and assert consuming traversal yields exactly 4, 4 and 10.

## Watch for

Comparing zipped pairs alone can let an iterator that omits its final item pass.

## Deliver

A public iterator test suite with order and cardinality assertions.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 6.11.3
