---
name: idr-release-refcell-guards
description: "Use when a callback may reborrow a Rust RefCell while another borrow is still live."
---

# Release RefCell guards before reentrant calls

Use when a callback may reborrow a Rust RefCell while another borrow is still live.

## Procedure

1. Identify which borrow guard remains alive when control transfers to outside code.
2. Move or copy the callback input out inside a short scope and let the guard drop before invoking the callback.
3. Use try_borrow or try_borrow_mut when a conflict is a valid condition the caller can handle.

## Check

Pop one event from a queue and let its callback enqueue a second event, then assert that the second event remains queued without a borrow panic.

## Watch for

A temporary guard in a conditional expression can live into the branch that runs the callback.

## Deliver

A reentrant callback test and a scoped borrow change.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 9.4 9.5
