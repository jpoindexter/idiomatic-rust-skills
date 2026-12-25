---
name: idr-retain-rpds-results
description: "Use when a Rust operation on an rpds vector appears to leave the collection unchanged."
---

# Retain each new rpds collection returned by an update

Use when a Rust operation on an rpds vector appears to leave the collection unchanged.

## Procedure

1. Identify which calls return new collections and which explicitly mutate the receiver.
2. Bind the result of each persistent update and keep the original binding when another branch needs it.
3. Use mutable variants only for private changes that require no intermediate snapshot.

## Check

Branch a one-step route into routes ending at junctions 6 and 9 and verify both have length two while the initial route still has length one.

## Watch for

Discarding the return value of a persistent update drops the new version.

## Deliver

An rpds branch test with explicit version bindings.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 9.8 9.8.2
