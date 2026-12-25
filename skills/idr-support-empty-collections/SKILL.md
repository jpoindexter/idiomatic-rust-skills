---
name: idr-support-empty-collections
description: "Use when a custom collection assumes an initial element even when callers need an empty value."
---

# Represent a collection's empty state explicitly

Use when a custom collection assumes an initial element even when callers need an empty value.

## Procedure

1. Define the observable behavior of construction, inspection and removal when no entries exist.
2. Represent absence directly in the storage and align new and Default when appropriate.
3. Exercise transitions from empty to populated and back through public methods.

## Check

For an empty history, verify the iterator yields nothing, add and remove one entry, then verify a second removal returns None.

## Watch for

A sentinel payload can appear as a real entry and impose an unnecessary Default bound on elements.

## Deliver

An empty-state contract and a round-trip regression test.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 6.11.2
