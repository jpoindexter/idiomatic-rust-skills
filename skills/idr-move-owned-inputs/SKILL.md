---
name: idr-move-owned-inputs
description: "Use when a function stores a caller's buffer or consumes it to produce a new value."
---

# Move inputs into their destination

Use when a function stores a caller's buffer or consumes it to produce a new value.

## Procedure

1. Find the owner required after the call and check whether the caller needs the original.
2. Take the owned value when the caller can transfer it and move it directly into the result.
3. Return the input on failure if retrying would otherwise require a copy.

## Check

Send a nonempty byte vector through a rejecting queue and verify the returned vector retains its bytes and original allocation address.

## Watch for

Cloning at every call site can erase the benefit of a consuming signature.

## Deliver

An ownership-transferring signature with a retry test.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 4.2 4.2.1
