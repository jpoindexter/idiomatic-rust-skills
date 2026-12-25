---
name: idr-scope-trait-bounds
description: "Use when a generic method is unavailable or an unrelated caller must implement extra traits."
---

# Place trait bounds on the operation that needs them

Use when a generic method is unavailable or an unrelated caller must implement extra traits.

## Procedure

1. List the operations invoked on each parameter and identify their defining traits.
2. Put each bound on the narrowest function or implementation that requires it, grouping complex constraints in a where clause.
3. Check a caller with only the required capabilities and distinguish a missing bound in the body from a missing implementation at the call.

## Check

Store a non-Display token and take it back out, then verify that only its call to a display-based report fails to compile.

## Watch for

Constraining the whole struct can exclude values from methods that never use the capability.

## Deliver

A minimal set of bounds and a caller demonstrating where each applies.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 2.1.6 2.2.4
