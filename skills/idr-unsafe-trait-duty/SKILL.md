---
name: idr-unsafe-trait-duty
description: "Use when an unsafe trait or unsafe method appears in a Rust interface."
---

# Separate trait implementer and method caller contracts

Use when an unsafe trait or unsafe method appears in a Rust interface.

## Procedure

1. Identify what safe generic code assumes about every implementation.
2. Assign guarantees that must hold for every instance to the implementation contract and per-call obligations to the calling boundary.
3. Document who establishes each condition and which safe operations must preserve it.

## Check

For a view that promises stable backing storage, trace whether any safe resizing method can invalidate that promise while a consumer still depends on it.

## Watch for

An unsafe trait alone does not make every method unsafe to call.

## Deliver

A table of responsibilities for implementers, callers and safe consumers.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 10.2.1 10.2.2
