---
name: idr-tag-domain-values
description: "Use when identical Rust representations carry meanings that must never be interchanged implicitly."
---

# Keep domain units distinct with type tags

Use when identical Rust representations carry meanings that must never be interchanged implicitly.

## Procedure

1. Define one unit struct per meaning and choose a descriptive type parameter for the shared representation.
2. Keep the representation private and use PhantomData when the tag has no stored value.
3. Expose constructors and explicit conversions that enforce the unit relationship.

## Check

Compile a duration function taking ticks and reject a value tagged as frames, then verify an explicit two-ticks-per-frame conversion maps seven frames to fourteen ticks.

## Watch for

A public unrestricted retagging constructor can defeat the distinction at every call site.

## Deliver

A tagged domain type and a cross-unit rejection test.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 7.6
