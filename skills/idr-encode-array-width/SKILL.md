---
name: idr-encode-array-width
description: "Use when an array dimension must agree across several Rust types or function arguments."
---

# Encode a fixed dimension with const generics

Use when an array dimension must agree across several Rust types or function arguments.

## Procedure

1. Identify the dimension known at compilation and the operations that require matching sizes.
2. Thread a single const generic parameter of type usize through the array field and each argument that must agree.
3. Keep runtime widths in slices and convert at the boundary where a fixed width becomes necessary.

## Check

Compile a dot product with two five-element rows, then verify the compiler rejects a five-element row paired with a six-element row.

## Watch for

Independent const parameters allow mismatched widths unless the signature relates them.

## Deliver

A dimension-checked signature with one accepted caller and one rejected caller.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 7.1
