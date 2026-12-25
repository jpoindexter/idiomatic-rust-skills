---
name: idr-select-static-storage
description: "Use when a shared lookup table requires runtime construction."
---

# Choose storage by scope and initialization time

Use when a shared lookup table requires runtime construction.

## Procedure

1. Separate fixed compile-time data from data derived at runtime.
2. Decide whether the table belongs to each owner, each thread or the whole process.
3. Use a const or immutable static for fixed data and a synchronized initializer for runtime data shared across threads.

## Check

Read a single process-wide catalog from two joined threads and assert that a test counter records one construction.

## Watch for

Thread-local storage creates separate instances even when each instance contains an Arc.

## Deliver

A storage decision with a cross-thread initialization check.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 4.6
