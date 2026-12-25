---
name: idr-chain-builder-updates
description: "Use when callers need to chain configuration and finish by consuming a builder."
---

# Keep earlier settings through fluent updates

Use when callers need to chain configuration and finish by consuming a builder.

## Procedure

1. Choose one receiver style that supports the intended terminal operation.
2. For an owned chain, update only the selected field and return Self from each setter.
3. Specify how repeated setters behave and exercise both a chain and a conditional reassignment.

## Check

Set the width to 80, enable wrapping, then set the width to 60 and verify the result keeps wrapping and uses 60.

## Watch for

Starting from Default in each setter silently erases earlier settings.

## Deliver

A chainable builder with preservation and override tests.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 5.4 5.4.1 5.4.2
