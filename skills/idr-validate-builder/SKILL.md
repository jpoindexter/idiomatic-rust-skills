---
name: idr-validate-builder
description: "Use when a product has required fields and several independently optional settings."
---

# Validate a builder at the point of construction

Use when a product has required fields and several independently optional settings.

## Procedure

1. Separate required inputs, optional settings and rules spanning multiple fields.
2. Require mandatory values up front or represent missing values explicitly on the builder.
3. Consume the builder in build, validate the combined configuration and move fields into the finished value.

## Check

Build a report with page range 5 through 3 and expect an invalid-range error, then verify 3 through 5 succeeds.

## Watch for

Placeholder strings or numbers can turn a missing required field into a seemingly valid product.

## Deliver

A validated builder with success and failure cases.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 5.3 5.3.1
