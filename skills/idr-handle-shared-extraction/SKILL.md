---
name: idr-handle-shared-extraction
description: "Use when a consuming iterator needs owned values from reference-counted storage."
---

# Keep shared ownership failures distinct from iterator exhaustion

Use when a consuming iterator needs owned values from reference-counted storage.

## Procedure

1. Determine whether any other strong owner can survive when the iterator reaches an item.
2. Move the current handle out of the cursor before attempting Rc::try_unwrap and consume the cell only after successful extraction.
3. If sharing is possible, yield a recoverable error or a shared handle and reserve None for the end of traversal.

## Check

Retain a second strong owner for the middle of three items and require the fallible traversal to yield success, a sharing error and the final success in order.

## Watch for

Converting a failed extraction to None can silently truncate the rest of a batch.

## Deliver

An explicit extraction policy and a regression test for a shared middle item.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 3.2.4
