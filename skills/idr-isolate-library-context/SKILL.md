---
name: idr-isolate-library-context
description: "Use when independent consumers interfere through configuration, caches or counters."
---

# Put mutable library state in an explicit context

Use when independent consumers interfere through configuration, caches or counters.

## Procedure

1. Inventory state by owner and identify which values must survive a single operation.
2. Create a context that owns that state and pass only the required access to helpers.
3. Specify what creating, sharing and dropping a context does to its state.

## Check

Interleave two formatters with different decimal separators and verify each keeps its own output and invocation count.

## Watch for

A hidden static in a helper can reconnect otherwise separate contexts.

## Deliver

A context lifecycle contract and an isolation test.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 6.9
