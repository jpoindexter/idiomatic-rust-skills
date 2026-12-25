---
name: idr-port-default-arguments
description: "Use when a public API is being ported from Python defaults or C++ overloads."
---

# Replace overloaded calls with explicit defaults

Use when a public API is being ported from Python defaults or C++ overloads.

## Procedure

1. Inventory calls with omitted arguments, explicit zero values and independently selected options.
2. Choose a named convenience function for one common case or an options struct for independent settings.
3. Route every entry point through one implementation that applies defaults exactly once.

## Check

Verify an omitted retry count yields three attempts while an explicit zero retries yields one attempt.

## Watch for

Using zero as an omission marker makes a legitimate zero impossible to request.

## Deliver

A Rust call surface with an omission and override test.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 5.2 5.2.1 5.2.2 5.2.3
