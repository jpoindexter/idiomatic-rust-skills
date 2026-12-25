---
name: idr-drive-lazy-adapters
description: "Use when a transformation appears to do nothing or eagerly builds an unnecessary collection."
---

# Choose the consumer of a lazy iterator

Use when a transformation appears to do nothing or eagerly builds an unnecessary collection.

## Procedure

1. Separate producers and adapters such as map and filter from the operation that requests results.
2. Use a short-circuiting search when only one result is needed or collect into a named target when all values must be retained.
3. Instrument the transformation in a test and count how many inputs the chosen consumer actually visits.

## Check

Map the values 3, 6 and 9 to doubles and verify zero calls before consumption, then find the first result over 10 and expect 12 after exactly two calls.

## Watch for

Discarding a lazy map can skip every operation in its closure.

## Deliver

A pipeline with a deliberate consumer and a work-count assertion.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 3.2.5
