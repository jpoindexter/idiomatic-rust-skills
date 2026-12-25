---
name: idr-test-public-reachability
description: "Use when a prototype relies on private constructors, fields or helper types."
---

# Exercise the library from an external test

Use when a prototype relies on private constructors, fields or helper types.

## Procedure

1. Move a representative usage sequence into an integration test under tests using only the crate's public path.
2. Resolve visibility errors by exposing the smallest useful operations and naming any public result types callers must use.
3. Keep internal representation private and repeat the external test without privileged module imports.

## Check

Create a playlist, insert a track and read its title from the integration test, then confirm a separate compile-fail example cannot access the private storage field.

## Watch for

A unit test in a child module can reach private details unavailable to consumers.

## Deliver

An external usage test and a documented visibility boundary.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 6.11 6.11.1
