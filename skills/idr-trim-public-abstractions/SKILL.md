---
name: idr-trim-public-abstractions
description: "Use when a caller must implement an adapter or trait for a single straightforward operation."
---

# Remove unneeded layers from a proposed API

Use when a caller must implement an adapter or trait for a single straightforward operation.

## Procedure

1. Trace the shortest useful call from import to result.
2. Mark each public abstraction with the invariant or independently required variation it supports.
3. Keep implementation details private and simplify unsupported extension points before stabilizing the interface.

## Check

Compile a duration formatter example using only a Duration and the formatter function, without implementing a provider trait.

## Watch for

Removing an already published trait can break downstream implementations.

## Deliver

A simplified proposed signature and a minimal consumer fixture.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 6.3
