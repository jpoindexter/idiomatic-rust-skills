---
name: idr-define-view-equality
description: "Use when two Rust views may refer to the same logical entity despite differing metadata or storage locations."
---

# Define identity for borrowed views

Use when two Rust views may refer to the same logical entity despite differing metadata or storage locations.

## Procedure

1. Choose whether identity belongs to a single collection or spans multiple collections.
2. Implement PartialEq over the stable identity fields and include the collection identifier when keys are local.
3. Use the same fields for Hash if the views can act as hash keys and implement Eq only for an equivalence relation.

## Check

Compare two revisions of clip 4 in project A as equal and clip 4 in project B as distinct, then verify a hash set retains two entries.

## Watch for

Deriving equality over the entire backing record silently includes editable metadata.

## Deliver

An identity contract and a cross-collection set test.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 7.7
