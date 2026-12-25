---
name: idr-own-borrowed-output
description: "Use when a Rust result must outlive a borrowed string, slice or other borrowed input."
---

# Materialize a borrowed value only when storage requires ownership

Use when a Rust result must outlive a borrowed string, slice or other borrowed input.

## Procedure

1. Keep intermediate operations on shared views and identify the exact point the result must outlive its source.
2. Use ToOwned at that boundary and choose the associated owned representation for generic output.
3. Check whether cloning elements preserves shared mutable state before promising independent contents.

## Check

Save bytes 1 and 2 from a temporary slice containing 1, 2 and 3, then drop the source and verify the saved vector still equals the first two bytes.

## Watch for

Cloning a reference can duplicate the borrow while leaving the referent tied to its original lifetime.

## Deliver

An owned result type and a test that drops the source before reading the result.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 9.6
