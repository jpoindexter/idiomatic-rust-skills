---
name: idr-drive-pinned-coroutine
description: "Use when a Rust producer needs to pause repeatedly and return a separate terminal value."
---

# Drive a coroutine through yield and completion

Use when a Rust producer needs to pause repeatedly and return a separate terminal value.

## Procedure

1. Check the selected toolchain for coroutine support and keep an explicit state machine available when project constraints rule it out.
2. Specify the resume input, yielded item and final output independently and pin the producer before driving it.
3. Resume through a pinned mutable reference and exit the driver immediately on completion.

## Check

Record progress values 20 and 80 followed by a terminal page count of 6 and assert that the driver makes exactly three resume calls.

## Watch for

Resuming a completed coroutine may panic even if the caller expects an empty result.

## Deliver

A toolchain-specific driver and a complete event trace.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 8.2
