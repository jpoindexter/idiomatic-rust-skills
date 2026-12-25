---
name: idr-isolate-global
description: "Use when legacy calls still read global state while a new context owns the settings."
---

# Migrate a singleton without splitting state

Use when legacy calls still read global state while a new context owns the settings.

## Procedure

1. List the reads, writes and implicit initialization paths. Decide which values belong to a session.
2. Move the state into an explicit owner. Temporarily have legacy calls delegate to the same owner without introducing another mutable copy.
3. Migrate each caller and remove the old accessor once the last dependency is gone. Check for cross-session leaks.

## Check

A legacy write followed by a new read in session A must see one change. An independent session B must retain its original setting.

## Watch for

Parallel stores can appear consistent until one path changes a value.

## Deliver

A lifetime owner and an isolation trace.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 10.7 4.6
