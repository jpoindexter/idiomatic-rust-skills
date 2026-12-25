---
name: idr-prove-disjoint-iteration
description: "Use when a custom iterator returns mutable references that callers may retain simultaneously."
---

# Yield mutable items from disjoint storage

Use when a custom iterator returns mutable references that callers may retain simultaneously.

## Procedure

1. Determine whether every logical position maps to a distinct element for the whole traversal.
2. Delegate to iter_mut or repeatedly split an exclusive slice into the yielded element and the remaining tail.
3. Remove each yielded element permanently from the cursor's accessible region and reject designs that can revisit it.

## Check

Hold two successive mutable items at once, write 11 through the second and 7 through the first, then verify the source contains 7 followed by 11.

## Watch for

A cursor that can revisit a location cannot safely hand out independent mutable references to it.

## Deliver

A safe disjoint traversal and a test holding two results concurrently.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 3.2.4
