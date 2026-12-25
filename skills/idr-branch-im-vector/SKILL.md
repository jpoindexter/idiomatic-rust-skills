---
name: idr-branch-im-vector
description: "Use when a Rust history uses im and needs a group of edits to become one new revision."
---

# Build independent revisions with an im vector

Use when a Rust history uses im and needs a group of edits to become one new revision.

## Procedure

1. Keep the published im vector accessible as the baseline and clone it once into a private working value.
2. Apply the batch through mutable vector operations on that working value.
3. Publish the new revision only after validation and retain the baseline for undo.

## Check

Start with a timeline of ticks 10 and 20, prepend 5 and append 30 in one batch and confirm undo restores exactly 10 and 20.

## Watch for

Cloning before every small edit can retain unnecessary intermediate versions and distort batch costs.

## Deliver

A batched im update with an undo test.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 9.8 9.8.1
