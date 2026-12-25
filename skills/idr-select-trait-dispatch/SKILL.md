---
name: idr-select-trait-dispatch
description: "Use when callers need to combine different implementations or choose one at runtime."
---

# Choose static or dynamic dispatch for a collection

Use when callers need to combine different implementations or choose one at runtime.

## Procedure

1. Identify whether one concrete type suffices per call, the possible types form a closed set or new implementations must be accepted.
2. Use a generic bound for one type, an enum for a closed set or a dyn-compatible trait for open-ended runtime dispatch.
3. Choose borrowed trait objects for temporary access or owned pointers for retained values and expose only the required methods.

## Check

Put a whitespace trimmer and a lowercase converter in one ordered pipeline and verify that processing padded capital TEA yields tea with no padding.

## Watch for

A vector needs sized elements, and boxing every object adds ownership and allocation costs when a borrowed view could suffice.

## Deliver

A dispatch choice with its ownership requirements and a mixed implementation test.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 2.2.6
