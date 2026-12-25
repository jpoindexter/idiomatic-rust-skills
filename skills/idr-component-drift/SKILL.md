---
name: idr-component-drift
description: "Use when Clippy or rustfmt is available under one toolchain but absent in another."
---

# Diagnose a missing Rust component

Use when Clippy or rustfmt is available under one toolchain but absent in another.

## Procedure

1. Identify the selected compiler and list installed components for that specific toolchain when rustup manages it.
2. Compare target libraries, formatting and lint components with the failing command's requirements.
3. Use a read-only version check to separate missing binaries from project diagnostics and propose only the missing component.

## Check

A working compiler with a missing formatter should produce a formatter-specific finding without suggesting a project source edit.

## Watch for

A component present for another channel does not establish availability here.

## Deliver

A minimal component difference and verification command.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — A.2.3 A.2.1
