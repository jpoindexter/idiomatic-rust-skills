---
name: idr-select-iterator-aggregate
description: "Use when an accumulator loop chooses a starting value that could distort the result."
---

# Define what an empty reduction means

Use when an accumulator loop chooses a starting value that could distort the result.

## Procedure

1. Specify the expected answer for an empty input before choosing the operation.
2. Use fold when a true initial value exists or reduce when the first item should seed an optional result.
3. Consume the iterator directly and check singleton and all-negative inputs alongside the empty case.

## Check

Reduce minus 9 and minus 3 to their maximum and require Some(-3), then verify an empty sequence returns None.

## Watch for

Seeding a maximum with zero invents a value that wins against every negative input.

## Deliver

An aggregation expression and explicit empty, singleton and negative-input expectations.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 3.2.3 3.2.5
