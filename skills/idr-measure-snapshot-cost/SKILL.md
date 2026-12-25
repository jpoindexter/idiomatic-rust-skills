---
name: idr-measure-snapshot-cost
description: "Use when an immutable Rust design may duplicate large collections during frequent updates."
---

# Measure the cost of retaining snapshots

Use when an immutable Rust design may duplicate large collections during frequent updates.

## Procedure

1. Record collection size, update frequency, edit locality and the number of historical versions actually retained.
2. Compare implementations with equivalent retention behavior under the same optimized build and input trace.
3. Measure update latency and peak memory while keeping all required versions reachable and verify their contents.

## Check

Replay 200 single-cell edits over 10000 cells while retaining 20 versions and require every retained version to match a simple full-copy reference.

## Watch for

Discarding the old version in one benchmark can remove the copying cost the real workload must pay.

## Deliver

A reproducible trace and a cost comparison for equal retention policies.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 9.2 9.3
