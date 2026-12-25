---
name: idr-propagate-first-failure
description: "Use when several nested matches forward errors or absence without recovery."
---

# Flatten early returns with the question mark operator

Use when several nested matches forward errors or absence without recovery.

## Procedure

1. Identify the enclosing function or closure and the failure type it promises.
2. Replace only straight-through propagation branches with ? and keep explicit handling for retries or fallback behavior.
3. Return the final success value, using Ok(()) when the caller only needs confirmation.

## Check

Inject a decoding error before a publish step and assert the original error returns with zero publish calls, then assert one call on valid input.

## Watch for

A question mark inside a closure returns from that closure and may leave an outer loop running.

## Deliver

A linear success path and a test showing exactly where work stops.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 3.1.2
