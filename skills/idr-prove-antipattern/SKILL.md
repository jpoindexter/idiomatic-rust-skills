---
name: idr-prove-antipattern
description: "Use when a Rust review labels code unidiomatic without stating a failure."
---

# Test an alleged antipattern against its actual cost

Use when a Rust review labels code unidiomatic without stating a failure.

## Procedure

1. Describe the caller, normal input and constraint violated by the current design.
2. Construct a small case that exposes the cost or a contract the current code breaks.
3. Compare one alternative on the same case and check an existing caller before recommending the change.

## Check

If a clone is accused of copying audio samples, inspect the concrete type and check whether the two handles address the same allocation.

## Watch for

A stylistic preference can obscure a deliberate ownership boundary.

## Deliver

An observed cost, a counterexample and a keep-or-change decision.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 10.1 10.9
