---
name: idr-protect-private-fields
description: "Use when callers can mutate fields in ways that invalidate a type."
---

# Protect invariants behind narrow accessors

Use when callers can mutate fields in ways that invalidate a type.

## Procedure

1. List the field combinations that must remain valid across every public operation.
2. Keep those fields private and expose read access through the narrowest useful view.
3. Replace unrestricted mutable access with methods that check the proposed change before writing.

## Check

Try adding a duplicate seat to a reservation and assert that the error leaves the original one-seat slice unchanged.

## Watch for

Returning a mutable reference to the entire collection can defeat private field checks.

## Deliver

An encapsulated type and a rejected mutation test.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 4.4
