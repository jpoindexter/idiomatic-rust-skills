---
name: idr-safe-alternative
description: "Use when manual memory handling is proposed to make a hot path faster."
---

# Compare a proposed unsafe optimization with a safe baseline

Use when manual memory handling is proposed to make a hot path faster.

## Procedure

1. Write a checked reference path using slices, iterators or collection methods.
2. Measure both valid paths under the same build profile and realistic sizes, including setup only when the caller pays for it.
3. Retain the safe route unless the measured benefit justifies a documented invariant and maintenance plan.

## Check

Compare a window copy on empty, single-frame and full buffers where the range fits. Reject an out-of-range request on the checked boundary before any copy.

## Watch for

Different allocation strategies or build profiles make speed comparisons hard to interpret.

## Deliver

A correctness comparison, measured cost and decision.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 10.2.3 10.2.4
