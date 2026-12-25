---
name: idr-preserve-enumeration-origin
description: "Use when display numbers no longer correspond to the original records."
---

# Keep source positions stable through filtering and reversal

Use when display numbers no longer correspond to the original records.

## Procedure

1. Decide whether each number identifies an original position or a rank among visible items.
2. Enumerate before reordering to retain source positions or afterward to assign display ranks.
3. Apply a one-based offset at presentation and check the iterator supports reversal at the chosen stage.

## Check

Number A, B and C from one, remove B and reverse the visible records, then require C at 3 and A at 1 for source numbering.

## Watch for

Reversing first and enumerating afterward assigns fresh ascending numbers to reversed items.

## Deliver

A numbering rule and a fixture that distinguishes source position from display rank.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 3.2.5
