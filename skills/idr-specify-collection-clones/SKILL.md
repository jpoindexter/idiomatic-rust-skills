---
name: idr-specify-collection-clones
description: "Use when a derived clone may alias mutable storage or copy the wrong data."
---

# Define what a collection clone shares

Use when a derived clone may alias mutable storage or copy the wrong data.

## Procedure

1. Specify separately whether the collection structure and element contents are shared after cloning.
2. Inspect each field's Clone behavior and rebuild independent storage through iteration when required.
3. Verify order, full length and mutation behavior for clone and for clone_from into a nonempty destination.

## Check

Clone a two-item agenda into a three-item destination, edit its first owned title and verify the destination has two items and the source titles remain unchanged.

## Watch for

Cloning an Arc-backed element can preserve shared mutable contents even when the outer storage is independent.

## Deliver

A clone contract and destination replacement tests.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 6.11.2 6.11.3
