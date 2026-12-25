---
name: idr-toolchain-scope
description: "Use when a project or example needs a different compiler version."
---

# Select a Rust channel without changing global defaults

Use when a project or example needs a different compiler version.

## Procedure

1. Inspect the repository pin, declared minimum version and installed toolchains before selecting a compiler.
2. Use an already installed toolchain for one command through rustup run when available. Separate experimental code from stable paths.
3. Compare the reported compiler inside the task with the original shell's compiler afterward.

## Check

A stable build still resolves the original compiler after the isolated check. Report an absent optional channel as unavailable.

## Watch for

Changing the global default for one example affects unrelated workspaces.

## Deliver

Scoped command, versions and the feature requiring the exception.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — A.2 A.2.1 A.2.2 8.2
