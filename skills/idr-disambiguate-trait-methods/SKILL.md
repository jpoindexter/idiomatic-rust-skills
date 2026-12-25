---
name: idr-disambiguate-trait-methods
description: "Use when two traits provide methods with the same name on one receiver."
---

# Resolve conflicting trait method names

Use when two traits provide methods with the same name on one receiver.

## Procedure

1. Identify every candidate trait in scope and the behavior required at each call site.
2. Use a fully qualified trait call for an isolated collision or constrain a generic helper to the intended trait.
3. Give public convenience methods distinct names if callers otherwise need to disambiguate routinely.

## Check

Implement two render traits on a report, import both and verify qualified calls produce distinct text and HTML outputs.

## Watch for

Changing the argument count alone does not reliably select a trait method.

## Deliver

An unambiguous call site with both traits in scope.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 5.2.4
