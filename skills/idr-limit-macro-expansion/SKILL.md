---
name: idr-limit-macro-expansion
description: "Use when a call needs variable arity or access to argument syntax."
---

# Keep variadic expansion predictable

Use when a call needs variable arity or access to argument syntax.

## Procedure

1. Try an iterator or slice parameter first and identify what still requires macro syntax.
2. Choose a repetition count and an explicit trailing separator policy.
3. Expand each value expression once and in the documented order before handing results to regular code.

## Check

Pass three counter increments with a trailing comma to a capture macro and assert it yields 1, 2 and 3 with a final count of 3.

## Watch for

Substituting the same expression twice can duplicate a state change.

## Deliver

A variadic interface with an evaluation-order test.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 5.1.2
