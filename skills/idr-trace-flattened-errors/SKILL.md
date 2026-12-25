---
name: idr-trace-flattened-errors
description: "Use when a Rust import built with flat_map or flatten quietly drops invalid rows."
---

# Find errors lost while flattening results

Use when a Rust import built with flat_map or flatten quietly drops invalid rows.

## Procedure

1. Count the inputs before the adapter. Record the row identity before any filtering or regrouping.
2. Inspect the inner type. An Err contributes no item when a Result is treated as an iterator. Locate the first point where the error payload becomes unreachable.
3. For full diagnostics, retain a Result for each row and split successes from failures after parsing. For intentional skipping, count the discarded rows and expose the reason to the caller.

## Check

Feed three rows with one invalid middle row and repeat with every row invalid. Reconcile accepted and rejected counts with the input and retain each rejected position.

## Watch for

An empty output alone cannot distinguish an empty file from a file in which every parse failed.

## Deliver

A loss point, an explicit import policy and an input-to-output accounting check.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 3.2.5
