---
name: idr-unwrap-policy
description: "Use when unwrap or expect can encounter missing data or recoverable failure."
---

# Replace a reachable panic with a domain outcome

Use when unwrap or expect can encounter missing data or recoverable failure.

## Procedure

1. Classify the value as optional, fallible or protected by a local invariant.
2. Propagate errors with context, preserve meaningful absence, or match the documented fallback.
3. Keep any invariant assertion next to its proof and show that external failures cannot reach it.

## Check

Ask for an unknown deck identifier and a known one. Only the first returns a missing-deck outcome and neither unwinds.

## Watch for

Returning a default can make a failed lookup look like a valid selection.

## Deliver

A caller-visible outcome and a boundary check.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 10.3 4.5
