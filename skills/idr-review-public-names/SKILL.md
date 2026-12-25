---
name: idr-review-public-names
description: "Use when a crate exposes inconsistent terminology or hard-to-find entry points."
---

# Review public names from the caller's perspective

Use when a crate exposes inconsistent terminology or hard-to-find entry points.

## Procedure

1. Review the rendered crate index and write down the nouns and verbs visible on the common path.
2. Use one term per concept across exports, methods and examples and remove accidental repetition in proposed names.
3. Read a complete example using only public names and verify that documentation links follow the same vocabulary.

## Check

Starting at a scheduler's crate index, follow the link to the documented cancel method and compile the example using that exact import path.

## Watch for

Renaming established symbols solely for consistency can strand existing users.

## Deliver

A terminology map and a verified navigation path.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 6.10
