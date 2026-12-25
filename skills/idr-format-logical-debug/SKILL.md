---
name: idr-format-logical-debug
description: "Use when derived formatting exposes recursive links or internal storage details."
---

# Show logical contents in Debug output

Use when derived formatting exposes recursive links or internal storage details.

## Procedure

1. Specify which logical values a developer needs to inspect and which fields should stay hidden.
2. Use the appropriate Formatter helper and feed it borrowed entries in their observable order.
3. Check compact and pretty output along with the empty case and verify formatting preserves the value.

## Check

Format a ring buffer after wraparound and assert the oldest item appears first, each item appears once and no backing index is printed.

## Watch for

Walking raw storage can display stale entries or expose implementation details that misrepresent logical order.

## Deliver

A Debug implementation and logical output assertions.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 6.11.4
