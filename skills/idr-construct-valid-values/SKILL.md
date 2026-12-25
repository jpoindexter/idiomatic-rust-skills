---
name: idr-construct-valid-values
description: "Use when a type has several plausible initialization paths."
---

# Make constructors establish valid state

Use when a type has several plausible initialization paths.

## Procedure

1. Identify required inputs and decide whether an empty value is valid.
2. Provide new for direct construction and align Default with a zero-argument new when both describe the same value.
3. Reserve From for obvious infallible conversions and use TryFrom or a fallible constructor for validation.

## Check

Check that a retry limit accepting 1 through 8 accepts both endpoints and rejects 0 and 9 without panicking.

## Watch for

An invalid placeholder from Default can bypass the checks in a named constructor.

## Deliver

A construction API with boundary tests.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 4.3
