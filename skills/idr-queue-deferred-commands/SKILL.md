---
name: idr-queue-deferred-commands
description: "Use when a requester needs to describe work now and run it later against a receiver."
---

# Separate a queued operation from its execution

Use when a requester needs to describe work now and run it later against a receiver.

## Procedure

1. Capture the operation's inputs and decide which receiver state to read at execution time.
2. Use an enum for a closed set of operations or a command trait for independently supplied implementations.
3. Keep enqueueing free of receiver mutations and make the executor responsible for ordering.

## Check

Queue a rename followed by a move and verify the item remains unchanged until execution and ends at the new path under its new name.

## Watch for

Capturing a stale receiver snapshot can overwrite changes that occurred while the command waited.

## Deliver

A deferred command representation and ordering test.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 5.6 5.6.1
