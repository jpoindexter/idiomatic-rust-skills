---
name: idr-retain-batch-failures
description: "Use when a batch conversion loses failed rows or stops before all diagnostics are collected."
---

# Choose an error policy for an iterator of results

Use when a batch conversion loses failed rows or stops before all diagnostics are collected.

## Procedure

1. Decide whether to stop on the first error, report every error or explicitly skip invalid items.
2. Collect into a Result for early failure or attach positions and partition by success for a complete report.
3. Keep the source position with each failure and verify every attempted item is accounted for before returning.

## Check

Feed the rows 12, bad, 18 and empty text to a full-report parser and require successes 12 and 18 with errors on lines 2 and 4.

## Watch for

Flattening an iterator of Result values silently treats every error as zero output items.

## Deliver

A documented batch policy and a mixed-input accounting test.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 3.2.5
