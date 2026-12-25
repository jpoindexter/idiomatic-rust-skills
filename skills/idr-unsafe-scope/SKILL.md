---
name: idr-unsafe-scope
description: "Use when a safe API delegates to an unsafe operation."
---

# Make unsafe obligations local

Use when a safe API delegates to an unsafe operation.

## Procedure

1. List each precondition from the callee contract and the input or type invariant that establishes it.
2. Prefer a checked library operation when it expresses the same behavior. Otherwise narrow the block to the operation that needs it.
3. Keep private state private and check every safe entry point that could invalidate the argument.

## Check

For a two-item window, verify lengths zero and one are rejected before the access and length two returns both items. Never run an invalid unchecked access.

## Watch for

A successful test cannot prove pointer validity across all safe callers.

## Deliver

A per-operation safety argument and boundary evidence.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 10.2 10.2.1 10.2.2
