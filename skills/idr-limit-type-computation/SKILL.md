---
name: idr-limit-type-computation
description: "Use when a design proposes recursive trait bounds or type-level arithmetic."
---

# Decide which invariant belongs in the type system

Use when a design proposes recursive trait bounds or type-level arithmetic.

## Procedure

1. Separate facts known during compilation from values supplied by users or files.
2. Express the smallest static invariant with ordinary types or a shared parameter and validate dynamic facts at the boundary.
3. Compare diagnostics for an invalid call with the simpler runtime check before adding further type machinery.

## Check

For a choice between two values of the same type, require a pair of Strings to compile and a String paired with u32 to fail, then reject an input index of 2 at runtime.

## Watch for

Deep trait recursion can exhaust compiler limits without improving the caller's error message.

## Deliver

A static invariant, a runtime validation path and a rejected example for each.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 2.1.1
