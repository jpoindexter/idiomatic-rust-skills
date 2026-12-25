---
name: idr-guard-match-cases
description: "Use when a match branch must compare a bound value with a runtime limit or flag."
---

# Use a guard for conditions that depend on matched data

Use when a match branch must compare a bound value with a runtime limit or flag.

## Procedure

1. Match the structural case and bind the data needed for the comparison.
2. Put the extra predicate in a guard and keep side effects in the selected arm.
3. Provide an unguarded outcome for the same shape when the condition fails.

## Check

With a retry limit of 3, verify a retryable failure at attempt 2 retries, the same failure at 3 stops and a permanent failure at 2 also stops.

## Watch for

Exhaustiveness checking cannot assume a pair of complementary guards covers all inputs.

## Deliver

A guarded decision with fallback tests for both the threshold and the flag.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 3.1.1
