---
name: idr-audit-shared-mutation
description: "Use when a Rust API advertises snapshots or read-only access despite shared interior state."
---

# Trace hidden writes through shared references

Use when a Rust API advertises snapshots or read-only access despite shared interior state.

## Procedure

1. List fields reachable through shared references and inspect any cells, locks or shared handles they contain.
2. Distinguish permitted cache updates from changes that would alter an observable past version.
3. Detach mutable payloads or expose a live view explicitly when snapshots cannot remain independent.

## Check

Clone a drawing snapshot, change a layer title through the live drawing and verify that the snapshot still reports its original title.

## Watch for

Cloning a reference-counted handle can preserve access to the very state a snapshot promises to freeze.

## Deliver

A field-level mutation inventory and a snapshot isolation test.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 9.1 9.4
