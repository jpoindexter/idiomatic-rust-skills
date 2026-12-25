---
name: idr-evaluate-persistent-collections
description: "Use when a Rust application needs multiple editable descendants of the same collection."
---

# Compare persistent collections under branching history

Use when a Rust application needs multiple editable descendants of the same collection.

## Procedure

1. Specify the operations, iteration order, retained branches and thread-sharing requirements.
2. Compare a standard collection baseline with candidate persistent structures using identical branch and update sequences.
3. Check observable version independence before comparing memory use and update times under the actual retention window.

## Check

Fork revision 10 into two branches, delete item 4 on one and rename it on the other, then verify all three revisions expose their respective contents.

## Watch for

Structural sharing of collection nodes does not prevent shared mutable elements from changing across versions.

## Deliver

A branch-equivalence fixture and measured collection selection.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 9.2 9.8
