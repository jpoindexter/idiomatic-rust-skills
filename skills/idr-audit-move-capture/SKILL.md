---
name: idr-audit-move-capture
description: "Use when a move closure must outlive its creator or fails on a second invocation."
---

# Distinguish capturing by value from consuming a capture

Use when a move closure must outlive its creator or fails on a second invocation.

## Procedure

1. List what enters the closure by value, including any references that are themselves copied.
2. Check whether the body borrows each capture, mutates it or moves the value out.
3. Move owned data into an escaping closure and borrow it inside the body when repeated calls are required.

## Check

Call a move closure that reads the length of an owned String containing tide twice and expect 4 both times, then verify a variant returning the String by value rejects a second call.

## Watch for

Moving a borrowed reference into a closure cannot extend the lifetime of its referent.

## Deliver

A capture inventory and a repeat-call test tied to the closure body.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 3.2.2
