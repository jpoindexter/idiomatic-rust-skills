---
name: idr-order-foreign-trait-parameters
description: "Use when an implementation involves a local argument but the compiler still reports uncovered type parameters."
---

# Check the order of types in a foreign trait implementation

Use when an implementation involves a local argument but the compiler still reports uncovered type parameters.

## Procedure

1. List the implementing type first and the foreign trait arguments afterward in declaration order.
2. Locate the first local type and check for any uncovered parameters before it, including a bare generic implementing type.
3. Move the conversion onto the local type or narrow the target to a concrete type, then recheck for conflicting implementations.

## Check

For a local Parcel<T>, verify that implementing From<Parcel<T>> for bare T fails the orphan check while converting Parcel<u16> into u16 via a concrete implementation compiles.

## Watch for

A local argument appearing late cannot cover a bare type parameter encountered earlier.

## Deliver

An ordered list of the participating types and a compiler-accepted conversion.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 2.2.6
