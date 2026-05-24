# Research: sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/wazevoapi/perfmap_disabled.go

Source group: `group-029001-d4cb2a790d8d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `debug_options.go`
- **Purpose:** Central toggle/control surface for Wazevo debugging, validation, stack-guard checks, and deterministic-compilation verification.
- **Important symbols/config:** `FrontEndLoggingEnabled`, `SSALoggingEnabled`, print flags, `SSAValidationEnabled`, `StackGuardCheckEnabled`, `DeterministicCompilationVerifierEnabled`, `NeedFunctionNameInContext`; context helpers `SetCurrentFunctionName`, `GetCurrentFunctionIndex`, verifier APIs.
- **Dependencies:** `context`, `sync.Map`, `math/rand`, `time`, `os`, `fmt`, `encoding/hex`.
- **Integration role:** Shared by compiler pipeline stages; gates expensive diagnostics and carries per-function/per-module verifier state through `context.Context`.
- **Risks:** Several `ctx.Value(...).(*type)` assertions can panic if context isn’t prepared; verifier mismatch hard-exits via `os.Exit(1)`; deterministic verifier uses time-seeded RNG (intended for shuffle diversity, not reproducibility); guard-page size constant (`8096`) is easy to desync with real runtime assumptions; disassemblable hex mode explicitly mutates code output and must not execute.
- **Study notes:** Trace all call sites that require `NeedFunctionNameInContext`; confirm deterministic verifier lifecycle per module and concurrency expectations around `verifierState`.

### `exitcode.go`
- **Purpose:** Defines execution exit reasons from JITted code and encodes callable Go function indices into high bits.
- **Important symbols/config:** `type ExitCode uint32`, enum values (`ExitCodeGrowStack`, `ExitCodeCallGoFunction`, etc.), `ExitCodeMask = 0xff`, index pack/unpack helpers.
- **Dependencies:** None beyond language/runtime.
- **Integration role:** Contract between generated machine code, trampolines, and Go-side dispatch/error handling.
- **Risks:** `String()` panics on unhandled values (`panic("TODO")`); adding new exit codes requires synchronized string handling; index encoding (`index<<8`) has no bounds validation.
- **Study notes:** Verify all places mask low 8 bits before switch/dispatch and that listener/non-listener variants are handled consistently.

### `offsetdata.go`
- **Purpose:** Defines ABI-critical memory layout offsets for Wazevo runtime structs and module-context opaque blob construction.
- **Important symbols/config:** `FunctionInstance*` offsets, `ExecutionContextOffset*` constants, `ModuleContextOffsetData`, `Offset` type + converters, `NewModuleContextOffsetData`, `align8/align16`.
- **Dependencies:** `internal/wasm` module metadata.
- **Integration role:** Used by codegen/backend to emit correct loads/stores into runtime contexts and module-scoped data.
- **Risks:** Hard-coded offsets must exactly match real struct layouts; sentinel `-1` offsets require careful caller checks; alignment assumptions (8/16) are architecture/ABI sensitive; any drift causes memory corruption or wrong code behavior.
- **Study notes:** Cross-check constants against actual `wazevo` struct definitions and architecture-specific lowering logic.

### `perfmap.go`
- **Purpose:** Optional perf-map writer for symbolizing JIT code in Linux perf (`/tmp/perf-<pid>.map`).
- **Important symbols/config:** global `PerfMap`, `Perfmap` struct (`entries`, `fh`, lock), `AddModuleEntry`, `Flush`, `AddEntry`.
- **Dependencies:** `os`, `fmt`, `strconv`, `sync`.
- **Integration role:** Compiler/runtime can batch per-module symbol entries then flush with resolved base addresses.
- **Risks:** `init`/write failures panic; manual lock discipline required (comments warn module-scoped usage); `Flush` indexes `functionOffsets[e.index]` without guard; global pointer is nil when feature disabled.
- **Study notes:** Inspect all callers for nil checks and lock/flush pairing correctness.

### `perfmap_disabled.go`
- **Purpose:** Build-tagged default disabling perf-map support.
- **Important symbols/config:** `//go:build !perfmap`, `const PerfMapEnabled = false`.
- **Dependencies:** Go build tags.
- **Integration role:** Keeps perf-map code paths inert unless explicitly built with `-tags perfmap`.
- **Risks:** Callers must not assume `PerfMap` is non-nil in default builds.
- **Study notes:** Confirm feature gating is compile-time clean (no accidental runtime dependency).

### `perfmap_enabled.go`
- **Purpose:** Build-tagged enable switch for perf-map support.
- **Important symbols/config:** `//go:build perfmap`, `const PerfMapEnabled = true`.
- **Dependencies:** Go build tags.
- **Integration role:** Activates `init()` in `perfmap.go` to create per-process map file.
- **Risks:** Environment assumptions (writable `/tmp`) and panic-on-open behavior become active.
- **Study notes:** Validate container/runtime environments where `/tmp` may be restricted.

### `pool.go`
- **Purpose:** Generic reusable allocation helpers to reduce GC pressure: fixed-page pool, ID-addressable pool, and small-vector-like variable-length storage.
- **Important symbols/config:** `Pool[T]`, `IDedPool[T]`, `VarLengthPool[T]`, `VarLength[T]`, `poolPageSize=128`, `arraySize=8`.
- **Dependencies:** Go generics only.
- **Integration role:** Internal performance primitives likely used by SSA/backend passes for temporary objects/slices.
- **Risks:** Not thread-safe; pooled pointers become invalid semantically after `Reset`; `IDedPool.Reset` assumes encountered IDs were backed in `idToItems`; `Queue`-style preconditions in `VarLength.Cut` are caller-enforced.
- **Study notes:** Identify hot paths using these pools and verify `Reset` boundaries match pass/module lifecycles.

### `ptr.go`
- **Purpose:** Unsafe helper to reconstruct `*T` from `uintptr` while avoiding direct pattern that triggers `checkptr` complaints.
- **Important symbols/config:** `PtrFromUintptr[T]` uses `**T` cast through wrapped `*uintptr`.
- **Dependencies:** `unsafe`.
- **Integration role:** Bridges low-level JIT/runtime pointer plumbing where addresses are stored as integers.
- **Risks:** Entirely relies on caller correctness for lifetime/alignment/validity; misuse can cause memory corruption/panics and is hard to debug.
- **Study notes:** Audit all inputs to this helper and ensure they originate from live Go-managed allocations or valid external memory.

### `queue.go`
- **Purpose:** Minimal reusable FIFO queue backed by a slice.
- **Important symbols/config:** `Queue[T]{index, Data}`, `Enqueue`, `Dequeue`, `Empty`, `Reset`.
- **Dependencies:** None.
- **Integration role:** Utility for traversal/worklist patterns with low allocation churn.
- **Risks:** `Dequeue` has no bounds check; caller must ensure `!Empty()`.
- **Study notes:** Check call sites for strict `Empty()` guarding before dequeue.

### `resetmap.go`
- **Purpose:** Generic helper to reinitialize maps without reallocating where possible.
- **Important symbols/config:** `ResetMap[K comparable, V any]` using `clear`.
- **Dependencies:** Go built-in `clear`.
- **Integration role:** Common utility for pass-level reusable maps.
- **Risks:** None major; behavior depends on callers replacing returned map when input was nil.
- **Study notes:** Confirm all usages assign the return value (`m = ResetMap(m)`) when map may be nil.

