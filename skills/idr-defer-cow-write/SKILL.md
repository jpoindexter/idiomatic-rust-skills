---
name: idr-defer-cow-write
description: "Use when most Rust inputs should pass through unchanged but a minority need normalization."
---

# Delay Cow allocation until the first necessary edit

Use when most Rust inputs should pass through unchanged but a minority need normalization.

## Procedure

1. Use a Cow whose borrowed variant can refer directly to the input for the output lifetime.
2. Inspect the shared view first and call to_mut only inside a branch that actually changes the value.
3. Edit the owned representation in place and return the Cow without forcing ownership on unchanged input.

## Check

Normalize ASCII labels to lowercase and verify that borrowed "rust" stays borrowed while borrowed "RuSt" becomes owned "rust" and the original "RuSt" remains intact.

## Watch for

Calling to_mut before checking for edits clones borrowed input even when the final value is unchanged.

## Deliver

A conditional normalizer with variant and source-preservation checks.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 9.7
