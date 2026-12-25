---
name: idr-audit-derived-semantics
description: "Use when automatic trait derivation may expose fields, add bounds or produce an invalid default."
---

# Check derived implementations against domain rules

Use when automatic trait derivation may expose fields, add bounds or produce an invalid default.

## Procedure

1. Write the expected behavior for each proposed derive, including defaults and which fields participate.
2. Use derives where field-by-field behavior matches those expectations and inspect the bounds on generic fields.
3. Remove a conflicting derive before supplying a manual implementation for the exceptional behavior.

## Check

Require a new page selector to default to page 1 and verify its clone compares equal after setting the page to 4.

## Watch for

A numeric field can default to zero even when the public API numbers pages from one.

## Deliver

A justified derive list and a regression test for the exceptional rule.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 2.2.5
