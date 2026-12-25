---
name: idr-generate-builder-setters
description: "Use when handwritten setters repeatedly differ only by field, value type or ownership policy."
---

# Generate consistent builder setters

Use when handwritten setters repeatedly differ only by field, value type or ownership policy.

## Procedure

1. Group setters by how they store values and keep custom validation outside the repetitive group.
2. Choose an existing project derive or a small local macro that takes explicit field and method names.
3. Inspect generated visibility, accepted input types and the builder's return type from an external caller.

## Check

Set an owned label and a numeric limit in one test and assert both land in the correct product fields.

## Watch for

A blanket conversion rule can add an unnecessary clone or accept an unintended input type.

## Deliver

A reduced setter implementation and public usage test.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 5.3.3
