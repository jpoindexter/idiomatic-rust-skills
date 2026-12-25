---
name: idr-inspect-erased-payload
description: "Use when a diagnostic or integration needs optional access to a concrete value behind a trait object."
---

# Downcast an erased payload without consuming it

Use when a diagnostic or integration needs optional access to a concrete value behind a trait object.

## Procedure

1. Check whether the operation belongs on the trait before relying on type identity.
2. For eligible static types, expose a borrowed dyn Any view of the underlying value and use downcast_ref for inspection.
3. Handle a mismatched type as a normal outcome and retain the original object for further calls.

## Check

Inspect an erased u16 containing 41 as u16 and then u32, expecting Some(&41) followed by None, and confirm a second u16 lookup still succeeds.

## Watch for

Asking for the type of the enclosing box can inspect the wrapper instead of its payload.

## Deliver

A borrowed inspection helper and matching and mismatched type tests.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 2.2.6
