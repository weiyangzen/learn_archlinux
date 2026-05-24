# Research: sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/entrypoint_arm64.go

Source group: `group-033997-a0694f4f7274`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `call_engine.go`
- **Purpose**: Implements `api.Function` execution for wazevo-compiled Wasm/host calls, including stack lifecycle, native entry/exit loop, host callbacks, listener hooks, trap mapping, and snapshot/restore.
- **Important symbols/config**:
  - `callEngine`: per-function runtime state (`stack`, `stackTop`, `executable`, `execCtx`, param/result sizing).
  - `executionContext`: ABI bridge struct shared with assembly; carries `exitCode`, stack/frame pointers, trampoline addresses, saved regs, memmove ptr.
  - `callWithStack`: main dispatch loop over `wazevoapi.ExitCode*`.
  - `growStack`, `cloneStack`, `adjustClonedStack`: dynamic stack expansion.
  - Snapshot path: `Snapshot`, `snapshot.Restore`, `snapshotRecoverFn`.
  - Config gates: `wazevoapi.StackGuardCheckEnabled`, context snapshot keys, termination enforcement.
- **Dependencies**: `wazevoapi` exit codes/trampolines, `wasm/wasmruntime` errors and memory/table APIs, `experimental.FunctionListener`, architecture helpers (`entrypoint`, `unwindStack`, `goCallStackView`), `unsafe/reflect`.
- **Integration role**: Central runtime handoff point between generated native code and Go runtime services (memory grow, table grow, host functions, listeners, atomics wait/notify, module termination checks).
- **Risks**:
  - Heavy `unsafe` pointer math and manual stack cloning/alignment; ABI mismatch can corrupt execution.
  - Snapshot restore depends on matching call engine; cross-invocation restore panics by design.
  - Stack growth/guard logic is architecture-sensitive; failures can surface as overflow or hard panic.
  - Listener callbacks run during error unwind; ordering/side effects matter.
- **Study notes**:
  - Read this with `wazevoapi.ExitCode` definitions and backend trampoline generation.
  - The `for { switch exitCode }` loop is the operational state machine for all host/runtime interactions.
  - Error stack traces are reconstructed via return-address unwinding and module-address lookup.

---

### `engine.go`
- **Purpose**: Implements `wasm.Engine` for wazevo: module compilation, executable memory management, relocation, shared trampolines, listener trampoline cache, compiled-module lookup/deletion.
- **Important symbols/config**:
  - `engine`: module cache, sorted executable address index, shared compiler objects.
  - `compiledModule`: executable blobs + function offsets + source map + listener trampoline refs + offset metadata.
  - `compileModule` / `compileHostModule`: Wasm vs host-module compilation paths.
  - `engineRelocator`: aggregates function bodies/relocations and inserts trampoline islands.
  - `compileSharedFunctions`: builds global trampolines (`memory.grow`, `table.grow`, termination check, `ref.func`, stack grow, atomics wait/notify).
  - Debug/verification flags: perf-map, deterministic verifier, SSA/machine-code dumps.
- **Dependencies**: frontend SSA lowering, backend codegen, platform `MmapCodeSegment/Mprotect`, `experimental` compilation workers/listeners, `wazevoapi` flags.
- **Integration role**: Build-time backbone connecting parser/module IR to executable machine code and runtime metadata used by `moduleEngine`/`callEngine`.
- **Risks**:
  - Executable mapping/protection/finalizers must remain consistent to avoid leaks or invalid execution.
  - Parallel compile path copies backend-owned slices; missing clones would race/corrupt output.
  - Address-sorted module search assumes stable executable ranges; stale entries can misattribute PCs.
- **Study notes**:
  - Follow compilation in order: frontend lower → SSA passes → backend compile → relocator append/resolve → mmap/mprotect.
  - Listener trampolines are keyed by `*wasm.FunctionType`, enabling reuse across modules.

---

### `engine_cache.go`
- **Purpose**: Adds in-memory + external file cache for compiled modules, including serialization/deserialization of machine code, offsets, and optional source maps.
- **Important symbols/config**:
  - `fileCacheKey`: SHA-256 over module ID + `magic` + CPU feature bits.
  - `serializeCompiledModule` / `deserializeCompiledModule`: binary format with header/version/function offsets/executable/CRC/source-map.
  - `add/getCompiledModule*` methods coordinate memory cache refcounts and external cache hydration.
- **Dependencies**: `filecache.Cache`, `platform` mmap/mprotect, `crc32` checksum, `wazevoapi` offset data rebuild, backend/frontend only indirectly for rehydrated preambles.
- **Integration role**: Reduces recompilation cost while guarding compatibility via wazero version and CPU feature keying.
- **Risks**:
  - Cache format/version drift marks cache stale; silent misses are expected behavior.
  - Deserialization mmaps executable bytes from cache; corruption detected via CRC, but malformed streams still error paths.
  - Rehydrated modules must reconstruct runtime-only fields (`parent`, `module`, shared trampolines, listeners, entry preambles).
- **Study notes**:
  - Source-map offsets are stored relative to executable base, restored to absolute addresses after mmap.
  - Host modules are explicitly excluded from external cache path.

---

### `entrypoint_amd64.go`
- **Purpose**: Declares amd64 `entrypoint` and `afterGoFunctionCallEntrypoint` linked to backend ISA implementations.
- **Important symbols/config**: `//go:linkname` targets backend/isa/amd64 symbols.
- **Dependencies**: backend amd64 package symbols must match exact signatures.
- **Integration role**: Thin ABI boundary used by `callEngine` to jump into native code and resume after Go callbacks.
- **Risks**: Signature or linkname mismatch causes runtime/link failures or ABI corruption.
- **Study notes**: Compare with arm64 file; behavior parity is required at call-engine level.

---

### `entrypoint_arm64.go`
- **Purpose**: arm64 counterpart of backend entrypoint declarations.
- **Important symbols/config**: `//go:linkname` to backend/isa/arm64 entry functions.
- **Dependencies**: arm64 backend symbol availability and calling convention.
- **Integration role**: Architecture-specific native entry/resume bridge.
- **Risks**: Same ABI/linkname sensitivity as amd64.
- **Study notes**: Keep signature contract identical across architectures.

---

### `entrypoint_other.go`
- **Purpose**: Fallback for unsupported architectures.
- **Important symbols/config**: build tag `!(arm64 || amd64)`, panics with `runtime.GOARCH`.
- **Dependencies**: none beyond runtime.
- **Integration role**: Explicit fail-fast path when wazevo backend isn’t available.
- **Risks**: Any accidental build on unsupported arch will panic at call time.
- **Study notes**: Mirrors `isa_other.go` unsupported strategy.

---

### `hostmodule.go`
- **Purpose**: Encodes/decodes host-module runtime metadata into an opaque byte layout for fast native interop.
- **Important symbols/config**:
  - `buildHostModuleOpaque`: stores module pointer, optional listener slice header, and per-function Go interface payloads.
  - `hostModuleFromOpaque`, `hostModuleListenersSliceFromOpaque`, `hostModuleGoFuncFromOpaque`.
  - `writeIface` / `readIface`: raw interface word packing/unpacking.
- **Dependencies**: `unsafe`, `reflect.SliceHeader`, `experimental.FunctionListener`, `wasm.Module`.
- **Integration role**: Supplies `callEngine` fast lookup of host Go funcs/listeners from module-context opaque pointer.
- **Risks**:
  - Relies on Go interface and slice-header memory layout; highly runtime-sensitive unsafe code.
  - Pointer/lifetime assumptions must hold; invalid opaque data is catastrophic.
- **Study notes**: Host-module opaque layout is distinct from Wasm-module opaque layout in `module_engine.go`.

---

### `isa_amd64.go`
- **Purpose**: amd64 wiring for backend machine construction and ABI helper functions.
- **Important symbols/config**: `newMachine`, `unwindStack`, `goCallStackView`, `adjustClonedStack` delegate to backend/isa/amd64.
- **Dependencies**: `backend/isa/amd64`.
- **Integration role**: Provides architecture-specific primitives consumed by `engine` compilation and `callEngine` runtime stack management.
- **Risks**: Any divergence between helper assumptions and generated trampolines breaks execution/unwinding.
- **Study notes**: `adjustClonedStack` is active on amd64 because frame pointers need patching after stack clone.

---

### `isa_arm64.go`
- **Purpose**: arm64 wiring for backend and stack helpers.
- **Important symbols/config**: same helper set as amd64, but `adjustClonedStack` currently no-op with TODO.
- **Dependencies**: `backend/isa/arm64`.
- **Integration role**: arm64 specialization of compile/runtime ABI hooks.
- **Risks**:
  - No-op stack adjustment is explicitly contingent on current frame-pointer strategy; future backend changes require update.
- **Study notes**: TODO comment documents architectural debt and expected future work.

---

### `isa_other.go`
- **Purpose**: Unsupported-arch stubs for machine/stack helpers.
- **Important symbols/config**: build tag `!(amd64 || arm64)`, all functions panic.
- **Dependencies**: backend interface type only.
- **Integration role**: compile-time/runtime guard path for unsupported targets.
- **Risks**: No functional runtime on other architectures.
- **Study notes**: Consistent with `entrypoint_other.go` fail-fast policy.

---

### `memmove.go`
- **Purpose**: Exposes Go runtime `memmove` address for native/runtime interop.
- **Important symbols/config**:
  - `//go:linkname memmove runtime.memmove`
  - `memmovPtr = reflect.ValueOf(memmove).Pointer()`
- **Dependencies**: runtime symbol stability, `reflect`, `unsafe`.
- **Integration role**: pointer injected into `callEngine.execCtx.memmoveAddress` for assembly-side use.
- **Risks**: linkname to runtime internals is fragile across Go runtime/toolchain changes.
- **Study notes**: tiny file but critical for low-level copy path used by native side.

---

### `module_engine.go`
- **Purpose**: Implements `wasm.ModuleEngine` instance binding: opaque context setup, import resolution, function creation, globals/memory/table interaction, indirect call lookup.
- **Important symbols/config**:
  - `moduleEngine` with `opaque`/`opaquePtr`, imported/local function tracking.
  - `moduleContextOpaque` documented layout (VMContext-style).
  - `setupOpaque`, `putLocalMemory`, `ResolveImportedFunction`, `ResolveImportedMemory`.
  - `NewFunction`: builds `callEngine`, binds function executable/preamble and shared trampolines.
  - `FunctionInstanceReference` / `LookupFunction`: funcref and indirect call type checking.
- **Dependencies**: `wazevoapi.ModuleContextOffsetData`, `wasm.ModuleInstance` internals, shared trampolines from `engine`, `wasmruntime` trap errors.
- **Integration role**: Runtime glue that materializes compiled module metadata into per-instance state consumable by generated machine code.
- **Risks**:
  - Opaque-buffer offsets must exactly match compile-time layout computation.
  - Recursive import resolution and type-ID handling are correctness-critical for cross-module calls.
  - `unsafe` pointer serialization for module/memory/table/global references can fail hard if offsets drift.
- **Study notes**:
  - Read alongside `wazevoapi.NewModuleContextOffsetData` to understand each opaque field.
  - `NewFunction` is where static compiled code becomes an invokable `api.Function` via `callEngine`.

