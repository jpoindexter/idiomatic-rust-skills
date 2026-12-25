---
name: idr-match-closed-variants
description: "Use when different payload types or states need distinct outcomes in one Rust expression."
---

# Make a branching decision exhaustive

Use when different payload types or states need distinct outcomes in one Rust expression.

## Procedure

1. Represent the closed set as enum variants with just the data each case requires.
2. Match every variant explicitly and make all successful arms produce a common result type.
3. Keep a catch-all only when future cases truly share a fallback or the enum requires one.

## Check

Map a text event to its byte length and a binary event to its buffer length, then add a local Reset variant and require a non-exhaustive match diagnostic.

## Watch for

A wildcard on a closed enum can silently assign an old policy to a new state.

## Deliver

An exhaustive decision and tests for each payload shape.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 3.1 3.1.1
