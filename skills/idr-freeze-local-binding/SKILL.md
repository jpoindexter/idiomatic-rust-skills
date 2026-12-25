---
name: idr-freeze-local-binding
description: "Use when a Rust function builds a value in stages and should stop editing it before later calculations."
---

# End local mutation after construction

Use when a Rust function builds a value in stages and should stop editing it before later calculations.

## Procedure

1. Confine initialization and normalization to a block containing a mutable local.
2. Return the finished value into an immutable binding or shadow the mutable binding when the phase ends.
3. Pass shared references to downstream readers and keep mutation-capable aliases out of the public interface.

## Check

Build and sort a list of ranks 8, 2 and 5, verify the reader sees 2, 5 and 8 and confirm a later push through the immutable binding fails to compile.

## Watch for

Moving the owned value into a new mutable binding can enable edits again.

## Deliver

A construction boundary with a rejected late edit.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 9.5
