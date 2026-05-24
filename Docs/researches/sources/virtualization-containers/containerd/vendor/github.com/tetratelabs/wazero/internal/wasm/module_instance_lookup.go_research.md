# Research: sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/wasm/module_instance_lookup.go

Source group: `group-029018-0b7e61273568`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/wasm/module_instance.go`

- **Purpose**: Implements `ModuleInstance` runtime lifecycle (`close`, `exit code`, resource cleanup) and core `api.Module` accessors for memory/functions/globals.
- **Important symbols/config**:
  - `Closed atomic.Uint64`: packs close-state flag (low bits) + exit code (high 32 bits).
  - `FailIfClosed()`: returns `sys.ExitError`; also lazily closes deferred resources when closed asynchronously.
  - `CloseModuleOnCanceledOrTimeout()` / `closeModuleOnCanceledOrTimeout()`: goroutine-based context watcher; maps cancel/deadline to WASI-like exit codes.
  - `CloseWithExitCode`, `closeWithExitCodeWithoutClosingResource`, `ensureResourcesClosed`.
  - Export accessors: `ExportedMemory`, `ExportedFunction`, `ExportedGlobal`, definition maps.
- **Dependencies**:
  - `context`, `errors`, `fmt`.
  - wazero `api`, `sys`.
  - Internal store linkage (`m.s.deleteModule`) and engine (`m.Engine.NewFunction`).
- **Integration role**:
  - Bridge between runtime/store and user-facing module API.
  - Coordinates module deregistration from `Store`, then resource teardown (`FS`, memory experimental buffer, compiled code closer, close notifier).
- **Risks**:
  - Async-close path intentionally defers cleanup; correctness depends on later `FailIfClosed()` call.
  - Close notifier and resource fields are nulled after close; repeated access patterns must tolerate nil.
  - TODOs swallow close errors in context-triggered closures.
- **Study notes**:
  - Understand exit-code bit packing (`setExitCode`) before modifying close semantics.
  - Compare `CloseWithCtxErr` vs async watcher: one closes resources immediately, the other may defer.

---

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/wasm/module_instance_lookup.go`

- **Purpose**: Implements indirect function lookup for table entries, including host-function wrapping so call-indirect-like flows work from host side.
- **Important symbols/config**:
  - `LookupFunction(...)`: resolves `(table, typeId, offset)` via engine.
  - `lookedUpGoFunction`: adapter implementing `api.Function` around host `GoFunction`/`GoModuleFunction`.
  - `goFunctionAsGoModuleFunction`: wraps plain `GoFunction` to ignore module arg.
- **Dependencies**:
  - `api`, `internalapi`, `context`, `fmt`.
  - Engine contract: `Engine.LookupFunction`, `ModuleEngine.NewFunction`.
- **Integration role**:
  - Critical for Emscripten and host-driven indirect calls where table entries may point to host functions, not wasm-defined functions.
- **Risks**:
  - Panics on unexpected `GoFunc` type.
  - `Call` allocates a stack slice each call; potentially hot-path overhead.
  - Host call always receives `lookedUpModule` (table owner), which is intentional but subtle.
- **Study notes**:
  - Trace how `FunctionDefinition` and `Functype` size stack/result behavior.
  - Verify assumptions if adding new host function interface types.

---

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/wasm/store.go`

- **Purpose**: Defines `Store`/`ModuleInstance` core runtime model, module instantiation pipeline, import resolution, data/element/global initialization, function-type ID interning, and store-wide shutdown.
- **Important symbols/config**:
  - `Store`: `moduleList`, `nameToModule`, `typeIDs`, `functionMaxTypes`, guarded by `mux`.
  - `ModuleInstance`: runtime state pointers (`Globals`, `MemoryInstance`, `Tables`, `Engine`, `Sys`, `Source`, close-state).
  - `maximumFunctionTypes = 1<<27`.
  - Instantiation flow: `Instantiate` → `instantiate` → imports/tables/globals/memory/data/elements/start-function.
  - Import resolution supports optional `experimental.ImportResolver` via context key.
  - `GetFunctionTypeID` uses double-checked locking and bounded ID space.
- **Dependencies**:
  - `api`, `experimental`, `sys`, `internalapi`, `expctxkeys`, `internalsys`, `leb128`, stdlib sync/atomic/errors/fmt.
- **Integration role**:
  - Central orchestrator connecting decoded module (`Source`) to executable state (`Engine`) and cross-module linking.
  - Encodes spec-version nuances (reference types affecting deferred bounds/runtime traps).
- **Risks**:
  - Comments state store isn’t generally concurrency-safe; callers must serialize broader usage despite internal locks on maps/lists.
  - Start function errors are wrapped except `*sys.ExitError`; behavior-sensitive for callers expecting exact error types.
  - `resolveImports` performs many structural checks; small spec misreads here can cause compatibility regressions.
  - Partial instantiation side effects are intentional for some reference-types cases; easy to break by “cleanup on error” refactors.
- **Study notes**:
  - Read this with WebAssembly instantiation/linking rules side-by-side; many branches preserve spectest behavior.
  - Track `CoreFeatureReferenceTypes` gates in data/element validation timing.

---

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/wasm/store_module_list.go`

- **Purpose**: Manages store-level module registry/list operations: register, lookup, delete, and module-name uniqueness.
- **Important symbols/config**:
  - `deleteModule`: removes linked-list node + `nameToModule` entry; may shrink backing map capacity.
  - `registerModule`: enforces non-duplicate module names; prepends to `moduleList` for reverse-close order.
  - `module` / `Module`: strict lookup vs nil-return convenience wrapper.
  - `nameToModuleShrinkThreshold` (defined elsewhere) is used for map compaction floor.
- **Dependencies**:
  - `errors`, `fmt`; shared `Store.mux`.
- **Integration role**:
  - Supports lifecycle invariants relied on by `ModuleInstance.Close*` and `Store.CloseWithExitCode`.
- **Risks**:
  - List/map consistency depends on correct lock discipline and pointer cleanup.
  - `Module` hides lookup errors (returns nil), so callers may miss “not instantiated” cause.
- **Study notes**:
  - Verify reverse-init close ordering by following how `registerModule` manipulates list head.

---

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/wasm/table.go`

- **Purpose**: Defines table/element runtime types and validation/build/grow logic for `funcref`/`externref` table semantics.
- **Important symbols/config**:
  - Types/constants: `Table`, `RefType{Funcref,Externref}`, `ElementMode{Active,Passive,Declarative}`.
  - Encodings: `ElementInitNullReference`, `elementInitImportedGlobalReferenceType`, helpers `unwrap...`/`Wrap...`.
  - Validation/build: `validateTable`, `buildTables`, `checkSegmentBounds`, `verifyImportGlobalI32`.
  - Runtime mutation: `TableInstance.Grow`.
- **Dependencies**:
  - `api.CoreFeatures`, `leb128`, stdlib `fmt`, `math`, `sync`.
- **Integration role**:
  - Enforces/spec-adjusts table element constraints before and during instantiation.
  - Tracks `involvingModuleInstances` on exported/imported tables to keep dependent modules/code alive safely.
- **Risks**:
  - Reference-types feature flag changes when bounds checks happen; wrong timing can break conformance.
  - Special bit-flag encoding in element init assumes function-index bounds invariants; changing index limits may invalidate this trick.
  - `Grow` returns `0xffffffff` sentinel (`-1`) per wasm semantics; callers must treat as signed failure code.
- **Study notes**:
  - Pay attention to spec compatibility comments; several branches intentionally match spectest edge behavior, not naive validation rules.

