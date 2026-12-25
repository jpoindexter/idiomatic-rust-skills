---
name: idr-validate-before-arithmetic
description: "Use when an index, length or offset can overflow before an error is returned."
---

# Reject invalid input before arithmetic

Use when an index, length or offset can overflow before an error is returned.

## Procedure

1. Specify valid endpoints and distinguish invalid requests from absent data.
2. Check bounds before arithmetic and use checked operations for products and offsets that may exceed the target type.
3. Map invalid values into explicit errors before accessing the backing store.

## Check

Run debug and release tests for a tile offset with stride 4 and verify index 0 gives 0 while usize::MAX returns an overflow error.

## Watch for

Arithmetic overflow behavior can vary with the active build profile.

## Deliver

Checked offset logic with tests in both profiles.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 4.5
