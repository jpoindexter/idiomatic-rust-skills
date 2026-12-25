---
name: idr-weak-backedge
description: "Use when a parent and child stay alive after all external owners are gone."
---

# Break a shared ownership cycle

Use when a parent and child stay alive after all external owners are gone.

## Procedure

1. Map strong edges and identify which object is allowed to keep each other object alive.
2. Make observation-only back references weak when disappearance is valid and handle a failed upgrade.
3. Release all outside owners in different orders and observe drop counts or weak upgrades.

## Check

After dropping the sole parent while a child remains independently owned, the child's back reference must fail to upgrade without a panic.

## Watch for

Keeping an upgraded handle inside a long-lived callback can recreate the cycle.

## Deliver

An ownership graph and final-release evidence.

## Reading

Brenden Matthews, *Idiomatic Rust* (Manning, 2024). Sections — 10.8 5.5.2
