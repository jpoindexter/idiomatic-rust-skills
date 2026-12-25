---
name: idr-add-extension-method
description: "Use when callers need method syntax on an existing Rust type from another crate."
---

# Make a new method opt in through a local trait

Use when callers need method syntax on an existing Rust type from another crate.

## Procedure

1. Define a local trait with a specific Ext name and a receiver that matches the operation.
2. Implement it for the narrowest useful target and borrow inputs when the result needs no ownership.
3. Show the trait import in a consumer module and provide a qualified call for disambiguation.

## Check

Import LineEndExt and verify that a method on str counts two line feeds in a three-line sample, then remove the import and confirm method lookup fails.

## Watch for

An upstream inherent method can take precedence over an extension method with the same name.

## Deliver

An extension trait with import and disambiguation examples.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 7.3
