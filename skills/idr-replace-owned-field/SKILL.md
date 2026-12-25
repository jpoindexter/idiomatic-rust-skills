---
name: idr-replace-owned-field
description: "Use when a method needs to replace owned data through a mutable reference and return the old value."
---

# Return a displaced field without cloning

Use when a method needs to replace owned data through a mutable reference and return the old value.

## Procedure

1. Determine which replacement preserves a valid containing object.
2. Validate the incoming value before taking anything out.
3. Use std::mem::replace to install the new value and return the old one, or take when the default is valid.

## Check

Swap an active non-Clone writer for a standby writer and assert that the returned writer has the old ID and the active slot has the new ID.

## Watch for

Taking a field before validation can leave an unintended default after an error.

## Deliver

A move-based replacement method and a non-Clone test.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 4.4
