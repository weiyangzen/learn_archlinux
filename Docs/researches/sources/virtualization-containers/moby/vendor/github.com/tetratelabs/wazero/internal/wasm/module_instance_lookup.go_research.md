# Research: sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/wasm/module_instance_lookup.go

Source group: `group-034023-3c322d8ba34d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/wasm/module_instance.go`
- **Purpose:** Implements `ModuleInstance` lifecycle (close/exit semantics), exported object accessors, and resource cleanup.
- **Important symbols/configuration:** `Closed atomic.Uint64` encodes `exitCode<<32 | flag`; flags `exitCodeFlagResourceClosed` vs `exitCodeFlagResourceNotClosed`; `FailIfClosed`, `CloseWithExitCode`, `closeWithExitCodeWithoutClosingResource`, `ensureResourcesClosed`.
- **Dependencies:** `context`, `errors`, `fmt`, `wazero/api`, `wazero/sys`; interacts with `Store.deleteModule`, module engine, sys context FS, code closer, experimental close notifier.
- **Integration role:** Central shutdown path for module instances, including async context-cancel shutdown (`CloseModuleOnCanceledOrTimeout`) and late deferred cleanup on first `FailIfClosed` call.
- **Risks:** Caller must invoke returned cancel func from `CloseModuleOnCanceledOrTimeout` or leak listener goroutine; deferred cleanup via `context.Background()` can hide timing/ctx intent; assumes single-memory model in exported memory helpers.
- **Study notes:** Cleanup order matters (notifier -> FS close -> memory experimental buffer free -> code closer). Close paths are idempotent via CAS, not via locks.

### `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/wasm/module_instance_lookup.go`
- **Purpose:** Resolves table entries to callable `api.Function`, including host-function entries for indirect-call-like behavior.
- **Important symbols/configuration:** `LookupFunction`, `lookedUpGoFunction`, `goFunctionAsGoModuleFunction`; host functions are wrapped so they can be called with caller module context.
- **Dependencies:** `wazero/api`, `internal/internalapi`, `context`, `fmt`; relies on engine `LookupFunction` and `NewFunction`.
- **Integration role:** Bridge between table lookup and call execution, especially for emscripten-style host-side `call_indirect`.
- **Risks:** Panics on unexpected `GoFunc` type; per-call stack allocation in `Call`; behavior assumes function signatures are already validated upstream.
- **Study notes:** Key semantic: looked-up Go host functions run with the module that owns the table (`lookedUpModule`), not necessarily defining module.

### `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/wasm/store.go`
- **Purpose:** Defines runtime store/module/global core structures and orchestrates module instantiation, import resolution, initialization, and store-wide close.
- **Important symbols/configuration:** `Store`, `ModuleInstance`, `GlobalInstance`, `FunctionTypeID`; `maximumFunctionTypes = 1<<27`; `nameToModuleShrinkThreshold`; lifecycle methods `Instantiate`, `instantiate`, `resolveImports`, `CloseWithExitCode`.
- **Dependencies:** `api`, `experimental`, `sys`, internal `leb128`, `internal/sys`, `expctxkeys`, engine interfaces; sync primitives (`RWMutex`, `atomic`).
- **Integration role:** Hub that links compiled modules, runtime engines, imported/exported instances, feature-flagged spec behavior (reference types), and start-function execution.
- **Risks:** Mixed concurrency model: store has locks, but comment states store use is not generally goroutine-safe; import resolution uses type/limit checks that panic on invariant break (`involvingModuleInstances` empty); close operation nils store maps/state, making later access invalid.
- **Study notes:** Instantiation order is deliberate: resolve imports -> build tables/globals/memory -> validate/apply data -> apply elements -> `DoneInstantiation` -> execute start. Reference-types feature shifts some validation from compile-time to runtime.

### `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/wasm/store_module_list.go`
- **Purpose:** Manages module registration/lookup/deletion in store, including linked-list order for close sequencing and name map capacity control.
- **Important symbols/configuration:** `registerModule`, `deleteModule`, `module`, `Module`; linked list via `prev/next`; map shrink threshold logic.
- **Dependencies:** `Store` mutex and `nameToModule`/`moduleList` fields; standard `errors`, `fmt`.
- **Integration role:** Ensures unique module names, exposes modules for imports/runtime lookup, and supports reverse-initialization close behavior.
- **Risks:** Map shrink does full copy when capacity heuristics trigger; correctness depends on consistent lock usage and proper module node state updates.
- **Study notes:** `registerModule` prepends newest module as list head; store close iterates from head, so modules close in reverse instantiation order.

### `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/wasm/table.go`
- **Purpose:** Defines table/reference runtime types, element segment semantics, validation, table building, and growth behavior.
- **Important symbols/configuration:** `Table`, `TableInstance`, `ElementSegment`, `ElementMode*`, `RefType*`; sentinels `ElementInitNullReference` and `elementInitImportedGlobalReferenceType`; `validateTable`, `buildTables`, `Grow`.
- **Dependencies:** `api` feature flags, `leb128`, `math`, `sync`; used by module validation/instantiation flows.
- **Integration role:** Enforces table/element correctness pre-instantiation where possible, defers specific bounds checks depending on reference-types, and provides runtime table growth mechanics.
- **Risks:** Sentinel-bit encoding relies on function/global index limit assumptions; behavior differs by feature flag (some errors deferred to runtime); `Grow` returns `0xffffffff` sentinel for failure per wasm semantics and can be misread if not handled correctly.
- **Study notes:** Validation distinguishes imported vs module-defined table behavior to match spec/spectest edge cases; `involvingModuleInstances` tracks liveness coupling for safety when tables are shared/imported.

