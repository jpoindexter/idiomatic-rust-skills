---
name: idr-borrow-input-views
description: "Use when a helper takes ownership or demands a specific collection just to inspect or edit data."
---

# Borrow only the view a function needs

Use when a helper takes ownership or demands a specific collection just to inspect or edit data.

## Procedure

1. Identify whether the helper reads, edits elements or changes the buffer length.
2. Accept a shared slice for reads or a mutable slice for fixed-length edits.
3. Require a mutable growable buffer only when the operation needs its storage capabilities.

## Check

Apply a sample clamp to the middle two elements of a four-element array and verify both outside values stay unchanged.

## Watch for

A parameter of type &mut Vec<T> excludes mutable array slices even when resizing is unnecessary.

## Deliver

A borrowed API exercised on a subrange.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 4.2.2
