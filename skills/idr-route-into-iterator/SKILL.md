---
name: idr-route-into-iterator
description: "Use when a for loop unexpectedly consumes a collection or yields the wrong item type."
---

# Choose an iteration mode from the caller's ownership needs

Use when a for loop unexpectedly consumes a collection or yields the wrong item type.

## Procedure

1. Determine whether the caller needs to read, edit or take each item.
2. For a collection that supports all three, implement IntoIterator for shared references, mutable references and owned values using the corresponding underlying iterators.
3. Check that each form yields the intended public item type without exposing storage handles.

## Check

Loop over a borrowed batch of two Strings, append a period through a mutable borrow, then move the updated Strings into a new vector and verify both endings.

## Watch for

Implementing only an inherent into_iter method does not satisfy the trait a for loop requires.

## Deliver

An ownership-to-item mapping and an executable loop for each supported mode.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 3.2.4
