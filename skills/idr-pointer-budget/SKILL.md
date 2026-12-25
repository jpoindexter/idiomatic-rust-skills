---
name: idr-pointer-budget
description: "Use when a nested container stores individually boxed values or shared mutable handles."
---

# Remove redundant smart-pointer layers

Use when a nested container stores individually boxed values or shared mutable handles.

## Procedure

1. For every layer record its job, such as stable address, dynamic size, shared lifetime or interior mutation.
2. Remove one unjustified layer and check move semantics, retained references and trait-object requirements.
3. Measure allocation behavior and verify iteration, deletion and cleanup with realistic values.

## Check

For three independent strings in a growable sequence, compare direct storage with boxed string headers while preserving all three character buffers and order.

## Watch for

Some use cases depend on stable pointee addresses. A vector can relocate elements when growing.

## Deliver

A layer-by-layer rationale and retained ownership guarantees.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 10.8
