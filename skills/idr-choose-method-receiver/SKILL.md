---
name: idr-choose-method-receiver
description: "Use when a method leaves callers unsure whether they can reuse or modify the receiver."
---

# Choose a receiver from the caller's next action

Use when a method leaves callers unsure whether they can reuse or modify the receiver.

## Procedure

1. Write the next valid call after the operation and identify any aliasing constraints.
2. Use &self for queries, &mut self for exclusive changes and self to consume a non-Copy value.
3. Reserve consuming transitions for operations that transfer ownership or intentionally end a phase.

## Check

Compile a draft edited twice and then submitted, and verify a compile-fail test rejects editing the moved draft after submission.

## Watch for

The mut in mut self grants local mutability and still takes the receiver by value.

## Deliver

A receiver choice demonstrated by valid and rejected call sequences.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 4.2.3
