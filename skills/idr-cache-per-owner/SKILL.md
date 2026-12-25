---
name: idr-cache-per-owner
description: "Use when repeated reads compute the same value from stable object data."
---

# Cache a derived value on a single-threaded owner

Use when repeated reads compute the same value from stable object data.

## Procedure

1. Identify the immutable inputs and the lifetime of one cache entry.
2. Keep a std::cell::OnceCell in the owner and compute the value inside get_or_init.
3. Invalidate the cell through exclusive access if the owner permits changing those inputs.

## Check

Read the same document outline twice and a second document once, then assert one build per document.

## Watch for

An unsynchronized OnceCell cannot serve as a shared process-wide static.

## Deliver

An owner-local cache with independent instance tests.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 4.6.4
