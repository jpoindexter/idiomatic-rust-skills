---
name: idr-borrow-private-record
description: "Use when a Rust lookup must share selected data without cloning a record or exposing its representation."
---

# Expose a borrowed view of a private record

Use when a Rust lookup must share selected data without cloning a record or exposing its representation.

## Procedure

1. Create a public view with a private reference to the internal record.
2. Tie the view lifetime to the owner borrow and keep any search key lifetime independent.
3. Return an optional view with narrow accessors and review derived formatting for private fields.

## Check

Look up a chapter by a temporary title, read its page count after dropping the search string and verify that using the view after dropping the catalog fails to compile.

## Watch for

Tying the result to the search key can discard a valid view as soon as a temporary key expires.

## Deliver

A borrowed lookup API with two lifetime fixtures.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 7.7
