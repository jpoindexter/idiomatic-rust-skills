---
name: idr-mirror-standard-conventions
description: "Use when a custom collection exposes an operation similar to a standard type."
---

# Match familiar standard library semantics

Use when a custom collection exposes an operation similar to a standard type.

## Procedure

1. Locate the closest standard operation and compare receiver, return type and failure behavior.
2. Adopt its naming only when the ownership and edge-case behavior also agree.
3. Document genuine differences and choose distinct names for operations that would surprise callers.

## Check

Compare a custom queue's pop_front with VecDeque on two insertions and three removals and require matching order and a final None.

## Watch for

Reusing a familiar name for a panicking alternative to a fallible method misleads consumers.

## Deliver

A convention comparison and a behavior parity test.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 6.6
