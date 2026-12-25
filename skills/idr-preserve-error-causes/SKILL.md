---
name: idr-preserve-error-causes
description: "Use when callers need to distinguish domain failures from lower-level errors."
---

# Preserve actionable causes through error conversion

Use when callers need to distinguish domain failures from lower-level errors.

## Procedure

1. Group failure cases by the recovery action each caller can take.
2. Define typed variants with the underlying error and any context needed to locate the failure.
3. Implement Error::source for wrapped causes and use From with ? only when the mapping needs no extra context.

## Check

Inject a reader returning PermissionDenied and verify the import error exposes that source while malformed input returns a separate format variant.

## Watch for

Converting every error to text loses the underlying type and recovery details.

## Deliver

A typed error boundary with source-chain assertions.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 4.5
