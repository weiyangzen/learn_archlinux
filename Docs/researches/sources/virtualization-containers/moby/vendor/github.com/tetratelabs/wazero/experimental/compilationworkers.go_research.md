# Research: sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/experimental/compilationworkers.go

Source group: `group-033991-09f6c88df462`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/experimental/checkpoint.go`
- **Purpose:** Experimental checkpoint/restore API for Wasm execution state, exposed to host functions via `context.Context`.
- **Important symbols/config:**
  - `Snapshot` with `Restore(ret []uint64)` for rewinding execution and setting host return values.
  - `Snapshotter` with `Snapshot() Snapshot`.
  - `WithSnapshotter(ctx)` sets enable flag key; `GetSnapshotter(ctx)` fetches runtime-injected snapshotter.
- **Dependencies:** `context`; internal key package `internal/expctxkeys`.
- **Integration role:** Context-gated capability; runtime/host-call path must both honor keys and inject `Snapshotter`.
- **Risks:**
  - `GetSnapshotter` uses unchecked type assertion and will panic if key missing/wrong type.
  - `Restore` semantics bypass normal host return flow; misuse can corrupt call expectations.
- **Study notes:** Pair this with engine/host-call implementation to see where `SnapshotterKey` is populated and how restore affects stack unwinding.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/experimental/close.go`
- **Purpose:** Pre-close notification hook for module lifecycle cleanup.
- **Important symbols/config:**
  - `CloseNotifier.CloseNotify(ctx, exitCode uint32)`.
  - `CloseNotifyFunc` adapter.
  - `WithCloseNotifier(ctx, notifier)` registers notifier only when non-nil.
- **Dependencies:** `context`; `internal/expctxkeys`.
- **Integration role:** Lets host-side integrations observe module shutdown (including runtime-wide close affecting multiple modules).
- **Risks:**
  - Callback must not panic; comments warn of potential resource leaks.
  - Experimental API explicitly unstable/version-lock prone.
- **Study notes:** Comments outline potential redesign toward host-module state ownership; this file is an interim hook.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/experimental/compilationworkers.go`
- **Purpose:** Context-based control of compilation concurrency.
- **Important symbols/config:**
  - `WithCompilationWorkers(ctx, workers int)`.
  - `GetCompilationWorkers(ctx)` returns `max(workers, 1)`.
- **Dependencies:** `context`; `internal/expctxkeys`; Go built-in `max`.
- **Integration role:** Runtime compilation path can read this knob to tune throughput vs. resource use.
- **Risks:**
  - No upper bound/sanity checks here; bad values rely on downstream handling.
  - Uses built-in `max` (requires modern Go toolchain).
- **Study notes:** Verify where compilation pipeline reads `CompilationWorkers` and whether it caps workers to CPU count.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/experimental/experimental.go`
- **Purpose:** Core experimental introspection types shared by other experimental APIs.
- **Important symbols/config:**
  - `InternalModule` extends `api.Module` with `NumGlobal()` and `Global(i int)`.
  - `ProgramCounter` opaque type.
  - `InternalFunction` with `Definition()` and `SourceOffsetForPC(pc)`.
- **Dependencies:** `github.com/tetratelabs/wazero/api`.
- **Integration role:** Enables deeper tooling (listeners/stack inspection/debug mapping) without changing stable `api` package.
- **Risks:**
  - `InternalModule.Global(i)` documented to panic on OOB.
  - Experimental contract may change/remove.
- **Study notes:** Used directly by `listener.go` stack APIs; treat as internal-facing extension boundary.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/experimental/features.go`
- **Purpose:** Defines experimental core feature flags for Wasm proposals.
- **Important symbols/config:**
  - `CoreFeaturesThreads = api.CoreFeatureSIMD << 1`
  - `CoreFeaturesTailCall = api.CoreFeatureSIMD << 2`
- **Dependencies:** `wazero/api` feature bitmask constants.
- **Integration role:** Feature toggles consumed by module validation/engine config paths.
- **Risks:**
  - Bit-shift coupling to `CoreFeatureSIMD` assumes stable bit layout strategy.
  - Comments include minor typo/mislabel (“CoreFeaturesThreads enables tail call…” likely meant tail-call constant).
- **Study notes:** Validate actual feature-bit registry in `api` to ensure no collisions and correct proposal gating.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/experimental/importresolver.go`
- **Purpose:** Early import resolution hook before default import linking.
- **Important symbols/config:**
  - `ImportResolver func(name string) api.Module` (return `nil` if not found).
  - `WithImportResolver(ctx, resolver)`.
- **Dependencies:** `context`; `wazero/api`; `internal/expctxkeys`.
- **Integration role:** Allows custom module lookup strategy (e.g., alternate registries) during instantiation.
- **Risks:**
  - No nil-guard in `WithImportResolver`; nil resolver can be stored and must be handled downstream.
  - Experimental behavior tied to issue `#2294` and may shift.
- **Study notes:** Check linker/import code path for resolution precedence and fallback behavior.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/experimental/listener.go`
- **Purpose:** Function-call instrumentation framework (before/after/abort), stack inspection, and listener composition helpers.
- **Important symbols/config:**
  - Interfaces: `StackIterator`, `FunctionListenerFactory`, `FunctionListener`.
  - Context registration: `WithFunctionListenerFactory`.
  - Adapters: `FunctionListenerFunc`, `FunctionListenerFactoryFunc`.
  - Composition: `MultiFunctionListenerFactory` with per-listener stack reset behavior.
  - Stack models/utilities: `StackFrame`, `NewStackIterator`, `BenchmarkFunctionListener`.
- **Dependencies:** `context`; `wazero/api`; `internal/expctxkeys`; internal experimental types (`InternalFunction`, `ProgramCounter`).
- **Integration role:** Central observability hook for tracing/profiling/logging around guest/host calls.
- **Risks:**
  - Listener overhead and allocation/copy behavior can affect hot paths.
  - `After` not called on trap/panic; consumers must implement `Abort` correctly.
  - Potential consistency risk: `NewStackIterator` reverses `stack` for `si.stack` but caches `fndef` in original order, which may misalign function definitions vs frames.
- **Study notes:** Validate iterator ordering assumptions in tests; inspect engine paths that invoke `Before/After/Abort` for exact guarantees.

## `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/experimental/memory.go`
- **Purpose:** Pluggable linear-memory allocation/reallocation hooks.
- **Important symbols/config:**
  - `MemoryAllocator.Allocate(cap, max uint64) LinearMemory`.
  - `MemoryAllocatorFunc` adapter.
  - `LinearMemory` with `Reallocate(size) []byte` and `Free()`.
  - `WithMemoryAllocator(ctx, allocator)` (non-nil registration only).
- **Dependencies:** `context`; `internal/expctxkeys`.
- **Integration role:** Allows host/runtime embedding to customize memory backing strategy, including shared-memory constraints.
- **Risks:**
  - Shared memory requires stable backing address across growth; allocator implementations can violate this.
  - `Reallocate` may return nil; module behavior on growth failure is not guaranteed graceful.
- **Study notes:** Cross-check shared-memory runtime checks and where `Free()` is invoked to avoid leaks/double-free patterns.

