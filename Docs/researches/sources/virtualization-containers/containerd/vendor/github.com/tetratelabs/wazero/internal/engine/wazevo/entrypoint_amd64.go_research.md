# Research: sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/entrypoint_amd64.go

Source group: `group-028992-079b571f2a9a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/call_engine.go`
- **Purpose**: Runtime call bridge for compiled Wasm functions (`api.Function`) that executes native code, handles host callbacks/trampolines, stack growth, traps, listeners, and snapshot/restore.
- **Important symbols/config**:
  - `callEngine`: per-export invocation state (`stack`, `stackTop`, `execCtx`, executable pointers, function metadata).
  - `executionContext`: ABI contract shared with assembly/native stubs (exit codes, SP/FP, trampoline addresses, saved registers).
  - `callWithStack`: core dispatch loop on `execCtx.exitCode` (`GrowStack`, `GrowMemory`, Go-host calls, listeners, atomic wait/notify, traps).
  - `requiredInitialStackSize`, `growStack`, `cloneStack`, `alignedStackTop`: managed Go-allocated stack mechanics.
  - Snapshot path: `Snapshot`, `snapshot.Restore`, `snapshotRecoverFn`.
  - Feature flags: `wazevoapi.StackGuardCheckEnabled`, context snapshot keys, termination checks.
- **Dependencies**:
  - Native entrypoints: `entrypoint`, `afterGoFunctionCallEntrypoint`.
  - Engine/module lookup: `compiledModuleOfAddr`, `functionIndexOf`, source maps.
  - Arch helpers: `unwindStack`, `goCallStackView`, `adjustClonedStack`.
  - Runtime errors/listeners: `wasmruntime`, `experimental.FunctionListener`, `wasmdebug.ErrorBuilder`.
- **Integration role**: Central execution loop between compiled machine code and Go runtime services (memory/table ops, host functions, cancellation, diagnostics).
- **Risks**:
  - Heavy `unsafe`/pointer arithmetic and ABI coupling; small layout drift can break execution.
  - Stack cloning/FP adjustment correctness is architecture-sensitive.
  - Panic-recovery path is complex; listener abort callbacks and stack unwinding must stay consistent.
  - Atomic wait/notify assumes shared-memory invariants; misuse panics.
- **Study notes**:
  - Exit-code protocol is the key mental model.
  - Track where `execCtx` fields are written (native) vs consumed (Go loop).
  - Snapshot restore is panic-driven control flow; ensure same `callEngine` ownership.

---

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/engine.go`
- **Purpose**: JIT engine implementation (`wasm.Engine`) for compile, cache-in-memory management, executable memory lifecycle, listener trampoline generation, and module instantiation support.
- **Important symbols/config**:
  - `engine`: module registry (`compiledModules`, `sortedCompiledModules`), shared trampolines, compiler backends.
  - `compiledModule`: executable bytes + offsets + source map + per-module listener metadata + context offsets.
  - `compileModule` / `compileHostModule`: non-host vs host compilation pipelines.
  - `engineRelocator`: function packing, relocation accumulation/resolution, trampoline island handling.
  - `compileSharedFunctions`: builds common Go-call trampolines (`memory.grow`, `table.grow`, `ref.func`, waits, notify, stack grow, termination check).
  - Feature flags: perf map, deterministic verifier, optional parallel compilation workers.
- **Dependencies**:
  - Frontend/SSA/backend pipeline (`frontend`, `ssa`, `backend`, ISA-specific `newMachine`).
  - Executable memory ops (`platform.MmapCodeSegment`, `MprotectCodeSegment`, `MunmapCodeSegment`).
  - Listener API and function signatures (`experimental`, wasm type metadata).
- **Integration role**: Produces `compiledModule` consumed by `moduleEngine`/`callEngine`, and provides address-to-module lookup for stack traces and source offsets.
- **Risks**:
  - Concurrency correctness around compilation workers and shared maps/slices.
  - Relocation and function offset alignment/trampoline island logic must match backend expectations.
  - Finalizer-based unmapping may delay memory reclamation and complicate lifecycle debugging.
  - Host trampoline exit-code encoding depends on bounded function counts (`1<<16`).
- **Study notes**:
  - Understand compile flow: lower Wasm -> SSA -> optimize -> machine code -> relocate -> mprotect.
  - `sortedCompiledModules` enables fast PC-to-module mapping used by stack unwinding/debugging.
  - Listener trampolines are cached per `*wasm.FunctionType`.

---

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/engine_cache.go`
- **Purpose**: External file-cache integration for compiled native code blobs and metadata (offsets/source map), plus in-memory cache refcount management.
- **Important symbols/config**:
  - `fileCacheKey`: SHA-256 of module ID + `magic` + CPU feature bits (prevents incompatible code reuse).
  - `serializeCompiledModule` / `deserializeCompiledModule`: binary format with header/version, function offsets, executable bytes, CRC32, optional source map.
  - `getCompiledModule`: memory-first, then file-cache fallback, then rehydrate runtime-only fields/listener trampolines/entry preambles.
  - `magic = "WAZEVO"`, `crc32.Castagnoli`.
- **Dependencies**:
  - `filecache.Cache`, `platform` mmap/mprotect, `wazevoapi` offsets.
  - Rebuilds entry preambles via backend/SSA after cache hit.
- **Integration role**: Speeds startup by avoiding recompilation while preserving runtime safety checks (version, CPU features, checksum).
- **Risks**:
  - Cache format/version drift causes stale entries; handled but can silently reduce hit rate.
  - Deserialization uses mapped executable memory and strict byte reads; corruption paths must stay robust.
  - Cached `compiledModule` requires reattachment of non-serialized runtime state; omissions would cause runtime faults.
- **Study notes**:
  - Source-map offsets are serialized relative to executable base and restored as absolute addresses.
  - Cache is disabled for host modules.

---

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/entrypoint_amd64.go`
- **Purpose**: Declares amd64-specific linked native entrypoints used by `callEngine`.
- **Important symbols/config**:
  - `entrypoint(...)` and `afterGoFunctionCallEntrypoint(...)` with `//go:linkname` to backend ISA package.
- **Dependencies**:
  - `backend/isa/amd64` provides actual implementations.
- **Integration role**: ABI boundary for entering compiled Wasm code and resuming after Go-side trampoline work.
- **Risks**:
  - Signature/ABI mismatch with backend implementation is catastrophic.
- **Study notes**:
  - Keep in sync with `executionContext` layout and stack conventions.

---

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/entrypoint_arm64.go`
- **Purpose**: Same as amd64 variant, for arm64 backend.
- **Important symbols/config**:
  - `entrypoint(...)`, `afterGoFunctionCallEntrypoint(...)` linked to `backend/isa/arm64`.
- **Dependencies**:
  - `backend/isa/arm64`.
- **Integration role**: Arm64 ABI bridge for compiled execution and Go callback return path.
- **Risks**:
  - Any divergence from arm64 backend calling convention breaks runtime.
- **Study notes**:
  - Pair with arm64 ISA helper implementations (`isa_arm64.go`).

---

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/entrypoint_other.go`
- **Purpose**: Unsupported-architecture fallback.
- **Important symbols/config**:
  - Build tag `!(arm64 || amd64)`.
  - `entrypoint`/`afterGoFunctionCallEntrypoint` panic with `runtime.GOARCH`.
- **Dependencies**:
  - `runtime`.
- **Integration role**: Fails fast on unsupported targets.
- **Risks**:
  - None beyond explicit non-support.
- **Study notes**:
  - Confirms wazevo engine is intended only for amd64/arm64.

---

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/hostmodule.go`
- **Purpose**: Packs/unpacks host-module metadata and Go function interfaces into opaque memory consumed by generated trampolines.
- **Important symbols/config**:
  - `buildHostModuleOpaque`: layout `[module ptr][listener slice header?][Go iface words per function]`.
  - `hostModuleFromOpaque`, `hostModuleListenersSliceFromOpaque`, `hostModuleGoFuncFromOpaque[T]`.
  - `writeIface`/`readIface`: raw interface word serialization via `unsafe`.
- **Dependencies**:
  - `wasm.Module`, `experimental.FunctionListener`, `newAlignedOpaque`.
- **Integration role**: Enables native stubs to indirect into Go host functions/listeners without Go map lookups.
- **Risks**:
  - Relies on Go interface/slice header internals (`reflect.SliceHeader`); brittle across runtime assumptions.
  - Opaque layout contract must stay consistent with trampoline code.
- **Study notes**:
  - This is host-only context; normal Wasm module opaque layout is different (`module_engine.go`).

---

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/isa_amd64.go`
- **Purpose**: amd64 architecture binding layer for backend machine + stack helpers.
- **Important symbols/config**:
  - `newMachine()`: returns `amd64.NewBackend()`.
  - `unwindStack`, `goCallStackView`, `adjustClonedStack` delegate to amd64 ISA package.
- **Dependencies**:
  - `backend/isa/amd64`.
- **Integration role**: Supplies arch-specific behavior used by `engine` compile path and `callEngine` runtime stack management.
- **Risks**:
  - Stack-unwind and clone-adjust logic must exactly match generated frame layout.
- **Study notes**:
  - Critical for panic trace reconstruction and stack growth correctness.

---

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/isa_arm64.go`
- **Purpose**: arm64 architecture binding layer equivalent to amd64 file.
- **Important symbols/config**:
  - `newMachine()` via `arm64.NewBackend()`.
  - `unwindStack`, `goCallStackView` delegated.
  - `adjustClonedStack` currently no-op with TODO.
- **Dependencies**:
  - `backend/isa/arm64`.
- **Integration role**: Enables arm64 compilation/runtime and stack operations.
- **Risks**:
  - `adjustClonedStack` no-op is valid only under current frame-pointer strategy; future ABI changes could break stack growth.
- **Study notes**:
  - TODO comment signals potential performance/correctness work when FP handling changes.

---

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/isa_other.go`
- **Purpose**: Unsupported-arch stubs for ISA helpers.
- **Important symbols/config**:
  - Build tag `!(amd64 || arm64)`.
  - All functions panic `"unsupported architecture"`.
- **Dependencies**:
  - `backend.Machine` interface type only.
- **Integration role**: Prevents accidental use on unsupported architectures.
- **Risks**:
  - None; explicit failure path.
- **Study notes**:
  - Mirrors `entrypoint_other.go` unsupported strategy.

---

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/memmove.go`
- **Purpose**: Exposes Go runtime `memmove` symbol address for native code usage.
- **Important symbols/config**:
  - `//go:linkname memmove runtime.memmove`
  - `var memmovPtr = reflect.ValueOf(memmove).Pointer()`
- **Dependencies**:
  - `runtime.memmove` internal symbol via linkname.
- **Integration role**: `moduleEngine.NewFunction` stores pointer into `executionContext.memmoveAddress` for compiled code/trampolines.
- **Risks**:
  - Linkname to runtime internals is fragile and toolchain-sensitive.
- **Study notes**:
  - Tiny file but central for low-level memory ops from generated code.

---

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/module_engine.go`
- **Purpose**: Per-instance module runtime state (`wasm.ModuleEngine`) including opaque VM context layout population, import resolution, function creation, globals/memory synchronization, and indirect-call resolution.
- **Important symbols/config**:
  - `moduleEngine`: holds `opaque` context, compiled parent, import bindings, listeners.
  - `moduleContextOpaque`: byte-packed runtime context consumed by native code (documented layout comments).
  - `setupOpaque`: writes pointers/values for module instance, memory, globals, tables, listener trampoline arrays, data/element instances.
  - `NewFunction`: constructs `callEngine`, wires executable pointers and shared trampoline addresses, initializes exec context.
  - Import/memory wiring: `ResolveImportedFunction`, `ResolveImportedMemory`.
  - Indirect-call path: `FunctionInstanceReference`, `LookupFunction`.
- **Dependencies**:
  - `wazevoapi.ModuleContextOffsetData` for offsets.
  - `compiledModule` artifacts (`functionOffsets`, preambles, shared functions).
  - `wasm` runtime structures and `wasmruntime` trap errors.
- **Integration role**: Connects compiled code expectations (opaque offsets + trampolines) with concrete module instance objects at instantiation time.
- **Risks**:
  - Opaque layout correctness is critical; any offset mismatch breaks execution.
  - Extensive pointer serialization via little-endian writes and `unsafe`.
  - Recursive imported-function resolution can hide deep import chains.
  - `localFunctionInstances` retains references for funcref; potential growth without explicit pruning.
- **Study notes**:
  - Read together with `wazevoapi.NewModuleContextOffsetData` to understand every field offset.
  - `DoneInstantiation` is the synchronization point that finalizes opaque setup for non-host modules.

