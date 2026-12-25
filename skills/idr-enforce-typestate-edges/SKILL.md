---
name: idr-enforce-typestate-edges
description: "Use when a Rust workflow has operations that should exist only in specific states."
---

# Enforce legal transitions with consuming methods

Use when a Rust workflow has operations that should exist only in specific states.

## Procedure

1. Draw the permitted transitions and label each edge with the data it preserves or discards.
2. Expose construction only for legitimate entry states and keep the state marker private.
3. Place each transition on its source state and consume the old value when returning the destination type.

## Check

Compile a draft-to-proof-to-print sequence, then reject printing a draft, reusing a consumed proof and constructing a proof through Default.

## Watch for

Deriving Default for the entire generic machine can create states that were supposed to require prior work.

## Deliver

A transition table and compile tests for valid and forbidden paths.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 8.1
