---
name: idr-defer-fallback-work
description: "Use when a Rust Option or Result fallback runs even on a cache hit or another successful lookup."
---

# Defer expensive fallback work until a value is missing

Use when a Rust Option or Result fallback runs even on a cache hit or another successful lookup.

## Procedure

1. Inspect default arguments for allocation, disk access, logging or state changes. Decide whether the default may safely be used for every failure.
2. Use unwrap_or for a cheap ready value. Pass a closure or function to unwrap_or_else for work that belongs only on the fallback path. Keep the work inside the closure.
3. On Result, inspect the error before choosing recovery. Propagate unexpected failures and avoid introducing blocking work in a timing-critical callback.

## Check

Count fallback calls across a present waveform summary and a missing summary. Expect zero for the hit and one for the miss, with both returned values checked.

## Watch for

A closure that captures a fallback computed beforehand still pays the cost on every call.

## Deliver

A hit and miss trace showing when the fallback runs and which failures remain visible.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 10.3 4.5
