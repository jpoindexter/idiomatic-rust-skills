---
name: idr-release-weak-observers
description: "Use when a publisher keeps observers alive after their owners release them."
---

# Let expired subscribers disappear

Use when a publisher keeps observers alive after their owners release them.

## Procedure

1. Identify the owner responsible for keeping each observer alive and choose Rc or Arc for that sharing model.
2. Store weak handles in the registry and upgrade live entries into a temporary delivery list.
3. Prune failed upgrades and release registry borrows or locks before invoking subscribers.

## Check

Drop the last owner of one of two listeners before delivery and verify only the survivor runs and the registry shrinks to one.

## Watch for

A listener retained by a strong registry entry can form an ownership cycle with its publisher.

## Deliver

A weak subscriber registry with an expiration test.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 5.5.2
