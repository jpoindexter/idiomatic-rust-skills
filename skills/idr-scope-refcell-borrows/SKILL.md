---
name: idr-scope-refcell-borrows
description: "Use when several single-threaded owners need to inspect and update the same element."
---

# Limit runtime borrows during shared traversal

Use when several single-threaded owners need to inspect and update the same element.

## Procedure

1. Confirm shared ownership and mutable access are both necessary before combining Rc with RefCell.
2. Copy the needed value or clone the next handle inside a short borrow scope before mutating or invoking callbacks.
3. Use try_borrow_mut where collisions are expected and decide how the caller will handle a busy value.

## Check

Hold a read guard through one handle and require a write attempt through a second to fail, then drop the guard and verify an update to 19 is visible through both.

## Watch for

Cloning an Rc creates another owner of the same cell, so it cannot resolve a borrow conflict.

## Deliver

A scoped access sequence and a reproducible conflict and recovery test.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 3.2.3
