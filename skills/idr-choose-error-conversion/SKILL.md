---
name: idr-choose-error-conversion
description: "Use when one underlying error type can arise at different stages of the same operation."
---

# Choose between From and map_err at a question mark site

Use when one underlying error type can arise at different stages of the same operation.

## Procedure

1. List the failing calls and the information available only at each call site.
2. Use From for a single context-independent conversion that applies to every occurrence of the source error.
3. Use map_err before ? when the conversion needs a field, offset or operation name.

## Check

Parse row and column as integers and verify that bad text in each position returns the corresponding field name with the original parse error.

## Watch for

One blanket conversion from a parse error cannot infer which input field produced it.

## Deliver

A conversion policy and two failures traced to distinct call sites.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 3.1.2
