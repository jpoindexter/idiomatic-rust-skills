---
name: idr-select-proc-macro-form
description: "Use when a Rust code generator must append an implementation, transform an item or parse custom input."
---

# Choose a procedural macro form by expansion site

Use when a Rust code generator must append an implementation, transform an item or parse custom input.

## Procedure

1. Write the desired call site and its expanded Rust equivalent before designing the macro.
2. Choose derive for additions beside a declaration, an attribute for replacing an annotated item or a function-like macro for standalone input.
3. Mark the library target as a procedural macro crate and test the exported macro from a separate consumer target.

## Check

Apply a tracing attribute to a function returning 17 and verify that its consumer sees one trace event and the unchanged return value.

## Watch for

Emitting the original declaration again from a derive macro creates a duplicate definition.

## Deliver

A macro entry point with a consumer fixture and expected expansion.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 8.3
