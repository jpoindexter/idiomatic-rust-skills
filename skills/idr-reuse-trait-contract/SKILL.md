---
name: idr-reuse-trait-contract
description: "Use when a proposed trait duplicates a standard or dependency operation."
---

# Reuse a trait before adding a competing interface

Use when a proposed trait duplicates a standard or dependency operation.

## Procedure

1. Compare the proposed method's inputs, ownership, output and failure semantics with traits already used by the crate.
2. Try the closest existing trait against one built-in type and one application type.
3. Keep a separate trait only for a distinct guarantee and document the difference at the consumer.

## Check

Change a byte exporter to accept Write and verify that sending abc to a Vec<u8> and a cursor produces the same three bytes.

## Watch for

Matching method names can conceal different contracts such as partial and complete writes.

## Deliver

A reused trait bound or a documented semantic reason for a separate contract.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 2.2 2.2.4
