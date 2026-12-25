---
name: idr-isolate-pure-update
description: "Use when a Rust state update is difficult to test because it reads the clock or writes to external systems."
---

# Separate deterministic calculations from effects

Use when a Rust state update is difficult to test because it reads the clock or writes to external systems.

## Procedure

1. Inventory every read and write outside the calculation, including time, random inputs and shared counters.
2. Pass observations in as values and return the next state together with any requested effects.
3. Execute effects at the boundary and compare repeated calculations on identical inputs.

## Check

Give a reminder due at tick 40 the same pending state and tick 41 twice and verify equal outputs with one requested notification per call and zero direct sends.

## Watch for

An immutable receiver can still perform I/O or read a changing global value.

## Deliver

A deterministic update function and a separate effect executor test.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 9.1 9.3
