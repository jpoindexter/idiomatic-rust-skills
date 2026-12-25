---
name: idr-choose-callable-bound
description: "Use when a callback must run once, update state across calls or work through a shared reference."
---

# Set the weakest callable bound the caller needs

Use when a callback must run once, update state across calls or work through a shared reference.

## Procedure

1. Count possible invocations and identify whether the caller owns, mutably borrows or shares the callback.
2. Accept FnOnce for a single consuming call, FnMut for repeated exclusive calls or Fn when only shared access is available.
3. Exercise the narrowest acceptable closure and retain less restrictive callers as controls.

## Check

Verify a two-pass visitor accepts a closure incrementing a local counter and leaves it at 2, but rejects one that moves a captured String out on the first call.

## Watch for

Requiring Fn for every repeated call excludes closures that need mutable access to their captures.

## Deliver

A callback bound justified by invocation count and access tests.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 3.2.2
