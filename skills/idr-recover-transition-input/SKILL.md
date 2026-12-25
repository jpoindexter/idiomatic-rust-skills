---
name: idr-recover-transition-input
description: "Use when a fallible Rust operation consumes the only handle to a retryable workflow."
---

# Preserve work after a failed state transition

Use when a fallible Rust operation consumes the only handle to a retryable workflow.

## Procedure

1. Determine which failures leave the source state valid and which require a distinct recovery state.
2. Perform validation before irreversible work and move the payload into the destination only on success.
3. Return the recoverable handle together with an actionable error for each retryable failure.

## Check

Reject a print job with a missing page size, correct the returned job and verify that retry preserves its original three pages and job identifier.

## Watch for

Returning the old state after a partial external write can make a retry duplicate the effect.

## Deliver

A fallible transition with a recovery test and explicit retry conditions.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 8.1
