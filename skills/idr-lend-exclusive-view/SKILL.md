---
name: idr-lend-exclusive-view
description: "Use when a Rust collection must allow specific edits while protecting private record invariants."
---

# Constrain edits through an exclusive borrowed view

Use when a Rust collection must allow specific edits while protecting private record invariants.

## Procedure

1. Obtain an exclusive reference from a mutable owner lookup and keep it private in an edit view.
2. Expose validated operations that reject invalid changes before writing any field.
3. Limit the view lifetime to the edit and release the borrow before another owner operation.

## Check

Reject a range end of 3 for a segment beginning at 5 and verify its old end of 9 survives, then accept 12 and read it through the owner.

## Watch for

Exposing the underlying mutable record lets callers bypass the validation path.

## Deliver

An edit view with failed and successful update tests.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 7.7
