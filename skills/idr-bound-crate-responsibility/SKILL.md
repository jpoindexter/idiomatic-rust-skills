---
name: idr-bound-crate-responsibility
description: "Use when a proposed feature adds dependencies or behavior outside a crate's central operation."
---

# Limit a crate to a testable responsibility

Use when a proposed feature adds dependencies or behavior outside a crate's central operation.

## Procedure

1. State the observable contract of the core operation and one property that must always hold.
2. Separate optional integration logic from the core and check what dependencies a default consumer receives.
3. Run core tests independently and again with the integration enabled to catch changes in behavior.

## Check

For a range-merging crate, compare covered integers before and after merging overlapping ranges with and without the export feature.

## Watch for

A growing feature matrix can conceal combinations that alter core results.

## Deliver

A scoped feature decision and an invariant test across configurations.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 6.2
