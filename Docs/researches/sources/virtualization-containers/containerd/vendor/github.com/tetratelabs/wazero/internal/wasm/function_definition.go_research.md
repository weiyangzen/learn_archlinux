# Research: sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/wasm/function_definition.go

Source group: `group-029017-1b15868fab98`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/wasm/counts.go`
- **Purpose:** Provides `Module.SectionElementCount(sectionID)` to normalize per-section element counts (including singleton/pointer sections).
- **Important symbols/config:** `SectionElementCount`, `SectionID*` switch, special handling for `NameSection` under `SectionIDCustom`, pointer sections (`MemorySection`, `StartSection`) returning `0/1`.
- **Dependencies:** `Module` layout from `module.go`; `fmt` only for panic formatting.
- **Integration role:** Used by validators/builders that need section cardinality without caring about internal storage shape.
- **Risks:** Panics on unknown `SectionID` (intentional “BUG” path). Callers must only pass known IDs.
- **Study notes:** Good utility for reducing duplicated `len`/nil checks and keeping validation logic consistent.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/wasm/engine.go`
- **Purpose:** Defines runtime execution contracts between validated module IR and execution backend (interpreter/compiler).
- **Important symbols/config:** `Engine` (`CompileModule`, cache lifecycle, `NewModuleEngine`), `ModuleEngine` (function lookup/calls, import resolution, globals ownership, memory growth notification).
- **Dependencies:** `context`, `api.Function`, `experimental.FunctionListener`, core `Module`/`ModuleInstance`/`TableInstance`.
- **Integration role:** Central abstraction boundary; all backend-specific execution must satisfy these interfaces.
- **Risks:** Backend implementations must honor ownership rules (`OwnsGlobals`) and memory growth synchronization (`MemoryGrown`) or runtime state diverges.
- **Study notes:** Read with `memory.go` and module instantiation path to understand ownership and callback expectations.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/wasm/func_validation.go`
- **Purpose:** Implements wasm bytecode validation for function bodies, including stack typing, control-flow typing, and feature-gated opcode legality.
- **Important symbols/config:**
  - `maximumValuesOnStack = 1<<27` hard safety cap.
  - `validateFunctionWithMaxStackValues` main opcode walker.
  - `valueTypeStack`, `controlBlockStack`, `stacks` reuse to reduce allocations.
  - Feature checks via `enabledFeatures.RequireEnabled(...)` for reference types, SIMD, bulk memory, threads, tail-call, sign-ext, etc.
  - `DecodeBlockType`, `SplitCallStack`, and precomputed block type singletons.
- **Dependencies:** `api`, `experimental`, `leb128`, opcode/name tables from `instruction.go`, module sections (`TypeSection`, `CodeSection`, `ElementSection`, etc.).
- **Integration role:** Core static verifier called by `Module.validateFunctions`; gates malformed or unsupported bytecode before backend compilation/execution.
- **Risks:**
  - Extremely branch-heavy and spec-sensitive; regressions likely when proposals/opcodes evolve.
  - Error text contains a few typos/inconsistencies (non-functional but affects diagnostics).
  - Correctness depends on subtle stack-polymorphism handling (`valueTypeUnknown`) and label typing.
- **Study notes:** Best understood by tracing opcode families in order: memory -> call -> control -> prefixed opcodes (`0xfc/0xfd/0xfe`). Keep wasm spec nearby for block/result typing rules.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/wasm/function_definition.go`
- **Purpose:** Builds and exposes function metadata (`api.FunctionDefinition`) for imported/defined/exported functions.
- **Important symbols/config:** `ImportedFunctions`, `ExportedFunctions`, `FunctionDefinition`, lazy one-time init via `functionDefinitionSectionInitOnce`.
- **Dependencies:** Name metadata (`NameSection`), debug naming (`wasmdebug.FuncName`), `paramNames` helper from `module.go`.
- **Integration role:** Bridges low-level sections into stable reflection-style metadata used by runtime APIs and diagnostics.
- **Risks:** Initialization is lazy-but-bulk (not per-function), so first access can pay full build cost.
- **Study notes:** Mapping logic is index-space aware (imports first, then module-defined). Export names can be multiple per function.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/wasm/global.go`
- **Purpose:** Adapters exposing `GlobalInstance` as `api.Global` (`constantGlobal`) and `api.MutableGlobal` (`mutableGlobal`).
- **Important symbols/config:** `Type`, `Get`, `String`, and `mutableGlobal.Set` delegating to `GlobalInstance.SetValue(v, 0)`.
- **Dependencies:** `api`, `internalapi`, `GlobalInstance` implementation elsewhere.
- **Integration role:** API-facing wrapper layer around runtime globals.
- **Risks:** `Set` writes only low 64-bit lane (`hi=0`), so semantics depend on global value representation conventions.
- **Study notes:** Minimal logic; mostly interface plumbing.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/wasm/gofunc.go`
- **Purpose:** Reflective host-function adapter: parse Go function signatures, map wasm value types, and invoke via reflection.
- **Important symbols/config:**
  - `paramsKind{NoContext,Context,ContextModule}` signature modes.
  - `parseGoReflectFunc`, `kind`, `getTypeOf`, `callGoFunc`.
  - Wrappers: `reflectGoFunction` (`api.GoFunction`) and `reflectGoModuleFunction` (`api.GoModuleFunction`).
- **Dependencies:** `reflect`, `context`, `math`, `api`.
- **Integration role:** Enables host module functions to be supplied as plain Go funcs and converted into wasm-callable stubs.
- **Risks:**
  - Reflection overhead per call.
  - Unsupported types/patterns fail at parse-time; panics on impossible runtime kind mismatches.
  - `uintptr` mapped to `externref`, which is convenient but potentially subtle for portability/meaning.
- **Study notes:** Critical for host interop ergonomics; pair with `host.go` for end-to-end host function registration.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/wasm/host.go`
- **Purpose:** Constructs host modules from `HostFunc` descriptors and reflective Go functions.
- **Important symbols/config:**
  - `HostFunc` schema (`ParamTypes/ResultTypes`, names, `Code`).
  - `NewHostModule` + `addFuncs`.
  - `maybeAddType` deduplicates/adds function types and enforces multi-value feature gate.
  - Host module ID assignment uses pointer-derived synthetic bytes (`@@@@@@@%p`).
- **Dependencies:** `api`, `wasmdebug`, `parseGoReflectFunc`, module type sections.
- **Integration role:** Internal assembly path for WASI/tests/built-in host modules.
- **Risks:**
  - Host module IDs are process-instance specific; reduces cross-instance compile-cache reuse by design.
  - Name/arity mismatches validated here; bad registration fails early.
- **Study notes:** Registration order is controlled by `exportNames`; metadata and exports are built in that sequence.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/wasm/instruction.go`
- **Purpose:** Canonical opcode catalog and human-readable name tables for core, misc, SIMD, atomic, and tail-call instructions.
- **Important symbols/config:** `Opcode*` constants, prefixed opcode types (`OpcodeMisc`, `OpcodeVec`, `OpcodeAtomic`, `OpcodeTailCall`), `InstructionName`/`MiscInstructionName`/`VectorInstructionName`/`AtomicInstructionName`.
- **Dependencies:** Used heavily by validator, decoder, debug/errors.
- **Integration role:** Single source of truth for opcode numeric values and textual mapping.
- **Risks:** Drift between constants, feature gates, and validator coverage can cause “unknown opcode” or mis-validation.
- **Study notes:** Keep aligned with wasm proposals; this file is mostly declarative but high blast radius for mistakes.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/wasm/memory.go`
- **Purpose:** Runtime linear memory implementation (`MemoryInstance`) including read/write APIs, growth, shared-memory synchronization, and atomic wait/notify.
- **Important symbols/config:**
  - Constants: `MemoryPageSize=65536`, `MemoryLimitPages=65536`.
  - `NewMemoryInstance` supports optional `experimental.MemoryAllocator`.
  - `Grow` handles shared/non-shared and allocator-backed/non-backed memory.
  - Atomic helpers `atomicStoreLength*` for shared memory slice-header updates.
  - Thread ops: `Wait32`, `Wait64`, `Notify` with waiter lists.
- **Dependencies:** `api`, `experimental`, `wasmruntime` (too-many-waiters trap), `ModuleEngine.MemoryGrown`.
- **Integration role:** Core runtime state for wasm memory instructions and threads proposal primitives.
- **Risks:**
  - Shared memory logic relies on non-moving GC assumption and careful atomic slice header manipulation.
  - Timeout path in `wait` prioritizes timeout over late notify by design (spec tradeoff).
  - Concurrency correctness depends on caller/engine locking discipline.
- **Study notes:** Review with `func_validation.go` (memory op validation) and engine ownership callbacks.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/wasm/memory_definition.go`
- **Purpose:** Builds `api.MemoryDefinition` metadata (import/export/module/index/min/max) from module sections.
- **Important symbols/config:** `BuildMemoryDefinitions`, `ImportedMemories`, `ExportedMemories`, `MemoryDefinition` struct methods.
- **Dependencies:** `Module` import/export/name/memory sections; `api` interfaces.
- **Integration role:** Metadata layer consumed by compiled-module/runtime APIs.
- **Risks:** Assumes definition build is run post-validation; not using `sync.Once` here means caller controls invocation timing/order.
- **Study notes:** Memory count logic supports imported memory plus at most one defined memory.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/wasm/module.go`
- **Purpose:** Central wasm IR model plus module-wide validation, declaration aggregation, ID hashing, and core type/section definitions.
- **Important symbols/config:**
  - `Module` fields for all sections plus wazero-specific sections (`FunctionDefinitionSection`, `MemoryDefinitionSection`, `DWARFLines`).
  - Limits: `MaximumGlobals/FunctionIndex/TableIndex = 1<<27`.
  - Validation pipeline: `Validate` -> start/import/global/memory/export/function/table/data_count checks.
  - `AssignModuleID` hashes wasm bytes + listener presence + ensureTermination flag.
  - Key helpers: `AllDeclarations`, `declaredFunctionIndexes`, `validateConstExpression`, `typeOfFunction`.
- **Dependencies:** `api`, `experimental`, `leb128`, `ieee754`, `wasmdebug`, standard crypto/io/sync utilities.
- **Integration role:** Backbone of decoding/validation/instantiation/metadata; most other files depend on these types and invariants.
- **Risks:**
  - Any section-index accounting bug can cascade across validation and runtime linkage.
  - Feature-gated behavior is distributed across validators; consistency is critical.
  - Error message in `AllDeclarations` says “table” when checking duplicate memory (minor diagnostic bug).
- **Study notes:** This is the anchor file for understanding index spaces (imports-prefixed), section semantics, and end-to-end module lifecycle.

