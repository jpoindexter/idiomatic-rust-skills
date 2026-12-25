---
name: idr-compare-api-tradeoffs
description: "Use when a proposed library feature trades simpler defaults for more caller control."
---

# Evaluate an API choice with real call sites

Use when a proposed library feature trades simpler defaults for more caller control.

## Procedure

1. Write a common caller and a caller with one legitimate exception to the default.
2. Try both against the candidate signatures and record required imports, setup and conversions.
3. Choose the smallest interface that meets both callers' requirements and record the cost of the rejected alternative.

## Check

Verify a basic table export needs no configuration and a tab-delimited export changes only the delimiter.

## Watch for

Optimizing for the rarest caller can force every consumer to configure unrelated settings.

## Deliver

A decision record with two executable call sites.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 6.1
