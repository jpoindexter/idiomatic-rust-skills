---
name: idr-separate-trait-behavior
description: "Use when a class hierarchy forces Rust types to carry fields they never use."
---

# Extract shared behavior from unrelated representations

Use when a class hierarchy forces Rust types to carry fields they never use.

## Procedure

1. List the operations the consumer calls without referring to any fields.
2. Keep state and constructors on each concrete type and specify only the required behavior in a trait.
3. Implement shared calculations as default methods over required operations and add supertraits only for universal prerequisites.

## Check

Pass a fixed schedule and a list of booked slots to the same availability function and assert that both report two free slots out of five when three are occupied.

## Watch for

A trait that exposes every implementation field still ties callers to a particular storage model.

## Deliver

A small trait, two independent implementations and one shared consumer.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 2.2 2.2.1 2.2.2 2.2.3
