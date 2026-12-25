---
name: idr-borrow-window
description: "Use when a read blocks a later mutation of the same collection."
---

# Shorten a borrow instead of duplicating a collection

Use when a read blocks a later mutation of the same collection.

## Procedure

1. Find the smallest result needed after the read, such as a length, key or position.
2. Compute that result in a narrow scope and finish using borrowed views before writing.
3. Revalidate a saved position if any intervening operation can reorder the collection.

## Check

Locate one item, finish the scan and update exactly that entry. A failed lookup must leave order and length unchanged.

## Watch for

An index is a temporary position, not an identity across reorderings.

## Deliver

A scope change and a stale-position countercase.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 10.5 4.2.2
