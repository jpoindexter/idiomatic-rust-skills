---
name: idr-scope-lock-guards
description: "Use when a callback or slow operation runs while a mutex is locked."
---

# Release a lock before calling external code

Use when a callback or slow operation runs while a mutex is locked.

## Procedure

1. Identify the smallest state change that must be atomic.
2. Use an inner block to take a snapshot or move out pending work under the guard.
3. Invoke external code after the guard leaves scope and define how to handle a poisoned lock.

## Check

In a single-threaded test, have a queue callback call try_lock on the same mutex and assert that it succeeds.

## Watch for

A named guard can remain live past its final use until the end of the block.

## Deliver

A bounded critical section and a reentry test.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 4.1.3
