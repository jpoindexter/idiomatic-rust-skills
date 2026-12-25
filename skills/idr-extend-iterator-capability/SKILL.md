---
name: idr-extend-iterator-capability
description: "Use when a reusable operation should work across Rust iterator adapters without collecting their items."
---

# Extend iterators by capability

Use when a reusable operation should work across Rust iterator adapters without collecting their items.

## Procedure

1. Express the required operation through an iterator supertrait such as DoubleEndedIterator.
2. Place a Sized bound on a consuming helper where needed and keep the result in terms of Self::Item.
3. Implement the extension for all qualifying iterators and test both owned and borrowed items.

## Check

Have a helper take the back item before the front item and check that a range from 2 through 5 yields 5 then 2 while a one-item iterator yields no pair.

## Watch for

Bounding every item by Clone can exclude valid iterators whose items can simply be moved.

## Deliver

A capability-based iterator extension and boundary tests.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 7.3 7.4
