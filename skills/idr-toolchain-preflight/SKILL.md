---
name: idr-toolchain-preflight
description: "Use when a Rust example builds on one machine but fails before compilation on another."
---

# Identify the Rust toolchain for a checkout

Use when a Rust example builds on one machine but fails before compilation on another.

## Procedure

1. Record the host, shell, intended target and project toolchain file.
2. Resolve cargo and rustc in the current environment and compare rustc -vV with cargo -V. Identify missing compiler, linker or target separately.
3. Check an isolated dependency-free program with the selected compiler when authorized. Keep system installation changes separate.

## Check

If rustc reports a version but linking fails, capture the linker diagnostic and avoid reporting a missing Rust compiler.

## Watch for

An editor may resolve a different PATH than the terminal.

## Deliver

A host and target inventory plus the earliest failing tool.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — A.1 A.1.1 A.1.2 A.1.3 1.4
