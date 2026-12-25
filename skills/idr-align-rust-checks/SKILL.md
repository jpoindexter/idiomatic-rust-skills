---
name: idr-align-rust-checks
description: "Use when local feedback and CI disagree about library style or lint failures."
---

# Align formatting and lint checks across environments

Use when local feedback and CI disagree about library style or lint failures.

## Procedure

1. Compare the active compiler, component versions, workspace selection and feature settings.
2. Run cargo fmt --all -- --check and cargo clippy --workspace --all-targets with the project's supported feature flags.
3. Match the local and CI commands and retain narrowly justified lint exceptions at the relevant item.

## Check

In a disposable fixture, introduce a formatting defect in an example target and confirm the check fails before formatting and succeeds afterward.

## Watch for

Clean formatting and lint results do not verify library behavior.

## Deliver

Reproducible check commands with a negative control.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 6.5
