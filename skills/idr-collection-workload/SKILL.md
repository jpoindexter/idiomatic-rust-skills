---
name: idr-collection-workload
description: "Use when a more elaborate collection is proposed for a growing Rust sequence."
---

# Choose a collection from an operation trace

Use when a more elaborate collection is proposed for a growing Rust sequence.

## Procedure

1. Record typical size, append rate, lookup pattern, duplicate rules and ordering obligations.
2. Compare a contiguous sequence with the candidate using the same operations and realistic key types.
3. Separate setup, traversal and updates. Inspect peak retained storage as well as elapsed time.

## Check

A crate containing A, B, A must still preserve duplicate A entries and insertion order when those properties are required.

## Watch for

A fast membership test alone cannot establish suitability for ordered playback.

## Deliver

A workload-specific choice with timing and semantics.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 10.4
