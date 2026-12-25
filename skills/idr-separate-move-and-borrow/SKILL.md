---
name: idr-separate-move-and-borrow
description: "Use when a Rust caller is surprised by which value changes or remains usable after a function call."
---

# Distinguish ownership transfer from mutable borrowing

Use when a Rust caller is surprised by which value changes or remains usable after a function call.

## Procedure

1. Decide whether the caller should retain its original value, observe an edit or give ownership away.
2. Use a shared borrow for inspection, an exclusive borrow for caller-visible edits or a by-value parameter for owned processing.
3. Check whether the concrete input is Copy before assuming a by-value call consumes the caller's binding.

## Check

Pass a u32 by value and verify the caller still sees 12 after a local change, then confirm passing a String by value prevents a later read of the moved binding.

## Watch for

Marking a parameter binding mutable cannot turn a shared reference into an exclusive one.

## Deliver

A signature choice with Copy and move fixtures.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 9.5
