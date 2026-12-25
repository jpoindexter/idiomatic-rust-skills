---
name: idr-fit-pattern-to-caller
description: "Use when a port or refactor introduces a hierarchy for a common Rust operation."
---

# Choose a pattern from real call sites

Use when a port or refactor introduces a hierarchy for a common Rust operation.

## Procedure

1. Write down what two callers must accomplish, including who retains the input.
2. Check whether a local idiom, a standard trait or a different data structure already covers both calls.
3. Keep a custom abstraction only if you can name a requirement the simpler design misses.

## Check

Replace a record visitor with a borrowed iterator in a trial and verify that one caller finds record 8 while another can still count all 12 records.

## Watch for

A familiar pattern name can hide a change in ownership or traversal cost.

## Deliver

A before-and-after call site comparison and the constraint that decides the design.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 1.1 1.2 1.3
