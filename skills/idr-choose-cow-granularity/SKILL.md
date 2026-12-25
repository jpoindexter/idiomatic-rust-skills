---
name: idr-choose-cow-granularity
description: "Use when a Rust collection may change a few large elements or replace its entire contents."
---

# Choose the unit of clone-on-write storage

Use when a Rust collection may change a few large elements or replace its entire contents.

## Procedure

1. Measure how often edits touch the collection structure versus individual payloads.
2. Compare a Cow over a whole slice with a vector of individually borrowed or owned items using the same edit trace.
3. Hide the representation behind accessors and record which edits allocate the outer collection or individual payloads.

## Check

Start with 100 borrowed labels, edit only label 23 in the per-item design and verify exactly one item becomes owned while the source labels remain unchanged.

## Watch for

Cloning a vector of Cow values still copies the vector storage and can clone already owned payloads.

## Deliver

A representation decision and a sparse-edit ownership test.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 9.7
