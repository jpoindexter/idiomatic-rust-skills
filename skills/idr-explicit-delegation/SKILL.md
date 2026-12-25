---
name: idr-explicit-delegation
description: "Use when a wrapper unexpectedly exposes methods through dereference coercion."
---

# Replace inheritance-like Deref with an explicit interface

Use when a wrapper unexpectedly exposes methods through dereference coercion.

## Procedure

1. Enumerate the intended operations and any inherited methods or implicit conversions callers currently use.
2. Expose a narrow trait, a named accessor or explicit forwarding. Preserve intentional transparent pointer behavior where callers rely on it.
3. Compile representative clients and review migration costs before removing an existing coercion.

## Check

A read-only queue view can report length but cannot clear the inner queue. Verify both outcomes with separate compile checks.

## Watch for

Removing an existing Deref implementation can break downstream callers even when no direct dereference appears.

## Deliver

An explicit public surface and migration examples.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 10.6 7.2.2
