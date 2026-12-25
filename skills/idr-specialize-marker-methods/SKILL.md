---
name: idr-specialize-marker-methods
description: "Use when an unused generic parameter triggers E0392 or a method should exist for just one configuration."
---

# Expose methods only on the appropriate marker type

Use when an unused generic parameter triggers E0392 or a method should exist for just one configuration.

## Procedure

1. Confirm the parameter represents a distinction the caller knows at compile time.
2. Represent an unstored marker with a private PhantomData field and check that its ownership and auto-trait effects match the wrapper.
3. Keep shared methods on the generic implementation and place configuration-specific methods on the concrete instantiation.

## Check

Verify a reader configured for random access accepts seek while a streaming reader rejects it at compile time, and both support read.

## Watch for

Overlapping generic and concrete inherent methods with the same name can cause duplicate definition errors.

## Deliver

A marker-aware type and compile checks for shared and restricted methods.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 2.1.5
