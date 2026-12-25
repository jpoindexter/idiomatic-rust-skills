---
name: idr-clone-audit
description: "Use when clone calls were added to satisfy a borrow checker error."
---

# Trace who needs a second owner

Use when clone calls were added to satisfy a borrow checker error.

## Procedure

1. Identify the concrete Clone implementation and the last use on each side.
2. Move a value when the producer is finished, lend a view for a bounded read or copy deliberately for independent mutation.
3. Check that a change to the new owner has the intended effect on the original.

## Check

Clone a vector of integers and mutate one copy. Repeat with two reference-counted handles to the same immutable vector and verify allocation identity separately.

## Watch for

A copied handle may share expensive storage even though a cloned container of plain values is independent.

## Deliver

An ownership graph and justification for each retained copy.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 10.5
