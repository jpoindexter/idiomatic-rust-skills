---
name: idr-separate-domain-values
description: "Use when two arguments have identical primitive representations but different meanings."
---

# Distinguish incompatible values with newtypes

Use when two arguments have identical primitive representations but different meanings.

## Procedure

1. Identify values callers can accidentally swap and define a tuple struct for each meaning.
2. Keep the inner value private if construction or conversion must enforce rules.
3. Update public signatures to accept the distinct types and expose only useful operations.

## Check

Compile a seat assignment with a RowId and a SeatId and confirm swapping them produces a type error.

## Watch for

Type aliases for the same primitive still allow accidental interchange.

## Deliver

Domain-specific signatures and a compile-fail misuse case.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 5.7
