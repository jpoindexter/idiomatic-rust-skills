---
name: idr-audit-deref-surface
description: "Use when a smart pointer or domain wrapper needs ergonomic access to a Rust target."
---

# Choose which wrapper operations to expose

Use when a smart pointer or domain wrapper needs ergonomic access to a Rust target.

## Procedure

1. List shared, exclusive and consuming target operations that callers should have.
2. Use Deref only for cheap transparent reference access and prefer an explicit accessor when the wrapper restricts behavior.
3. Add DerefMut only if arbitrary mutation is valid and expose ownership transfer separately.

## Check

For a read-only text handle targeting str, compile a call to starts_with and verify that make_ascii_uppercase fails even on a mutable handle.

## Watch for

Deref exposes target methods through lookup and cannot move a non-Copy value out of a shared borrow.

## Deliver

A documented wrapper surface and a rejected mutation example.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 7.2.2
