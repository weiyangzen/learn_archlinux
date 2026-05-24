# Research: sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/experimental/compilationworkers.go

Source group: `group-028986-afd43e2ddbee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/experimental/checkpoint.go`
- **Purpose**: Defines experimental snapshot/restore hooks for Wasm execution state, enabled via `context.Context`.
- **Important symbols/config**:
  - `Snapshot` with `Restore(ret []uint64)` for host-driven state rewind + synthetic return values.
  - `Snapshotter` with `Snapshot() Snapshot`.
  - `WithSnapshotter(ctx)` sets `expctxkeys.EnableSnapshotterKey{}`.
  - `GetSnapshotter(ctx)` fetches `expctxkeys.SnapshotterKey{}` and type-asserts to `Snapshotter`.
- **Dependencies**: `context`, internal key package `internal/expctxkeys`.
- **Integration role**: Host functions can opt-in per invocation context and then capture/restore VM state.
- **Risks**:
  - `GetSnapshotter` uses unchecked type assertion; missing key/payload panics.
  - Restore semantics bypass normal host return path; misuse can corrupt control flow expectations.
- **Study notes**: Track where `SnapshotterKey` is injected internally; this file only enables/reads context flags.

## `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/experimental/close.go`
- **Purpose**: Adds pre-close module lifecycle notification API.
- **Important symbols/config**:
  - `CloseNotifier` interface: `CloseNotify(ctx, exitCode uint32)`.
  - `CloseNotifyFunc` adapter.
  - `WithCloseNotifier(ctx, notifier)` stores notifier under `expctxkeys.CloseNotifierKey{}` if non-nil.
- **Dependencies**: `context`, `internal/expctxkeys`.
- **Integration role**: Runtime/module close paths can invoke notifier for cleanup/telemetry before unconditional close.
- **Risks**:
  - Contract warns against panic in notifier (resource leak risk).
  - Experimental design notes indicate likely API churn/version lock risk.
- **Study notes**: Large comment block is design direction evidence (possible future host-state keyed cleanup model).

## `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/experimental/compilationworkers.go`
- **Purpose**: Context-based tuning knob for compilation parallelism.
- **Important symbols/config**:
  - `WithCompilationWorkers(ctx, workers int)` sets `expctxkeys.CompilationWorkers{}`.
  - `GetCompilationWorkers(ctx)` returns stored value, clamped to minimum `1` via `max(workers, 1)`.
- **Dependencies**: `context`, `internal/expctxkeys`.
- **Integration role**: Compiler/engine can read desired worker count from context at compile/instantiate time.
- **Risks**:
  - Negative/zero inputs are silently normalized to `1`; callers may think custom value applied.
- **Study notes**: No upper bound enforcement here; any cap must exist in consumer code.

## `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/experimental/experimental.go`
- **Purpose**: Core experimental introspection types for modules/functions/PC mapping.
- **Important symbols/config**:
  - `InternalModule` extends `api.Module` with `NumGlobal()` and `Global(i)`.
  - `ProgramCounter` opaque type alias (`uint64`).
  - `InternalFunction` exposes `Definition()` and `SourceOffsetForPC(pc)`.
- **Dependencies**: `github.com/tetratelabs/wazero/api`.
- **Integration role**: Foundation used by listener/stack APIs for profiling, tracing, and source mapping.
- **Risks**:
  - `Global(i)` panics out-of-bounds by contract.
  - Entire package explicitly unstable/subject to deletion.
- **Study notes**: This file is mostly type contracts; behavior is implemented elsewhere.

## `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/experimental/features.go`
- **Purpose**: Declares experimental core feature bit flags for threads and tail-call proposals.
- **Important symbols/config**:
  - `CoreFeaturesThreads = api.CoreFeatureSIMD << 1`
  - `CoreFeaturesTailCall = api.CoreFeatureSIMD << 2`
- **Dependencies**: `wazero/api` feature constants.
- **Integration role**: Lets callers enable proposal flags in feature sets beyond stable defaults.
- **Risks**:
  - Bit derivation depends on `CoreFeatureSIMD` position stability.
  - Comment notes heavy memory implications for threads on non-`mmap` systems.
  - Minor doc typo (“theroetical”).
- **Study notes**: Constants are additive flags; check where feature masks are validated/combined.

## `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/experimental/importresolver.go`
- **Purpose**: Adds pre-resolution import hook for module linking.
- **Important symbols/config**:
  - `ImportResolver func(name string) api.Module` (returns `nil` if not found).
  - `WithImportResolver(ctx, resolver)` stores resolver under `expctxkeys.ImportResolverKey{}`.
- **Dependencies**: `context`, `wazero/api`, `internal/expctxkeys`.
- **Integration role**: Resolver can intercept/override default import lookup pipeline.
- **Risks**:
  - No nil-check in setter; consumers must handle absent/invalid value safely.
  - Ambiguity in resolver behavior order if multiple mechanisms exist.
- **Study notes**: Comment references issue `2294`, useful for intent/history.

## `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/experimental/listener.go`
- **Purpose**: Full function-call instrumentation framework (before/after/abort), stack iteration utilities, multi-listener composition, and benchmark helper.
- **Important symbols/config**:
  - Interfaces: `StackIterator`, `FunctionListenerFactory`, `FunctionListener`.
  - Context registration: `WithFunctionListenerFactory`.
  - Adapters: `FunctionListenerFunc`, `FunctionListenerFactoryFunc`.
  - Composition: `MultiFunctionListenerFactory`, `multiFunctionListener`.
  - Stack models: `StackFrame`, `NewStackIterator`, `stackFrameIterator`, reusable `stackIterator`.
  - Perf helper: `BenchmarkFunctionListener`.
- **Dependencies**: `context`, `wazero/api`, `internal/expctxkeys`, plus `InternalFunction`/`ProgramCounter` types from same package.
- **Integration role**: Enables tracing/profiling/logging hooks during Wasm and host function execution, with optional composed listeners and call-stack inspection.
- **Risks**:
  - Listener implementations must respect re-used iterator semantics (`Before` gets reusable iterator).
  - `After` not called on panic/trap; logic relying on balanced entry/exit must also handle `Abort`.
  - Multi-listener wrapper snapshots base iterator lazily; incorrect downstream assumptions about iterator state can cause subtle bugs.
  - `BenchmarkFunctionListener` panics on empty stack.
- **Study notes**:
  - `stackIterator.Next` materializes base stack once, then replays for each listener.
  - `NewStackIterator` reverses input order so API iteration starts at top frame.
  - TODO notes missing direct Abort-path engine tests.

## `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/experimental/memory.go`
- **Purpose**: Experimental pluggable linear-memory allocator for Wasm modules.
- **Important symbols/config**:
  - `MemoryAllocator` with `Allocate(cap, max uint64) LinearMemory`.
  - `MemoryAllocatorFunc` adapter.
  - `LinearMemory` interface: `Reallocate(size uint64) []byte`, `Free()`.
  - `WithMemoryAllocator(ctx, allocator)` stores allocator in context when non-nil.
- **Dependencies**: `context`, `internal/expctxkeys`.
- **Integration role**: Lets embedders control backing memory strategy (allocation, growth, free), including shared-memory constraints.
- **Risks**:
  - Shared-memory requirement: backing slice address must remain stable across growth.
  - `Reallocate` may return `nil`; module behavior may degrade/fail depending on caller handling.
  - Lifetime bugs possible if `Free` called too early or omitted.
- **Study notes**: Contract is intentionally low-level; safety/perf properties depend entirely on allocator implementation.

