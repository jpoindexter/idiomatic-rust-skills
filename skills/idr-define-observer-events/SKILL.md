---
name: idr-define-observer-events
description: "Use when a component needs to notify multiple independently registered consumers."
---

# Separate event publication from subscriber behavior

Use when a component needs to notify multiple independently registered consumers.

## Procedure

1. Compare a single callback with the actual requirements for multiple listeners and removal.
2. Define an event payload containing only the data subscribers need after a state change.
3. Supply registration and removal operations and state whether a listener added during delivery sees the current event.

## Check

Register two counters, publish once, remove one and publish again, then verify counts of one and two.

## Watch for

Passing mutable publisher state to every listener makes outcomes depend on notification order.

## Deliver

An event contract and a subscription lifecycle test.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 5.5 5.5.1
