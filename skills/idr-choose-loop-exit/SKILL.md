---
name: idr-choose-loop-exit
description: "Use when iteration must break, propagate an error or stop mapping at a sentinel."
---

# Choose a loop or adapter by its stopping rule

Use when iteration must break, propagate an error or stop mapping at a sentinel.

## Procedure

1. Write down which input ends processing and whether that item must remain available.
2. Use a for loop for explicit control flow, try_for_each for fallible effects or map_while for a transformed prefix.
3. Use a peekable cursor if the terminator must be preserved and verify what the next consumer receives.

## Check

Process 5, 8, 0 and 13 up to a zero sentinel using map_while on a borrowed iterator and require output 5 and 8 with 13 left as the next item.

## Watch for

map_while consumes the item that makes the closure return None and does not promise fused behavior after that point.

## Deliver

A stopping rule and a test of the unconsumed suffix.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 3.2.5
