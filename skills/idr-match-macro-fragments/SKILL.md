---
name: idr-match-macro-fragments
description: "Use when a macro must accept several distinct forms of Rust syntax."
---

# Match a declarative macro's input precisely

Use when a macro must accept several distinct forms of Rust syntax.

## Procedure

1. List the permitted invocations and the kind of Rust syntax expected in each position.
2. Choose narrow fragment specifiers such as ident, ty or expr and put specific rules before broad ones.
3. Keep matching and expansion separate from ordinary runtime work by calling a typed helper.

## Check

Compile a registration macro that accepts a bare handler name and verify a handler call expression fails in that position.

## Watch for

The first matching rule wins even if its expansion subsequently fails to type-check.

## Deliver

A macro grammar with accepted and rejected invocations.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 5.1 5.1.1
