---
name: idr-vec-removal
description: "Use when deleting a vector element is a frequent operation."
---

# Choose order-preserving or unordered removal

Use when deleting a vector element is a frequent operation.

## Procedure

1. Determine whether surviving indices or relative positions are observable.
2. Use stable removal or retention for ordered data. Consider swap removal only when the moved element's location can change.
3. Update any reverse index and test first, middle and last removals independently.

## Check

Deleting B from A, B, C, D yields A, C, D for stable order. A swap-based path must record that D is now at index one.

## Watch for

Correct membership can conceal corrupted playlist order.

## Deliver

Removal policy and surviving item-to-index map.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 10.4
