---
name: idr-accept-standard-inputs
description: "Use when a public operation forces callers to collect or convert data into a crate-specific container."
---

# Accept interoperable collection inputs

Use when a public operation forces callers to collect or convert data into a crate-specific container.

## Procedure

1. List the operations the algorithm performs on its input, including indexing, iteration and repeated traversal.
2. Use a slice for contiguous access or IntoIterator for a single traversal with a clearly specified item type.
3. Exercise the signature with inputs from more than one standard source without adding a temporary collection.

## Check

Call a single-pass total with a three-element integer array and a range yielding the same values and assert both produce 12 for 3 through 5.

## Watch for

A second pass or hidden collect can defeat the intended support for streaming inputs.

## Deliver

A standard input contract with two distinct consumer tests.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 6.4
