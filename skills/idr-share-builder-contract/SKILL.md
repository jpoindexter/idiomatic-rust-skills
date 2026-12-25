---
name: idr-share-builder-contract
description: "Use when generic code needs to finalize more than one concrete builder type."
---

# Share construction behavior across builders

Use when generic code needs to finalize more than one concrete builder type.

## Procedure

1. Identify a real generic caller and the one construction operation it needs.
2. Define a small trait with associated output and error types when each builder determines both.
3. Expose a discoverable builder entry point on each product and keep product-specific setters inherent.

## Check

Run one generic finalizer with a calendar builder and a chart builder and verify each result has its declared concrete type.

## Watch for

A trait used only to mirror one concrete builder increases the public API without helping callers.

## Deliver

A shared construction trait exercised by two products.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 5.3.2
