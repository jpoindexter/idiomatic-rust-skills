---
name: idr-check-downstream-compatibility
description: "Use when a published crate is changing a signature, trait, feature or behavior."
---

# Test compatibility against an existing consumer

Use when a published crate is changing a signature, trait, feature or behavior.

## Procedure

1. Identify the last supported release and representative downstream code that uses the affected surface.
2. Compile and run the same fixture against the released and proposed versions under the same feature settings.
3. Preserve a compatibility path where feasible or pair a deliberate breaking release with a tested migration example.

## Check

Add a candidate enum variant and check whether an existing exhaustive match on the previously exhaustive public enum still compiles.

## Watch for

A passing internal test suite can miss breakage in a downstream match or trait implementation.

## Deliver

A before-and-after consumer comparison and versioning recommendation.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 6.8
