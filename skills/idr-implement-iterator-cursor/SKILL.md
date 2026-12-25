---
name: idr-implement-iterator-cursor
description: "Use when a reusable collection stores its own current position or restarts after exhaustion."
---

# Keep traversal state in a separate iterator

Use when a reusable collection stores its own current position or restarts after exhaustion.

## Procedure

1. Define the public Item type and put the next position in a fresh cursor for each traversal.
2. Implement next to yield one item and advance once, distinguishing the initial position from exhaustion.
3. Reuse standard adapters for searches and promise fused behavior only if later calls stay exhausted.

## Check

Start two cursors over red and blue, advance the first twice and confirm the second still yields red, then expect two consecutive None results from the first for a fused cursor.

## Watch for

A single shared position makes nested traversals interfere with one another.

## Deliver

An independent cursor implementation with interleaving and exhaustion tests.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 3.2.3 3.2.4
