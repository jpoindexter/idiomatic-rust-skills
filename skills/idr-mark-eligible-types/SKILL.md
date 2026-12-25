---
name: idr-mark-eligible-types
description: "Use when an operation is valid for selected Rust types even though they have no common methods."
---

# Restrict a generic operation with a marker trait

Use when an operation is valid for selected Rust types even though they have no common methods.

## Procedure

1. Define the semantic condition for eligibility and decide who may grant it.
2. Declare a method-free trait and use a private supertrait to seal membership if the set must stay closed.
3. Implement the marker for approved types and require it on the relevant operation.

## Check

Accept a Raster layer in a pixel filter and confirm that a downstream crate cannot mark its own VectorPath as eligible under a sealed policy.

## Watch for

An open marker lets downstream crates claim eligibility for their own types.

## Deliver

A marker contract and downstream eligibility tests.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 7.5
