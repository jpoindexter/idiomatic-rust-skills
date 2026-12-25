---
name: idiomatic-rust
description: "Use for idiomatic Rust decisions, Brenden Matthews companion tasks, borrowing, clone costs, trait dispatch, fallible iteration, patterns, Rust API design, stale queued commands, typestate, macros, and Rust code review."
---

# Idiomatic Rust

Identify the caller and the behavior that must survive a change. Record the crate edition, toolchain constraints and the concrete type crossing the boundary. Preserve the public contract unless the caller explicitly wants a change.

## Pick the narrowest procedure

Run commands from this skill directory. Resolve its path first if the caller is elsewhere. Keep the checkout intact behind the installation link.

- Search a symptom or API with `python3 scripts/run.py find "Cow::to_mut"`. Inspect the ranked triggers and read the selected procedure with `python3 scripts/run.py show idr-defer-cow-write`. Read the matching sibling SKILL.md directly if Python is unavailable.
- List related decisions with `python3 scripts/run.py flows`. For a delayed Play after replacing a track, run `python3 scripts/run.py flow deck`. Read each applicable step with `show`. Skip steps with no bearing on the caller.
- For missing rows or fields, use `flow batch` for parsing and `flow lookup` for dependent reads. Use `lab imports` to see failure positions and `lab tails` to check a comparison that ignores extra items.
- For section references use `section 9.7` or `page 219`. With a user-supplied local copy and PyMuPDF, use `index "/path/to/book.pdf" Cow`. Confirm the actual passage when relying on page suggestions. Keep book content local.
- For concurrency ordering or synchronization internals, also consult rust-atomics when installed. Use rust-best-practices for wider project conventions when available.

## Exercise and deliver

1. Trace the relevant data through construction, use and cleanup. Write the expected outcome for a normal case and a failure or boundary case.
2. Follow the selected procedure. Make only changes authorized for the current task. Preserve useful compiler diagnostics and verify any toolchain-specific advice against the project's pinned version.
3. For an isolated illustration, use `python3 scripts/run.py labs` then `python3 scripts/run.py lab commands` or the matching example. Only bundled Rust tests run here.
4. Check the real caller separately if authorized. Report the chosen tradeoff, evidence and limits. A passing example leaves application behavior, timing and hardware unverified.
