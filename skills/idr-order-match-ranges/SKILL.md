---
name: idr-order-match-ranges
description: "Use when a numeric classifier has overlapping cases or suspicious endpoint behavior."
---

# Order literals, alternatives and ranges by priority

Use when a numeric classifier has overlapping cases or suspicious endpoint behavior.

## Procedure

1. Draw the intended intervals and list any exceptions separately.
2. Put exact exceptions before broad ranges and join equivalent alternatives with an or-pattern.
3. Check each shared endpoint and investigate unreachable-pattern warnings even if the code compiles.

## Check

For a capacity rule reserving 8 and 16 within 1 through 20, verify that 7 and 20 are ordinary, 8 and 16 are reserved, and 0 and 21 are outside.

## Watch for

The first matching arm wins even when a later arm expresses a more specific rule.

## Deliver

A priority-ordered match and tests immediately around its boundaries.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 3.1.1
