---
name: idr-bound-blanket-impl
description: "Use when a generic Rust implementation could prevent a more specific implementation later."
---

# Check blanket implementations for overlap

Use when a generic Rust implementation could prevent a more specific implementation later.

## Procedure

1. List the existing implementations and the types that should remain independently customizable.
2. Describe the smallest family that needs identical behavior and constrain the implementing type accordingly.
3. Move exceptional behavior into a separate wrapper or an explicit strategy if the implementation sets overlap.

## Check

Compile a blanket label implementation for Display types alongside a label implementation for u16 and confirm the conflict, then compile the revised design with both behaviors.

## Watch for

Stable trait selection cannot choose a preferred implementation just because its target looks more specific.

## Deliver

An overlap fixture and a coherent implementation set.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 7.4
