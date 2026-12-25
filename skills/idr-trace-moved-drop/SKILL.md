---
name: idr-trace-moved-drop
description: "Use when a resource stays live after its original binding goes out of scope."
---

# Trace destruction after moving a value

Use when a resource stays live after its original binding goes out of scope.

## Procedure

1. Follow the value through moves into fields, collections and return values.
2. Mark the last owning location and any handles that share ownership.
3. Use a Drop probe to observe when the owner releases its contents.

## Check

Move a probe into a job queue, pop the job, then verify zero drops until the popped job is discarded and one afterward.

## Watch for

Dropping a reference leaves the referenced owner alive.

## Deliver

An ownership trace with a measured release point.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 4.1.2
