---
name: idr-restore-typed-state
description: "Use when a stored Rust workflow can resume in one of several valid states."
---

# Recover a typed workflow from runtime data

Use when a stored Rust workflow can resume in one of several valid states.

## Procedure

1. Define an enum whose variants carry the distinct typed handles that restoration can produce.
2. Validate the stored state tag and all required payload fields before constructing any handle.
3. Match the variants exhaustively and keep malformed or unknown records on a separate error path.

## Check

Restore a queued export and a finished export, then reject a finished record that lacks its output location.

## Watch for

Defaulting an unknown tag to the most advanced state can bypass required work.

## Deliver

A restoration enum and fixtures for valid and malformed records.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 8.1
