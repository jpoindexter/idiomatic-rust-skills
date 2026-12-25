---
name: idr-relax-sized-bound
description: "Use when Rust rejects a str, slice or dyn trait argument because a generic helper assumes Sized."
---

# Accept unsized inputs through borrowed generic parameters

Use when Rust rejects a str, slice or dyn trait argument because a generic helper assumes Sized.

## Procedure

1. Locate the implicitly sized parameter in the failing signature and identify all operations that require an owned value or a known layout.
2. If the helper only borrows its input, try a reference to T with T: ?Sized and the required behavior bounds. Follow forwarding methods for a second implicit Sized requirement.
3. Compare the borrowed API with a concrete slice or trait reference. Use the simplest signature that accepts the intended callers without a new allocation.

## Check

Call the same reader with a string slice and a borrowed owned string. Pass str explicitly as a type argument once so an extra reference cannot mask the bound.

## Watch for

Adding ?Sized relaxes a bound. It cannot give an ordinary local variable storage for a dynamically sized value by value.

## Deliver

The smallest compatible signature and callers that exercise both sized and unsized input.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 2.2.6 9.7
