---
name: idr-choose-trait-receiver
description: "Use when a trait call requires constructing a dummy value or ignores its receiver."
---

# Choose between an associated function and an instance method

Use when a trait call requires constructing a dummy value or ignores its receiver.

## Procedure

1. Determine whether the answer depends on the concrete type or on the state of a particular value.
2. Use a receiver for instance data and a receiverless associated function for type-only behavior.
3. Call the latter through a named type parameter and constrain it to sized implementors if the remaining trait must support dynamic dispatch.

## Check

Verify a format's file extension can be queried without allocating a document while documents with 2 and 9 pages return different page counts.

## Watch for

A receiverless function without a suitable restriction can prevent the trait from being used as a trait object.

## Deliver

A receiver choice demonstrated by type-only and instance-dependent calls.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 2.2.4
