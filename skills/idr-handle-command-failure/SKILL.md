---
name: idr-handle-command-failure
description: "Use when batched operations may fail after earlier operations have changed state."
---

# Specify how a command queue handles partial failure

Use when batched operations may fail after earlier operations have changed state.

## Procedure

1. Give each command a result and identify which effects can already have happened on error.
2. Define whether the executor stops, retains pending commands or continues with a failure report.
3. Track successful operations separately and require an explicit policy before retrying any operation with side effects.

## Check

Inject a failure before the second of three appends writes and verify a stop-on-error executor records one append and leaves the third command unexecuted.

## Watch for

Replaying the entire batch can duplicate effects from successful commands.

## Deliver

An execution policy and an injected partial failure test.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 5.6.2
