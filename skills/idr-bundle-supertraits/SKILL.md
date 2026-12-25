---
name: idr-bundle-supertraits
description: "Use when generic Rust callers repeat the same bounds and need to invoke the required methods."
---

# Name a recurring set of trait requirements

Use when generic Rust callers repeat the same bounds and need to invoke the required methods.

## Procedure

1. Find the capabilities actually used together by the generic bodies.
2. Declare those capabilities as supertraits of a local trait so they follow from its bound.
3. Add a blanket implementation for all qualifying types when membership should be automatic.

## Check

With only an OrderedLabel bound, compile a helper that compares and formats two strings and verify that f32 fails its Ord requirement.

## Watch for

Bounds placed only on the blanket implementation do not give generic callers the corresponding supertrait guarantees.

## Deliver

A named capability bound and a generic consumer test.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 7.4 7.5
