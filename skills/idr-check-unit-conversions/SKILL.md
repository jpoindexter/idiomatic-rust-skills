---
name: idr-check-unit-conversions
description: "Use when a conversion between numeric wrappers can round, truncate or overflow."
---

# Make unit conversion loss explicit

Use when a conversion between numeric wrappers can round, truncate or overflow.

## Procedure

1. Determine the exact representable range and whether the reverse conversion can recover the input.
2. Use checked arithmetic and a fallible conversion for unsupported values.
3. Name any rounding policy explicitly and reserve infallible conversions for exact mappings over the full input domain.

## Check

Convert 2500 milliseconds to exact whole seconds and expect an error, then confirm 3000 converts to 3 and back to 3000.

## Watch for

An implicit integer division silently discards the remainder.

## Deliver

A conversion contract and exactness tests.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 5.7
