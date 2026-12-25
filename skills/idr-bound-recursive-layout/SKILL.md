---
name: idr-bound-recursive-layout
description: "Use when a struct or enum nests its own type by value and the compiler reports infinite size."
---

# Give recursive data a finite layout

Use when a struct or enum nests its own type by value and the compiler reports infinite size.

## Procedure

1. Trace each path from a type back to itself through inline fields.
2. Break every such cycle with owned indirection such as Box or a collection of children.
3. Provide a terminating case and keep ordinary payloads inline unless they need separate ownership.

## Check

Build a literal expression with value 7 and nest it inside two boxed negations, then verify that evaluation returns 7.

## Watch for

Wrapping an inline recursive field in Option alone leaves the size cycle intact.

## Deliver

A finite recursive representation and a test covering its leaf and nested forms.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 2.1.3
