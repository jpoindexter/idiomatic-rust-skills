---
name: idr-wait-on-predicate
description: "Use when a worker can signal readiness before a waiting thread starts."
---

# Wait for a condition under its mutex

Use when a worker can signal readiness before a waiting thread starts.

## Procedure

1. Express readiness as a predicate over state protected by one mutex.
2. Update the state under the lock and notify the appropriate waiters.
3. Use Condvar::wait_while with the inverse readiness predicate and inspect the state through the returned guard.

## Check

Publish a job before the consumer starts and verify it receives the job within a bounded timeout without a second notification.

## Watch for

A notification carries no stored work and a wakeup alone cannot establish readiness.

## Deliver

A guarded wait loop with an early publication test.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 4.1.3
