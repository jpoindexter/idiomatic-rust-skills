---
name: idr-test-macro-diagnostics
description: "Use when a Rust procedural macro breaks under renamed imports or reports errors inside generated code."
---

# Test macro diagnostics in the caller's scope

Use when a Rust procedural macro breaks under renamed imports or reports errors inside generated code.

## Procedure

1. Identify every external name referenced by the expansion and document how the runtime crate path is resolved.
2. Qualify generated paths and keep helper names in the smallest practical scope.
3. Use span-aware errors for unsupported inputs and compile downstream fixtures with deliberate naming conflicts.

## Check

Shadow Option in the consumer and verify an optional-field expansion still compiles, then confirm a duplicate field annotation points to its second occurrence.

## Watch for

Testing a token string alone misses name resolution and the source location of errors.

## Deliver

A consumer compilation test and an invalid-input diagnostic fixture.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 8.3
