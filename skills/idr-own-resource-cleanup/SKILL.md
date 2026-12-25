---
name: idr-own-resource-cleanup
description: "Use when a manual cleanup call can be skipped by an early return."
---

# Tie resource release to ownership

Use when a manual cleanup call can be skipped by an early return.

## Procedure

1. Pair each successful acquisition with its release operation, including partial startup failures.
2. Use an existing owning handle or wrap the resource in a guard immediately after acquisition.
3. Put infallible cleanup in Drop and expose a separate finish method if callers must handle release errors.

## Check

Force the second of two permit acquisitions to fail and verify the pool recovers its first permit exactly once.

## Watch for

Aborting the process or leaking the owner can bypass Drop.

## Deliver

An owning guard and a partial acquisition regression test.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 4.1 4.1.1
