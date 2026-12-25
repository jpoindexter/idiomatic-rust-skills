---
name: idr-fuse-coroutine-iterator
description: "Use when a Rust iterator adapter must handle repeated polling after its producer ends."
---

# Preserve coroutine termination in an iterator

Use when a Rust iterator adapter must handle repeated polling after its producer ends.

## Procedure

1. Store the pinned producer with a completion flag or in an Option that can be cleared.
2. Map yielded items to Some and map completion to a permanent exhausted state before returning None.
3. Expose fallible items as results and specify whether an error ends iteration or permits recovery.

## Check

Simulate a good packet followed by a terminal decoding error and verify that four next calls return success, error, None and None with no further resume after termination.

## Watch for

Treating a decoding failure as ordinary exhaustion hides truncated input.

## Deliver

An iterator adapter with error and repeated-exhaustion tests.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 8.2
