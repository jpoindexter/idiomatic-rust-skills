---
name: idr-accept-capturing-policies
description: "Use when a higher-order function accepts plain functions but rejects a caller's local configuration."
---

# Accept caller-supplied logic with a closure

Use when a higher-order function accepts plain functions but rejects a caller's local configuration.

## Procedure

1. Identify which operation varies between callers and specify its input and output.
2. Keep data traversal in the host function and pass the changing calculation as a parameter with an appropriate callable trait bound.
3. Use a closure to adapt extra arguments from the surrounding scope and isolate I/O from the calculation.

## Check

Apply both a named even-number predicate and a closure capturing a cutoff of 6 to the values 4, 7 and 8, expecting 4 and 8 versus 7 and 8.

## Watch for

A plain fn pointer parameter excludes closures that capture local variables.

## Deliver

A reusable higher-order function and tests with capturing and noncapturing callers.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 3.2 3.2.1
