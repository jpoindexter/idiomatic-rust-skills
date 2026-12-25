---
name: idr-compare-lazy-initializers
description: "Use when a crate uses lazy_static, once_cell or static_init and needs a maintainable initialization strategy."
---

# Select a compatible lazy initializer

Use when a crate uses lazy_static, once_cell or static_init and needs a maintainable initialization strategy.

## Procedure

1. Check the minimum Rust version and inspect whether initialization must occur at startup, on demand or through explicit input.
2. Compare the existing crate's timing and failure behavior with std::sync::LazyLock for first access or OnceLock for explicit installation.
3. Change the initializer only if the project's toolchain and lifecycle requirements still hold.

## Check

In a fresh process, verify an on-demand palette has zero builds before first use and one after two lookups on the minimum supported compiler.

## Watch for

Replacing an eager initializer with a lazy one can shift startup failures into a later request.

## Deliver

A compatibility decision and a first-use test.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 4.6.1 4.6.2 4.6.3
