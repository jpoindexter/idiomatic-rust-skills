---
name: idr-wrap-foreign-trait
description: "Use when a Rust trait implementation for an external type fails the orphan rules."
---

# Adapt a foreign type to a foreign trait

Use when a Rust trait implementation for an external type fails the orphan rules.

## Procedure

1. Identify which crate owns the trait and each type involved in the rejected implementation.
2. For a foreign trait on a foreign type with no local type involved, introduce a local tuple struct with a private field.
3. Implement the desired behavior on the wrapper and expose a deliberate conversion into it.

## Check

Format a wrapper around a 1500 millisecond Duration as 1.500 s and verify that formatting a bare Duration with Display still fails to compile.

## Watch for

A type alias does not introduce a new local type for trait coherence.

## Deliver

A local adapter with a consumer-facing formatting test.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 7.2 7.2.1
