---
name: idr-reject-stale-commands
description: "Use when a delayed play or seek operation might target a new track in the same slot."
---

# Reject queued commands after receiver replacement

Use when a delayed play or seek operation might target a new track in the same slot.

## Procedure

1. Capture the receiver identity and generation when queueing work. Define which transitions invalidate pending work.
2. Advance the generation on replacement or explicit cancellation before other state changes become visible.
3. Recheck identity and generation at the point of mutation, including after any asynchronous preparation. Serialize that check with the mutation.

## Check

Queue Play for track A, replace it with B and deliver the old command. B must remain stopped. A newly issued Play for B must still work.

## Watch for

Reusing a slot identifier or allowing a generation to wrap into an outstanding token can make an old command look current.

## Deliver

An event trace showing the rejected operation and a successful current command.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 5.6.1 5.6.2 8.1
