---
name: idr-borrow-pattern-fields
description: "Use when reading a nested struct, enum or tuple partially moves a value the caller still needs."
---

# Destructure only the fields a branch needs

Use when reading a nested struct, enum or tuple partially moves a value the caller still needs.

## Procedure

1. Match a reference to the enclosing value when the branch only inspects data.
2. Bind the relevant nested fields and ignore unrelated positions with a wildcard or rest pattern.
3. Use a plain let binding for an irrefutable shape and reserve match for genuine alternatives.

## Check

Read a borrowed shipment's optional tracking String, then pass the entire shipment by value to an archive function and verify the stored code is unchanged.

## Watch for

A named binding beginning with an underscore still binds a value and can move it.

## Deliver

A borrowing pattern and a test that reuses the enclosing value.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 3.1.1
