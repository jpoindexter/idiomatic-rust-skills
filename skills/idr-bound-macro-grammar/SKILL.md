---
name: idr-bound-macro-grammar
description: "Use when repetitive declarations share a grammar that ordinary function arguments obscure."
---

# Define a small macro language

Use when repetitive declarations share a grammar that ordinary function arguments obscure.

## Procedure

1. Write two representative declarations and one malformed declaration before designing the rules.
2. Use repetition for uniform entries and recursive rules only when an entry changes how the tail parses.
3. Require every recursive step to consume tokens and provide a terminating rule for the empty tail.

## Check

Compile a two-entry keyboard binding table, assert both shortcuts resolve, and verify a missing action is rejected at compile time.

## Watch for

A recursive rule that accepts its input unchanged can exhaust the expansion limit.

## Deliver

A bounded grammar and a malformed-input fixture.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 5.1.3
