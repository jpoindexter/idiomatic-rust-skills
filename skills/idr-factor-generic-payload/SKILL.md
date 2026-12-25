---
name: idr-factor-generic-payload
description: "Use when several functions or structs differ only in the types they carry."
---

# Extract a shared algorithm over different payload types

Use when several functions or structs differ only in the types they carry.

## Procedure

1. Mark every position that must use the same type across inputs, stored values and outputs.
2. Introduce one type parameter for each independent choice and keep fixed metadata concrete.
3. Move payloads through the common implementation without requiring operations it never performs.

## Check

Pass both a String and a non-Clone receipt through the same timestamp wrapper and verify that each can be moved back out with its timestamp intact.

## Watch for

A single parameter for unrelated inputs can accidentally require identical types.

## Deliver

A generic definition and two callers that exercise different payloads.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 2.1 2.1.2 2.1.3
