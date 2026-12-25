---
name: idr-curate-crate-prelude
description: "Use when Rust users repeatedly miss extension traits or import many modules for a basic operation."
---

# Select a minimal crate prelude

Use when Rust users repeatedly miss extension traits or import many modules for a basic operation.

## Procedure

1. Collect the explicit imports from the smallest realistic consumer and identify recurring public names.
2. Re-export only those types and traits from a dedicated public prelude module while preserving explicit import paths.
3. Compile a downstream example using the prelude alongside another library and check for ambiguous names or methods.

## Check

Build a fixture that imports a plotting prelude and a second prelude exporting Color, calls the plotting extension and resolves Color to the second library alone.

## Watch for

Re-exporting entire modules with glob imports can create new consumer conflicts whenever those modules grow.

## Deliver

A curated prelude and a two-library import fixture.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 8.4
