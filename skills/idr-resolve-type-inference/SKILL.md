---
name: idr-resolve-type-inference
description: "Use when Rust cannot infer the type of an empty value, conversion or collection."
---

# Resolve an ambiguous generic expression

Use when Rust cannot infer the type of an empty value, conversion or collection.

## Procedure

1. Locate the first expression with more than one valid output type.
2. Find the concrete type required by its consumer and annotate the binding or supply the missing generic argument at the call.
3. Remove redundant annotations one at a time and recheck the smallest failing target.

## Check

Parse the text 300 as u16 and assert success, then use u8 in a separate test and assert a range error.

## Watch for

An arbitrary annotation can make code compile while changing the range of accepted values.

## Deliver

The smallest annotation that pins the intended type and a boundary test.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 2.1.3
