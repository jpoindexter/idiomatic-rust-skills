---
name: idr-choose-interior-cell
description: "Use when a single-threaded Rust object needs limited mutation through a shared reference."
---

# Choose a cell for the permitted write pattern

Use when a single-threaded Rust object needs limited mutation through a shared reference.

## Procedure

1. Prefer an exclusive receiver if callers can supply one without changing the intended access model.
2. Choose Cell for whole-value replacement, OnceCell for one-time initialization or RefCell for checked temporary borrows.
3. Keep the cell private and expose only the operations required by the write policy.

## Check

Initialize a layout cache twice through shared access and verify the initializer runs once and both readers observe the same width of 96.

## Watch for

OnceCell permits initialization through shared access but does not grant unrestricted mutable access through that reference.

## Deliver

A justified cell choice and a test of the allowed write sequence.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 9.4
