---
name: idr-exercise-rustdoc-examples
description: "Use when users need a reliable first example or a documented failure case."
---

# Turn public documentation into executable examples

Use when users need a reliable first example or a documented failure case.

## Procedure

1. Write a crate-level example using the published import path and document relevant method preconditions.
2. Add observable assertions in runnable Rust blocks for both success and recoverable failure.
3. Run cargo test --doc and inspect cargo doc --no-deps output for missing links, imports and navigation.

## Check

Verify a parsing example accepts a two-column record and rejects a one-column record, then confirm the doctest runner actually executes it.

## Watch for

An ignored or compile-only example can hide an incorrect runtime result.

## Deliver

Rendered API documentation and executed doctest evidence.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 6.7 6.11.2
