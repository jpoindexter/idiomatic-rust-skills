---
name: idr-trace-example-build
description: "Use when a Rust example checks successfully but fails to build or run locally."
---

# Identify the failing stage of a sample build

Use when a Rust example checks successfully but fails to build or run locally.

## Procedure

1. Identify the exact package, example target, edition and any pinned toolchain in the checkout.
2. Record the active rustc and Cargo versions and check the native toolchain only if the target needs it.
3. Run the same example through checking, linking and execution in an approved environment, preserving the first diagnostic.

## Check

For an example named tally that counts two fixture rows, require cargo run --example tally to exit successfully and print 2 after cargo check --example tally succeeds.

## Watch for

A successful type check can leave a missing linker or native dependency undiscovered.

## Deliver

A reproducible command, tool versions and the first failing stage or observed output.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 1.4
