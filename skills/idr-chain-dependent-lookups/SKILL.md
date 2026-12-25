---
name: idr-chain-dependent-lookups
description: "Use when a Rust map call creates nested Option or Result values and later lookups depend on earlier success."
---

# Chain dependent lookups without losing failure information

Use when a Rust map call creates nested Option or Result values and later lookups depend on earlier success.

## Procedure

1. Write the return type of each step. Decide whether callers must distinguish a missing outer record from a missing inner field.
2. Use map for a plain transformation. Choose and_then when the next operation returns a compatible wrapper and collapsing the layers preserves the contract.
3. If distinct errors matter, convert them into a common error type with context before chaining. Count downstream calls on each failure path.

## Check

Resolve a playlist and its selected track. A missing playlist must skip track resolution. A failed track lookup must retain its own error. Check the success path resolves exactly once.

## Watch for

Flattening nested absence can erase the difference between an unselected item and a missing record. Keep separate outcomes when the UI offers different recovery actions.

## Deliver

A type trace and evidence that each early exit skips dependent work.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 10.3 3.1.2
