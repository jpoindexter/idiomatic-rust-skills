---
name: idr-bridge-option-result
description: "Use when a chain mixes Option and Result and the question mark operator cannot cross the boundary."
---

# Preserve the difference between missing and malformed input

Use when a chain mixes Option and Result and the question mark operator cannot cross the boundary.

## Procedure

1. Decide whether a missing value is allowed, required or itself a failure.
2. Use ok_or_else for a required value or transpose an optional fallible conversion to preserve absence.
3. Use ok or err only when the discarded side has no value to the caller.

## Check

For an optional port, verify missing input yields Ok(None), text 8080 yields Ok(Some(8080)) and text west returns a parse error.

## Watch for

Calling ok on a failed parse can turn invalid configuration into an apparently harmless omission.

## Deliver

A conversion boundary and a three-case test covering absence, success and failure.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 3.1.2
