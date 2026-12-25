---
name: idr-ffi-owner
description: "Use when a platform library exposes an opaque handle with a matching release call."
---

# Define a foreign handle lifetime

Use when a platform library exposes an opaque handle with a matching release call.

## Procedure

1. Record the foreign contract for acquisition, transfer, thread affinity and shutdown order.
2. Represent successful acquisition with one owning value. Keep temporary borrowed views within the owner's lifetime.
3. Use a fake backend to count releases after construction failure, ordinary moves and early errors.

## Check

A failed acquisition releases nothing. Moving a successfully acquired handle through two functions and dropping the final owner calls the fake release exactly once.

## Watch for

Moving a raw handle's numeric representation does not establish unique ownership.

## Deliver

A handle lifecycle diagram and mock release counts.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 10.2.2 10.2.3 4.1
