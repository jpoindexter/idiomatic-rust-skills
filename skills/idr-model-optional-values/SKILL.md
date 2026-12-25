---
name: idr-model-optional-values
description: "Use when a legal payload can also mean missing or a custom enum only records presence."
---

# Replace a missing-value sentinel with Option

Use when a legal payload can also mean missing or a custom enum only records presence.

## Procedure

1. Identify the full set of valid payloads and decide whether absence needs an explanation.
2. Use Option for ordinary absence and retain a separate error path for failed lookups.
3. Handle absence where the caller can choose a fallback and borrow the payload if it must remain available.

## Check

Check that a configured delay of zero produces Some(0), an unset delay produces None and malformed text produces an error.

## Watch for

Applying a default during parsing can erase the distinction between explicit zero and an unset value.

## Deliver

A presence-aware API and tests for absent, present and invalid inputs.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 2.1.4
