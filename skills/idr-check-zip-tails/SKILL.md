---
name: idr-check-zip-tails
description: "Use when a Rust zip comparison passes even though a clone, export or playlist has missing or extra items."
---

# Catch unequal tails in paired iterator checks

Use when a Rust zip comparison passes even though a clone, export or playlist has missing or extra items.

## Procedure

1. Specify whether the contract compares entire sequences or deliberately consumes only a common prefix.
2. Use Iterator::eq for whole-sequence equality on finite inputs. For paired edits over slices, reject unequal lengths before the first write.
3. For a streaming comparison that needs a mismatch position, advance both iterators together. Report a one-sided end separately from a differing pair and succeed only on a simultaneous end.

## Check

Compare a reference playlist with itself, a shorter prefix, an extended copy and a reordered copy. Only the exact copy may pass. Include two empty lists.

## Watch for

An all predicate over zip sees only the pairs yielded. A matching prefix can pass even when one side is empty.

## Deliver

A comparison contract and regression cases that detect both tail directions.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 6.11.3 3.2.5
