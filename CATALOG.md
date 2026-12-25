# Procedure catalog

141 procedures · 126 sections · 22 workflows · 17 Rust examples

Each guide appears under its first reference. See the [section map](SECTIONS.md) for cross-references.

## Workflows

Use `python3 run.py flow NAME` for the expected output of each step.

- **design** [fit-pattern-to-caller](skills/idr-fit-pattern-to-caller/SKILL.md) → [compare-api-tradeoffs](skills/idr-compare-api-tradeoffs/SKILL.md) → [trim-public-abstractions](skills/idr-trim-public-abstractions/SKILL.md) → [prove-antipattern](skills/idr-prove-antipattern/SKILL.md)
- **ownership** [separate-move-and-borrow](skills/idr-separate-move-and-borrow/SKILL.md) → [move-owned-inputs](skills/idr-move-owned-inputs/SKILL.md) → [borrow-input-views](skills/idr-borrow-input-views/SKILL.md) → [borrow-window](skills/idr-borrow-window/SKILL.md) → [clone-audit](skills/idr-clone-audit/SKILL.md)
- **callbacks** [choose-callable-bound](skills/idr-choose-callable-bound/SKILL.md) → [audit-move-capture](skills/idr-audit-move-capture/SKILL.md) → [release-refcell-guards](skills/idr-release-refcell-guards/SKILL.md) → [scope-lock-guards](skills/idr-scope-lock-guards/SKILL.md)
- **iteration** [route-into-iterator](skills/idr-route-into-iterator/SKILL.md) → [implement-iterator-cursor](skills/idr-implement-iterator-cursor/SKILL.md) → [tie-iterator-lifetime](skills/idr-tie-iterator-lifetime/SKILL.md) → [test-iterator-contracts](skills/idr-test-iterator-contracts/SKILL.md) → [check-zip-tails](skills/idr-check-zip-tails/SKILL.md)
- **batch** [drive-lazy-adapters](skills/idr-drive-lazy-adapters/SKILL.md) → [trace-flattened-errors](skills/idr-trace-flattened-errors/SKILL.md) → [propagate-first-failure](skills/idr-propagate-first-failure/SKILL.md) → [retain-batch-failures](skills/idr-retain-batch-failures/SKILL.md) → [preserve-enumeration-origin](skills/idr-preserve-enumeration-origin/SKILL.md)
- **dispatch** [separate-trait-behavior](skills/idr-separate-trait-behavior/SKILL.md) → [scope-trait-bounds](skills/idr-scope-trait-bounds/SKILL.md) → [relax-sized-bound](skills/idr-relax-sized-bound/SKILL.md) → [select-trait-dispatch](skills/idr-select-trait-dispatch/SKILL.md) → [inspect-erased-payload](skills/idr-inspect-erased-payload/SKILL.md)
- **lookup** [model-optional-values](skills/idr-model-optional-values/SKILL.md) → [chain-dependent-lookups](skills/idr-chain-dependent-lookups/SKILL.md) → [bridge-option-result](skills/idr-bridge-option-result/SKILL.md) → [defer-fallback-work](skills/idr-defer-fallback-work/SKILL.md)
- **errors** [model-optional-values](skills/idr-model-optional-values/SKILL.md) → [bridge-option-result](skills/idr-bridge-option-result/SKILL.md) → [choose-error-conversion](skills/idr-choose-error-conversion/SKILL.md) → [preserve-error-causes](skills/idr-preserve-error-causes/SKILL.md) → [unwrap-policy](skills/idr-unwrap-policy/SKILL.md)
- **cleanup** [own-resource-cleanup](skills/idr-own-resource-cleanup/SKILL.md) → [trace-moved-drop](skills/idr-trace-moved-drop/SKILL.md) → [scope-lock-guards](skills/idr-scope-lock-guards/SKILL.md) → [weak-backedge](skills/idr-weak-backedge/SKILL.md)
- **builder** [port-default-arguments](skills/idr-port-default-arguments/SKILL.md) → [validate-builder](skills/idr-validate-builder/SKILL.md) → [chain-builder-updates](skills/idr-chain-builder-updates/SKILL.md) → [share-builder-contract](skills/idr-share-builder-contract/SKILL.md)
- **events** [define-observer-events](skills/idr-define-observer-events/SKILL.md) → [release-weak-observers](skills/idr-release-weak-observers/SKILL.md) → [release-refcell-guards](skills/idr-release-refcell-guards/SKILL.md) → [handle-command-failure](skills/idr-handle-command-failure/SKILL.md)
- **deck** [queue-deferred-commands](skills/idr-queue-deferred-commands/SKILL.md) → [reject-stale-commands](skills/idr-reject-stale-commands/SKILL.md) → [enforce-typestate-edges](skills/idr-enforce-typestate-edges/SKILL.md) → [recover-transition-input](skills/idr-recover-transition-input/SKILL.md) → [restore-typed-state](skills/idr-restore-typed-state/SKILL.md)
- **units** [separate-domain-values](skills/idr-separate-domain-values/SKILL.md) → [tag-domain-values](skills/idr-tag-domain-values/SKILL.md) → [encode-array-width](skills/idr-encode-array-width/SKILL.md) → [check-dynamic-width](skills/idr-check-dynamic-width/SKILL.md) → [check-unit-conversions](skills/idr-check-unit-conversions/SKILL.md)
- **api** [bound-crate-responsibility](skills/idr-bound-crate-responsibility/SKILL.md) → [protect-private-fields](skills/idr-protect-private-fields/SKILL.md) → [accept-standard-inputs](skills/idr-accept-standard-inputs/SKILL.md) → [review-public-names](skills/idr-review-public-names/SKILL.md) → [test-public-reachability](skills/idr-test-public-reachability/SKILL.md) → [check-downstream-compatibility](skills/idr-check-downstream-compatibility/SKILL.md)
- **docs** [mirror-standard-conventions](skills/idr-mirror-standard-conventions/SKILL.md) → [exercise-rustdoc-examples](skills/idr-exercise-rustdoc-examples/SKILL.md) → [test-iterator-contracts](skills/idr-test-iterator-contracts/SKILL.md) → [format-logical-debug](skills/idr-format-logical-debug/SKILL.md)
- **traits** [wrap-foreign-trait](skills/idr-wrap-foreign-trait/SKILL.md) → [add-extension-method](skills/idr-add-extension-method/SKILL.md) → [bound-blanket-impl](skills/idr-bound-blanket-impl/SKILL.md) → [audit-deref-surface](skills/idr-audit-deref-surface/SKILL.md) → [explicit-delegation](skills/idr-explicit-delegation/SKILL.md)
- **macros** [limit-macro-expansion](skills/idr-limit-macro-expansion/SKILL.md) → [match-macro-fragments](skills/idr-match-macro-fragments/SKILL.md) → [bound-macro-grammar](skills/idr-bound-macro-grammar/SKILL.md) → [select-proc-macro-form](skills/idr-select-proc-macro-form/SKILL.md) → [preserve-derive-generics](skills/idr-preserve-derive-generics/SKILL.md) → [test-macro-diagnostics](skills/idr-test-macro-diagnostics/SKILL.md)
- **state** [isolate-library-context](skills/idr-isolate-library-context/SKILL.md) → [isolate-global](skills/idr-isolate-global/SKILL.md) → [select-static-storage](skills/idr-select-static-storage/SKILL.md) → [cache-per-owner](skills/idr-cache-per-owner/SKILL.md) → [choose-interior-cell](skills/idr-choose-interior-cell/SKILL.md)
- **snapshots** [audit-shared-mutation](skills/idr-audit-shared-mutation/SKILL.md) → [defer-cow-write](skills/idr-defer-cow-write/SKILL.md) → [choose-cow-granularity](skills/idr-choose-cow-granularity/SKILL.md) → [measure-snapshot-cost](skills/idr-measure-snapshot-cost/SKILL.md) → [evaluate-persistent-collections](skills/idr-evaluate-persistent-collections/SKILL.md)
- **playlist** [collection-workload](skills/idr-collection-workload/SKILL.md) → [vec-removal](skills/idr-vec-removal/SKILL.md) → [support-empty-collections](skills/idr-support-empty-collections/SKILL.md) → [specify-collection-clones](skills/idr-specify-collection-clones/SKILL.md) → [pointer-budget](skills/idr-pointer-budget/SKILL.md)
- **ffi** [safe-alternative](skills/idr-safe-alternative/SKILL.md) → [unsafe-scope](skills/idr-unsafe-scope/SKILL.md) → [unsafe-trait-duty](skills/idr-unsafe-trait-duty/SKILL.md) → [ffi-owner](skills/idr-ffi-owner/SKILL.md) → [own-resource-cleanup](skills/idr-own-resource-cleanup/SKILL.md)
- **build** [toolchain-preflight](skills/idr-toolchain-preflight/SKILL.md) → [toolchain-scope](skills/idr-toolchain-scope/SKILL.md) → [component-drift](skills/idr-component-drift/SKILL.md) → [trace-example-build](skills/idr-trace-example-build/SKILL.md) → [align-rust-checks](skills/idr-align-rust-checks/SKILL.md)

## Compiled examples

Use `python3 run.py lab NAME`.

- `tails` — [Catch unequal tails in paired iterator checks](skills/idr-check-zip-tails/SKILL.md)
- `imports` — [Find errors lost while flattening results](skills/idr-trace-flattened-errors/SKILL.md)
- `sized` — [Accept unsized inputs through borrowed generic parameters](skills/idr-relax-sized-bound/SKILL.md)
- `lookup` — [Chain dependent lookups without losing failure information](skills/idr-chain-dependent-lookups/SKILL.md)
- `fallback` — [Defer expensive fallback work until a value is missing](skills/idr-defer-fallback-work/SKILL.md)
- `units` — [Make unit conversion loss explicit](skills/idr-check-unit-conversions/SKILL.md)
- `ownership` — [Choose an iteration mode from the caller's ownership needs](skills/idr-route-into-iterator/SKILL.md)
- `cow` — [Delay Cow allocation until the first necessary edit](skills/idr-defer-cow-write/SKILL.md)
- `snapshots` — [Measure the cost of retaining snapshots](skills/idr-measure-snapshot-cost/SKILL.md)
- `errors` — [Preserve the difference between missing and malformed input](skills/idr-bridge-option-result/SKILL.md)
- `cleanup` — [Tie resource release to ownership](skills/idr-own-resource-cleanup/SKILL.md)
- `observer` — [Let expired subscribers disappear](skills/idr-release-weak-observers/SKILL.md)
- `commands` — [Reject queued commands after receiver replacement](skills/idr-reject-stale-commands/SKILL.md)
- `ordering` — [Choose order-preserving or unordered removal](skills/idr-vec-removal/SKILL.md)
- `states` — [Enforce legal transitions with consuming methods](skills/idr-enforce-typestate-edges/SKILL.md)
- `dispatch` — [Choose static or dynamic dispatch for a collection](skills/idr-select-trait-dispatch/SKILL.md)
- `iterator_errors` — [Flatten early returns with the question mark operator](skills/idr-propagate-first-failure/SKILL.md)

## 1 · Choosing a pattern

- [Choose a pattern from real call sites](skills/idr-fit-pattern-to-caller/SKILL.md) · `idr-fit-pattern-to-caller`
- [Identify the failing stage of a sample build](skills/idr-trace-example-build/SKILL.md) · `idr-trace-example-build`

## 2 · Generic types and trait contracts

- [Check derived implementations against domain rules](skills/idr-audit-derived-semantics/SKILL.md) · `idr-audit-derived-semantics`
- [Give recursive data a finite layout](skills/idr-bound-recursive-layout/SKILL.md) · `idr-bound-recursive-layout`
- [Choose between an associated function and an instance method](skills/idr-choose-trait-receiver/SKILL.md) · `idr-choose-trait-receiver`
- [Extract a shared algorithm over different payload types](skills/idr-factor-generic-payload/SKILL.md) · `idr-factor-generic-payload`
- [Downcast an erased payload without consuming it](skills/idr-inspect-erased-payload/SKILL.md) · `idr-inspect-erased-payload`
- [Decide which invariant belongs in the type system](skills/idr-limit-type-computation/SKILL.md) · `idr-limit-type-computation`
- [Replace a missing-value sentinel with Option](skills/idr-model-optional-values/SKILL.md) · `idr-model-optional-values`
- [Check the order of types in a foreign trait implementation](skills/idr-order-foreign-trait-parameters/SKILL.md) · `idr-order-foreign-trait-parameters`
- [Accept unsized inputs through borrowed generic parameters](skills/idr-relax-sized-bound/SKILL.md) · `idr-relax-sized-bound`
- [Resolve an ambiguous generic expression](skills/idr-resolve-type-inference/SKILL.md) · `idr-resolve-type-inference`
- [Reuse a trait before adding a competing interface](skills/idr-reuse-trait-contract/SKILL.md) · `idr-reuse-trait-contract`
- [Place trait bounds on the operation that needs them](skills/idr-scope-trait-bounds/SKILL.md) · `idr-scope-trait-bounds`
- [Choose static or dynamic dispatch for a collection](skills/idr-select-trait-dispatch/SKILL.md) · `idr-select-trait-dispatch`
- [Extract shared behavior from unrelated representations](skills/idr-separate-trait-behavior/SKILL.md) · `idr-separate-trait-behavior`
- [Expose methods only on the appropriate marker type](skills/idr-specialize-marker-methods/SKILL.md) · `idr-specialize-marker-methods`
- [Tie a borrowed iterator's items to their actual owner](skills/idr-tie-iterator-lifetime/SKILL.md) · `idr-tie-iterator-lifetime`

## 3 · Branches, closures and iteration

- [Accept caller-supplied logic with a closure](skills/idr-accept-capturing-policies/SKILL.md) · `idr-accept-capturing-policies`
- [Distinguish capturing by value from consuming a capture](skills/idr-audit-move-capture/SKILL.md) · `idr-audit-move-capture`
- [Destructure only the fields a branch needs](skills/idr-borrow-pattern-fields/SKILL.md) · `idr-borrow-pattern-fields`
- [Preserve the difference between missing and malformed input](skills/idr-bridge-option-result/SKILL.md) · `idr-bridge-option-result`
- [Set the weakest callable bound the caller needs](skills/idr-choose-callable-bound/SKILL.md) · `idr-choose-callable-bound`
- [Choose between From and map_err at a question mark site](skills/idr-choose-error-conversion/SKILL.md) · `idr-choose-error-conversion`
- [Choose a loop or adapter by its stopping rule](skills/idr-choose-loop-exit/SKILL.md) · `idr-choose-loop-exit`
- [Choose the consumer of a lazy iterator](skills/idr-drive-lazy-adapters/SKILL.md) · `idr-drive-lazy-adapters`
- [Use a guard for conditions that depend on matched data](skills/idr-guard-match-cases/SKILL.md) · `idr-guard-match-cases`
- [Keep shared ownership failures distinct from iterator exhaustion](skills/idr-handle-shared-extraction/SKILL.md) · `idr-handle-shared-extraction`
- [Keep traversal state in a separate iterator](skills/idr-implement-iterator-cursor/SKILL.md) · `idr-implement-iterator-cursor`
- [Make a branching decision exhaustive](skills/idr-match-closed-variants/SKILL.md) · `idr-match-closed-variants`
- [Order literals, alternatives and ranges by priority](skills/idr-order-match-ranges/SKILL.md) · `idr-order-match-ranges`
- [Keep source positions stable through filtering and reversal](skills/idr-preserve-enumeration-origin/SKILL.md) · `idr-preserve-enumeration-origin`
- [Flatten early returns with the question mark operator](skills/idr-propagate-first-failure/SKILL.md) · `idr-propagate-first-failure`
- [Yield mutable items from disjoint storage](skills/idr-prove-disjoint-iteration/SKILL.md) · `idr-prove-disjoint-iteration`
- [Choose an error policy for an iterator of results](skills/idr-retain-batch-failures/SKILL.md) · `idr-retain-batch-failures`
- [Choose an iteration mode from the caller's ownership needs](skills/idr-route-into-iterator/SKILL.md) · `idr-route-into-iterator`
- [Limit runtime borrows during shared traversal](skills/idr-scope-refcell-borrows/SKILL.md) · `idr-scope-refcell-borrows`
- [Define what an empty reduction means](skills/idr-select-iterator-aggregate/SKILL.md) · `idr-select-iterator-aggregate`
- [Find errors lost while flattening results](skills/idr-trace-flattened-errors/SKILL.md) · `idr-trace-flattened-errors`

## 4 · Resource and API boundaries

- [Borrow only the view a function needs](skills/idr-borrow-input-views/SKILL.md) · `idr-borrow-input-views`
- [Cache a derived value on a single-threaded owner](skills/idr-cache-per-owner/SKILL.md) · `idr-cache-per-owner`
- [Choose a receiver from the caller's next action](skills/idr-choose-method-receiver/SKILL.md) · `idr-choose-method-receiver`
- [Select a compatible lazy initializer](skills/idr-compare-lazy-initializers/SKILL.md) · `idr-compare-lazy-initializers`
- [Make constructors establish valid state](skills/idr-construct-valid-values/SKILL.md) · `idr-construct-valid-values`
- [Move inputs into their destination](skills/idr-move-owned-inputs/SKILL.md) · `idr-move-owned-inputs`
- [Tie resource release to ownership](skills/idr-own-resource-cleanup/SKILL.md) · `idr-own-resource-cleanup`
- [Preserve actionable causes through error conversion](skills/idr-preserve-error-causes/SKILL.md) · `idr-preserve-error-causes`
- [Protect invariants behind narrow accessors](skills/idr-protect-private-fields/SKILL.md) · `idr-protect-private-fields`
- [Return a displaced field without cloning](skills/idr-replace-owned-field/SKILL.md) · `idr-replace-owned-field`
- [Release a lock before calling external code](skills/idr-scope-lock-guards/SKILL.md) · `idr-scope-lock-guards`
- [Choose storage by scope and initialization time](skills/idr-select-static-storage/SKILL.md) · `idr-select-static-storage`
- [Trace destruction after moving a value](skills/idr-trace-moved-drop/SKILL.md) · `idr-trace-moved-drop`
- [Reject invalid input before arithmetic](skills/idr-validate-before-arithmetic/SKILL.md) · `idr-validate-before-arithmetic`
- [Wait for a condition under its mutex](skills/idr-wait-on-predicate/SKILL.md) · `idr-wait-on-predicate`

## 5 · Reusable design patterns

- [Define a small macro language](skills/idr-bound-macro-grammar/SKILL.md) · `idr-bound-macro-grammar`
- [Keep earlier settings through fluent updates](skills/idr-chain-builder-updates/SKILL.md) · `idr-chain-builder-updates`
- [Make unit conversion loss explicit](skills/idr-check-unit-conversions/SKILL.md) · `idr-check-unit-conversions`
- [Separate event publication from subscriber behavior](skills/idr-define-observer-events/SKILL.md) · `idr-define-observer-events`
- [Resolve conflicting trait method names](skills/idr-disambiguate-trait-methods/SKILL.md) · `idr-disambiguate-trait-methods`
- [Generate consistent builder setters](skills/idr-generate-builder-setters/SKILL.md) · `idr-generate-builder-setters`
- [Generate uniform implementations from one declaration](skills/idr-generate-repeated-impls/SKILL.md) · `idr-generate-repeated-impls`
- [Specify how a command queue handles partial failure](skills/idr-handle-command-failure/SKILL.md) · `idr-handle-command-failure`
- [Keep variadic expansion predictable](skills/idr-limit-macro-expansion/SKILL.md) · `idr-limit-macro-expansion`
- [Match a declarative macro's input precisely](skills/idr-match-macro-fragments/SKILL.md) · `idr-match-macro-fragments`
- [Replace overloaded calls with explicit defaults](skills/idr-port-default-arguments/SKILL.md) · `idr-port-default-arguments`
- [Separate a queued operation from its execution](skills/idr-queue-deferred-commands/SKILL.md) · `idr-queue-deferred-commands`
- [Reject queued commands after receiver replacement](skills/idr-reject-stale-commands/SKILL.md) · `idr-reject-stale-commands`
- [Let expired subscribers disappear](skills/idr-release-weak-observers/SKILL.md) · `idr-release-weak-observers`
- [Distinguish incompatible values with newtypes](skills/idr-separate-domain-values/SKILL.md) · `idr-separate-domain-values`
- [Share construction behavior across builders](skills/idr-share-builder-contract/SKILL.md) · `idr-share-builder-contract`
- [Validate a builder at the point of construction](skills/idr-validate-builder/SKILL.md) · `idr-validate-builder`

## 6 · Public crate design

- [Accept interoperable collection inputs](skills/idr-accept-standard-inputs/SKILL.md) · `idr-accept-standard-inputs`
- [Align formatting and lint checks across environments](skills/idr-align-rust-checks/SKILL.md) · `idr-align-rust-checks`
- [Limit a crate to a testable responsibility](skills/idr-bound-crate-responsibility/SKILL.md) · `idr-bound-crate-responsibility`
- [Test compatibility against an existing consumer](skills/idr-check-downstream-compatibility/SKILL.md) · `idr-check-downstream-compatibility`
- [Catch unequal tails in paired iterator checks](skills/idr-check-zip-tails/SKILL.md) · `idr-check-zip-tails`
- [Evaluate an API choice with real call sites](skills/idr-compare-api-tradeoffs/SKILL.md) · `idr-compare-api-tradeoffs`
- [Turn public documentation into executable examples](skills/idr-exercise-rustdoc-examples/SKILL.md) · `idr-exercise-rustdoc-examples`
- [Show logical contents in Debug output](skills/idr-format-logical-debug/SKILL.md) · `idr-format-logical-debug`
- [Put mutable library state in an explicit context](skills/idr-isolate-library-context/SKILL.md) · `idr-isolate-library-context`
- [Match familiar standard library semantics](skills/idr-mirror-standard-conventions/SKILL.md) · `idr-mirror-standard-conventions`
- [Review public names from the caller's perspective](skills/idr-review-public-names/SKILL.md) · `idr-review-public-names`
- [Define what a collection clone shares](skills/idr-specify-collection-clones/SKILL.md) · `idr-specify-collection-clones`
- [Represent a collection's empty state explicitly](skills/idr-support-empty-collections/SKILL.md) · `idr-support-empty-collections`
- [Test all supported iteration modes](skills/idr-test-iterator-contracts/SKILL.md) · `idr-test-iterator-contracts`
- [Exercise the library from an external test](skills/idr-test-public-reachability/SKILL.md) · `idr-test-public-reachability`
- [Remove unneeded layers from a proposed API](skills/idr-trim-public-abstractions/SKILL.md) · `idr-trim-public-abstractions`

## 7 · Specialized traits and type constraints

- [Make a new method opt in through a local trait](skills/idr-add-extension-method/SKILL.md) · `idr-add-extension-method`
- [Choose which wrapper operations to expose](skills/idr-audit-deref-surface/SKILL.md) · `idr-audit-deref-surface`
- [Expose a borrowed view of a private record](skills/idr-borrow-private-record/SKILL.md) · `idr-borrow-private-record`
- [Check blanket implementations for overlap](skills/idr-bound-blanket-impl/SKILL.md) · `idr-bound-blanket-impl`
- [Name a recurring set of trait requirements](skills/idr-bundle-supertraits/SKILL.md) · `idr-bundle-supertraits`
- [Convert dynamic input to a fixed array without panicking](skills/idr-check-dynamic-width/SKILL.md) · `idr-check-dynamic-width`
- [Define identity for borrowed views](skills/idr-define-view-equality/SKILL.md) · `idr-define-view-equality`
- [Encode a fixed dimension with const generics](skills/idr-encode-array-width/SKILL.md) · `idr-encode-array-width`
- [Extend iterators by capability](skills/idr-extend-iterator-capability/SKILL.md) · `idr-extend-iterator-capability`
- [Constrain edits through an exclusive borrowed view](skills/idr-lend-exclusive-view/SKILL.md) · `idr-lend-exclusive-view`
- [Restrict a generic operation with a marker trait](skills/idr-mark-eligible-types/SKILL.md) · `idr-mark-eligible-types`
- [Keep domain units distinct with type tags](skills/idr-tag-domain-values/SKILL.md) · `idr-tag-domain-values`
- [Adapt a foreign type to a foreign trait](skills/idr-wrap-foreign-trait/SKILL.md) · `idr-wrap-foreign-trait`

## 8 · Transitions and generated APIs

- [Select a minimal crate prelude](skills/idr-curate-crate-prelude/SKILL.md) · `idr-curate-crate-prelude`
- [Drive a coroutine through yield and completion](skills/idr-drive-pinned-coroutine/SKILL.md) · `idr-drive-pinned-coroutine`
- [Enforce legal transitions with consuming methods](skills/idr-enforce-typestate-edges/SKILL.md) · `idr-enforce-typestate-edges`
- [Preserve coroutine termination in an iterator](skills/idr-fuse-coroutine-iterator/SKILL.md) · `idr-fuse-coroutine-iterator`
- [Carry generic parameters through a derive macro](skills/idr-preserve-derive-generics/SKILL.md) · `idr-preserve-derive-generics`
- [Preserve work after a failed state transition](skills/idr-recover-transition-input/SKILL.md) · `idr-recover-transition-input`
- [Recover a typed workflow from runtime data](skills/idr-restore-typed-state/SKILL.md) · `idr-restore-typed-state`
- [Choose a procedural macro form by expansion site](skills/idr-select-proc-macro-form/SKILL.md) · `idr-select-proc-macro-form`
- [Test macro diagnostics in the caller's scope](skills/idr-test-macro-diagnostics/SKILL.md) · `idr-test-macro-diagnostics`

## 9 · State, borrowing and snapshots

- [Trace hidden writes through shared references](skills/idr-audit-shared-mutation/SKILL.md) · `idr-audit-shared-mutation`
- [Build independent revisions with an im vector](skills/idr-branch-im-vector/SKILL.md) · `idr-branch-im-vector`
- [Choose the unit of clone-on-write storage](skills/idr-choose-cow-granularity/SKILL.md) · `idr-choose-cow-granularity`
- [Choose a cell for the permitted write pattern](skills/idr-choose-interior-cell/SKILL.md) · `idr-choose-interior-cell`
- [Delay Cow allocation until the first necessary edit](skills/idr-defer-cow-write/SKILL.md) · `idr-defer-cow-write`
- [Compare persistent collections under branching history](skills/idr-evaluate-persistent-collections/SKILL.md) · `idr-evaluate-persistent-collections`
- [End local mutation after construction](skills/idr-freeze-local-binding/SKILL.md) · `idr-freeze-local-binding`
- [Separate deterministic calculations from effects](skills/idr-isolate-pure-update/SKILL.md) · `idr-isolate-pure-update`
- [Measure the cost of retaining snapshots](skills/idr-measure-snapshot-cost/SKILL.md) · `idr-measure-snapshot-cost`
- [Materialize a borrowed value only when storage requires ownership](skills/idr-own-borrowed-output/SKILL.md) · `idr-own-borrowed-output`
- [Release RefCell guards before reentrant calls](skills/idr-release-refcell-guards/SKILL.md) · `idr-release-refcell-guards`
- [Retain each new rpds collection returned by an update](skills/idr-retain-rpds-results/SKILL.md) · `idr-retain-rpds-results`
- [Distinguish ownership transfer from mutable borrowing](skills/idr-separate-move-and-borrow/SKILL.md) · `idr-separate-move-and-borrow`

## 10 · Reviewing tradeoffs

- [Shorten a borrow instead of duplicating a collection](skills/idr-borrow-window/SKILL.md) · `idr-borrow-window`
- [Chain dependent lookups without losing failure information](skills/idr-chain-dependent-lookups/SKILL.md) · `idr-chain-dependent-lookups`
- [Trace who needs a second owner](skills/idr-clone-audit/SKILL.md) · `idr-clone-audit`
- [Choose a collection from an operation trace](skills/idr-collection-workload/SKILL.md) · `idr-collection-workload`
- [Defer expensive fallback work until a value is missing](skills/idr-defer-fallback-work/SKILL.md) · `idr-defer-fallback-work`
- [Replace inheritance-like Deref with an explicit interface](skills/idr-explicit-delegation/SKILL.md) · `idr-explicit-delegation`
- [Define a foreign handle lifetime](skills/idr-ffi-owner/SKILL.md) · `idr-ffi-owner`
- [Migrate a singleton without splitting state](skills/idr-isolate-global/SKILL.md) · `idr-isolate-global`
- [Remove redundant smart-pointer layers](skills/idr-pointer-budget/SKILL.md) · `idr-pointer-budget`
- [Test an alleged antipattern against its actual cost](skills/idr-prove-antipattern/SKILL.md) · `idr-prove-antipattern`
- [Compare a proposed unsafe optimization with a safe baseline](skills/idr-safe-alternative/SKILL.md) · `idr-safe-alternative`
- [Make unsafe obligations local](skills/idr-unsafe-scope/SKILL.md) · `idr-unsafe-scope`
- [Separate trait implementer and method caller contracts](skills/idr-unsafe-trait-duty/SKILL.md) · `idr-unsafe-trait-duty`
- [Replace a reachable panic with a domain outcome](skills/idr-unwrap-policy/SKILL.md) · `idr-unwrap-policy`
- [Choose order-preserving or unordered removal](skills/idr-vec-removal/SKILL.md) · `idr-vec-removal`
- [Break a shared ownership cycle](skills/idr-weak-backedge/SKILL.md) · `idr-weak-backedge`

## A · Toolchain checks

- [Diagnose a missing Rust component](skills/idr-component-drift/SKILL.md) · `idr-component-drift`
- [Identify the Rust toolchain for a checkout](skills/idr-toolchain-preflight/SKILL.md) · `idr-toolchain-preflight`
- [Select a Rust channel without changing global defaults](skills/idr-toolchain-scope/SKILL.md) · `idr-toolchain-scope`
