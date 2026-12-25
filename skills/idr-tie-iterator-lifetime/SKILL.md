---
name: idr-tie-iterator-lifetime
description: "Use when a reference returned from next is tied to a temporary guard or the cursor itself."
---

# Tie a borrowed iterator's items to their actual owner

Use when a reference returned from next is tied to a temporary guard or the cursor itself.

## Procedure

1. Identify the allocation that keeps each yielded value alive and the borrow that prevents invalidating it.
2. Delegate to a slice iterator or store a real borrow of the source and express that lifetime in the item type.
3. If data is accessible only through a temporary guard, expose a guarded or owned view or change the storage.

## Check

Keep the first borrowed label after dropping its cursor and read it while the source lives, then verify a version using it after the source drops fails to compile.

## Watch for

PhantomData can describe a lifetime relationship but cannot keep a temporary RefCell guard alive.

## Deliver

A borrowed item signature and paired lifetime acceptance and rejection tests.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 2.1.5 3.2.4
