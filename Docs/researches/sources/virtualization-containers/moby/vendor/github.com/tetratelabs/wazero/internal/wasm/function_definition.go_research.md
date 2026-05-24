# Research: sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/wasm/function_definition.go

Source group: `group-034022-dce0fd96809d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/wasm/counts.go`
- **Purpose:** Central helper to count logical elements per Wasm section for a `Module` (including special casing singleton/pointer sections).
- **Important symbols/config:** `Module.SectionElementCount(sectionID)`; special handling for `SectionIDCustom` (`CustomSections` + optional `NameSection`), singleton sections (`Memory`, `Start`).
- **Dependencies:** `Module` layout and `SectionID` enum from `module.go`; `fmt` only for panic formatting.
- **Integration role:** Used by validators/builders (e.g., function/type checks) to keep count logic uniform.
- **Risks:** Panics on unknown `sectionID` (intended bug guard, but hard failure path).
- **Study notes:** Confirms some sections are conceptually vectors even when represented as pointers/maps.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/wasm/engine.go`
- **Purpose:** Defines execution backend contracts (`Engine`, `ModuleEngine`) independent of interpreter/JIT implementation.
- **Important symbols/config:** `CompileModule`, `NewModuleEngine`, `DeleteCompiledModule`, `ResolveImportedFunction`, `LookupFunction`, `OwnsGlobals`, `MemoryGrown`.
- **Dependencies:** `context`, `api`, `experimental`, core types (`Module`, `ModuleInstance`, `TableInstance`, `Index`, `FunctionTypeID`).
- **Integration role:** Boundary between validated module IR and runtime execution/caching; globals/memory ownership abstraction is key for different engine strategies.
- **Risks:** Interface contract violations are subtle (e.g., global ownership invariants, safe deletion with active instances).
- **Study notes:** `OwnsGlobals`/`MemoryGrown` explain why memory/global paths branch in runtime code.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/wasm/func_validation.go`
- **Purpose:** Full Wasm function-body validator: opcode decode, stack typing, control-flow typing, feature gating, and structural checks.
- **Important symbols/config:** `maximumValuesOnStack`; `validateFunctionWithMaxStackValues`; `readMemArg`; `DecodeBlockType`; `valueTypeStack`/`controlBlockStack`; `valueTypeUnknown` for polymorphic-unreachable state; `SplitCallStack`.
- **Dependencies:** `api.CoreFeatures`, `experimental` tail-call/threads features, `leb128`, opcode/name tables, module declarations (`TypeSection`, globals/tables/memory, element/data sections).
- **Integration role:** Called from `Module.validateFunctions`; enforces spec-level soundness before execution engine compilation.
- **Risks:** High complexity/manual opcode matrix can hide edge-case bugs; feature-flag interactions (reference types, bulk memory, SIMD, atomics, tail call) are easy to regress; typo/wording issues in some errors indicate maintainability pressure.
- **Study notes:** The stack-limit + unknown-type model is the core to understand; then study per-opcode families (memory/control/call/misc/vector/atomic) and how they consume immediates and types.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/wasm/function_definition.go`
- **Purpose:** Builds and exposes function metadata (`api.FunctionDefinition`) for imported/defined/exported functions.
- **Important symbols/config:** `buildFunctionDefinitionsOnce` (guarded by `sync.Once` in `Module`), `FunctionDefinition` struct fields (`Functype`, names, import/export metadata, `goFunc`).
- **Dependencies:** `api`, `internalapi`, `wasmdebug.FuncName`, module name/name maps/export/import/type/code sections, `paramNames` helper from `module.go`.
- **Integration role:** Introspection surface used by API consumers and tests; bridges raw module sections to human-usable signatures/names.
- **Risks:** Lazy bulk init may do more work than needed; repeated export scan per function is O(F*E).
- **Study notes:** Function index space includes imports first; this file carefully preserves that indexing across all metadata.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/wasm/global.go`
- **Purpose:** Lightweight adapters exposing `GlobalInstance` as `api.Global` and `api.MutableGlobal`.
- **Important symbols/config:** `constantGlobal`, `mutableGlobal`, `Set(v)` mapping to `SetValue(v, 0)`.
- **Dependencies:** `api`, `internalapi`, `GlobalInstance` methods (`Value`, `String`, `SetValue`).
- **Integration role:** API boundary for host/user access to globals while preserving internal representation.
- **Risks:** `Set` only writes low 64-bit lane; correctness depends on caller/type discipline (fine for exposed API shape).
- **Study notes:** Split wrapper types encode mutability at type level.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/wasm/gofunc.go`
- **Purpose:** Reflection-based parsing and invocation bridge from Go host functions to Wasm ABI stack (`[]uint64`).
- **Important symbols/config:** `parseGoReflectFunc`, `kind` (context/module signature classification), `getTypeOf`, `callGoFunc`, wrappers `reflectGoFunction` / `reflectGoModuleFunction`.
- **Dependencies:** `reflect`, `context`, `math`, `api`.
- **Integration role:** Used by host-module assembly (`host.go`) to validate signatures and create callable trampolines.
- **Risks:** Reflection overhead; runtime panics on unexpected kinds in `callGoFunc`; unsupported error return type may surprise users.
- **Study notes:** Signature rules are strict: optional `context.Context`, optional `api.Module` only after context, scalar wasm-compatible params/results only.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/wasm/host.go`
- **Purpose:** Constructs in-memory host modules and normalizes host function declarations into module sections.
- **Important symbols/config:** `HostFunc`, `NewHostModule`, `addFuncs`, `maybeAddType`, `WithGoModuleFunc`.
- **Dependencies:** `api`, `wasmdebug`, `parseGoReflectFunc`, module section types.
- **Integration role:** Entry path for built-in and user host functions; populates `TypeSection`, `FunctionSection`, `CodeSection`, `ExportSection`, name metadata.
- **Risks:** Module ID uses pointer-derived bytes, intentionally preventing cross-instance compile-cache reuse for host modules; input maps require consistent `exportNames` ordering from caller.
- **Study notes:** `maybeAddType` deduplicates function signatures and enforces multi-value feature gate.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/wasm/instruction.go`
- **Purpose:** Canonical opcode/type/name registry for core, misc, SIMD, atomic, and tail-call instruction spaces.
- **Important symbols/config:** `Opcode*` constants, prefixed opcode spaces (`OpcodeMiscPrefix`, `OpcodeVecPrefix`, `OpcodeAtomicPrefix`), name lookup tables/functions (`InstructionName`, `MiscInstructionName`, etc.).
- **Dependencies:** Pure constants/maps; consumed heavily by validator, decoder, and diagnostics.
- **Integration role:** Single source of truth for binary opcode values and human-readable names.
- **Risks:** Large constant/maps can drift from spec or from validator support; missing map entries degrade errors/debug strings.
- **Study notes:** Feature-gated opcode families are explicitly documented here, making it a quick compatibility checklist.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/wasm/memory.go`
- **Purpose:** Runtime linear memory implementation (`api.Memory`) including growth, shared-memory behavior, and wait/notify for threads.
- **Important symbols/config:** `MemoryInstance`, page constants (`MemoryPageSize`, `MemoryLimitPages`), `Grow`, `Wait32/Wait64/Notify`, atomic slice-length updaters.
- **Dependencies:** `api`, `experimental.MemoryAllocator`, `ModuleEngine` (`MemoryGrown` callback), sync/atomic primitives, `wasmruntime` for panic sentinel.
- **Integration role:** Core mutable state for Wasm execution; bridges allocator policy, engine notifications, and guest-visible memory API.
- **Risks:** Shared-memory paths rely on unsafe+atomic header mutation and non-moving GC assumptions; concurrency correctness in waiter lifecycle is critical.
- **Study notes:** Growth behavior has three paths (allocator-backed, shared fixed-cap, append-based) and differs in cap/len update semantics.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/wasm/memory_definition.go`
- **Purpose:** Builds introspection metadata (`api.MemoryDefinition`) for imported/defined/exported memories.
- **Important symbols/config:** `BuildMemoryDefinitions`, `MemoryDefinition` struct (`importDesc`, `exportNames`, `memory` pointer), `ImportedMemories`, `ExportedMemories`.
- **Dependencies:** `api`, `internalapi`, module import/export/memory sections.
- **Integration role:** Compile-time metadata surface used by runtime/API consumers after validation.
- **Risks:** Assumes at-most-one module-defined memory; correct index mapping depends on import counting logic.
- **Study notes:** Import descriptors stored as fixed `[2]string` (module,name), minimizing extra struct allocation.

---

### FILE: `sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/wasm/module.go`
- **Purpose:** Central Wasm IR model plus module-wide validation and declaration/index utilities.
- **Important symbols/config:** `Module` struct sections; `Validate` pipeline; limits (`MaximumGlobals`, `MaximumFunctionIndex`, `MaximumTableIndex`); `AssignModuleID`; `AllDeclarations`; `validate*` helpers; core type aliases (`Index`, `ValueType`, `ExternType`).
- **Dependencies:** `api`, `experimental`, `leb128`, `ieee754`, `wasmdebug`, stdlib hashing/sync/io/sort.
- **Integration role:** Hub connecting decode output to validation, metadata building, and runtime instantiation (`buildGlobals`, `buildMemory`).
- **Risks:** Many invariants span sections (imports + local definitions); subtle spec-version/feature interactions; one error string in `AllDeclarations` says “table” where memory is intended (message-quality bug).
- **Study notes:** Best way to understand the subsystem is follow `Validate` order, then map each check to related helper files (`func_validation.go`, memory/table/global/export checks).

