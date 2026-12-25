# Idiomatic Rust Skills

141 practical guides for Rust code review and implementation, organized into 22 workflows with 17 executable Rust examples. Use them from a terminal, Codex or Claude Code.

[Browse the guides](CATALOG.md) · [Look up a section](SECTIONS.md) · [Coverage and limits](COVERAGE.md)

## Try a real decision

A Play command waits for a track to load. While it waits, the DJ replaces that track. How do you keep the new track from starting unexpectedly?

```sh
git clone https://github.com/jpoindexter/idiomatic-rust-skills.git
cd idiomatic-rust-skills
python3 run.py find "queued Play after replacement"
python3 run.py show reject-stale-commands
python3 run.py flow deck
python3 run.py lab commands
```

The guide asks you to identify the receiver, record its generation and recheck both when applying the command. The example uses one deck and checks a stale Play, a current Play and cancellation by Stop. The workflow adds recovery and valid state transitions. No audio devices or songs are involved.

## Diagnose missing data

Run `python3 run.py flow lookup` to decide how to represent absent values, chain dependent reads and avoid unnecessary computation. Try the paired examples below.

| Symptom | Guide | Example |
|---|---|---|
| A shorter playlist passes an equality check | [Compare full sequences](skills/idr-check-zip-tails/SKILL.md) | `python3 run.py lab tails` |
| A bad import row disappears | [Keep rejected positions](skills/idr-trace-flattened-errors/SKILL.md) | `python3 run.py lab imports` |
| A borrowed string triggers a size constraint | [Relax a generic bound](skills/idr-relax-sized-bound/SKILL.md) | `python3 run.py lab sized` |
| Dependent reads lose the original error | [Chain lookups](skills/idr-chain-dependent-lookups/SKILL.md) | `python3 run.py lab lookup` |
| A cache hit still builds a preview | [Delay fallback work](skills/idr-defer-fallback-work/SKILL.md) | `python3 run.py lab fallback` |

See the Rust documentation for [zip](https://doc.rust-lang.org/std/iter/trait.Iterator.html#method.zip), [Result iteration](https://doc.rust-lang.org/std/result/enum.Result.html#method.into_iter), [Sized](https://doc.rust-lang.org/std/marker/trait.Sized.html), [and_then](https://doc.rust-lang.org/std/option/enum.Option.html#method.and_then) and [unwrap_or_else](https://doc.rust-lang.org/std/option/enum.Option.html#method.unwrap_or_else).

## Run locally

Use Python 3.9+ for the standard-library commands. The examples also need a local Rust compiler with edition 2021 support and `let ... else`. They were checked with rustc 1.93.0. The runner compiles the bundled tests into a temporary directory, runs the selected cases and removes the binary. It does not invoke Cargo, fetch dependencies or execute code from a PDF. If using rustup offline, select an already installed toolchain.

| Goal | Command |
|---|---|
| Browse a chapter or the appendix | `python3 run.py list --chapter 5` or `python3 run.py list --chapter A` |
| Find a compiler error or API | `python3 run.py find E0502` or `python3 run.py find Cow::to_mut` |
| Read a decision, failure case and expected evidence | `python3 run.py show idr-borrow-window` |
| Explore multi-step work | `python3 run.py flows` then `python3 run.py flow snapshots` |
| See procedures related to a reference | `python3 run.py section 9.7` or `python3 run.py page 219` |
| List examples and exercise one | `python3 run.py labs` then `python3 run.py lab cow` |
| Compile and execute the full example suite | `python3 run.py lab all` |
| Check procedure structure and cross-references | `python3 run.py check` |

Search ranks words in names, titles, hints, triggers and procedures. Check the trigger before applying a result. Page lookup uses one-based PDF pages and marks possible continuations.

### Optional private book lookup

The guides work without the book. With your own matching 256-page PDF and a Python environment containing PyMuPDF, try `python3 run.py index "/path/to/book.pdf" Cow`. This checks the section layout, reads the index locally and displays up to six references. An offset-only result needs manual confirmation. No file is uploaded or indexed on disk.

## Install agent skills

Keep this checkout in a stable directory. The installer uses directory symlinks. The default destination is `~/.agents/skills`, which Codex discovers separately from its own skills folder. Use `--root PATH` for another location.

```sh
python3 scripts/install.py
python3 scripts/install.py --check
```

If your agent already has many skills, use `--router-only` for one entry that can reach all 141 procedures. Compare the inventory before and after installing to catch discovery limits. For Claude Code, use `--root "$HOME/.claude/skills"`. To uninstall, run `python3 scripts/install.py --remove` with the same destination. It only removes matching links to this checkout. Occupied names block installation.

In a refreshed agent session, try `$idiomatic-rust review a fallible iterator that silently skips errors` or select a specific guide like `$idr-choose-cow-granularity`. With the optional [use dispatcher](https://github.com/jpoindexter/use-skill), try `$use Avoid copying unedited playlist names in Rust`.

## Contribute

Start with a caller and a reproducible failure. Include the decision, a check that distinguishes the alternatives, a pitfall and the evidence to return. Add an original example or search case when it helps. Regenerate indexes with `python3 scripts/catalog.py`, then run `python3 scripts/check.py --rust`. The basic check also runs without `--rust`. Local PDF owners can add `--pdf PATH`.

Check language-sensitive guidance against the target project's compiler and the Rust references for [unsafe obligations](https://doc.rust-lang.org/reference/unsafe-keyword.html), [Deref](https://doc.rust-lang.org/std/ops/trait.Deref.html), [coroutines](https://doc.rust-lang.org/unstable-book/language-features/coroutines.html) and [toolchain selection](https://rust-lang.github.io/rustup/overrides.html).

This independent learning companion draws on Brenden Matthews, *Idiomatic Rust* (Manning, 2024). The procedures and Rust exercises are original. No affiliation or endorsement is implied. Keep book files, excerpts, scans and extraction output out of contributions.
