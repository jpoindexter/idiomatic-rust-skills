---
name: idr-preserve-derive-generics
description: "Use when a generated Rust implementation loses lifetimes, const parameters or existing constraints."
---

# Carry generic parameters through a derive macro

Use when a generated Rust implementation loses lifetimes, const parameters or existing constraints.

## Procedure

1. Parse the declaration into a syn DeriveInput and identify the fields the generated operations actually use.
2. Extend the existing where clause only with predicates required by those operations.
3. Use split_for_impl and quote to emit distinct implementation parameters, type arguments and the retained where clause.

## Check

Derive a field count for a borrowed struct with a const array length and a generic payload lacking Debug, then verify the count is two without adding Debug.

## Watch for

Unconditionally adding a trait bound to every type parameter excludes valid inputs with unused or opaque fields.

## Deliver

A derive expansion and a mixed-generics compilation fixture.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 8.3
