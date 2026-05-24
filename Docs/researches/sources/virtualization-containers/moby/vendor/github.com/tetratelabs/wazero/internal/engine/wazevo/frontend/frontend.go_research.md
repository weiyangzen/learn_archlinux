# Research: sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/frontend/frontend.go

Source group: `group-034004-4faa7d607e82`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [frontend.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/frontend/frontend.go)
- **Purpose**
  - Defines `frontend.Compiler`, the per-module/per-function state holder for lowering Wasm into SSA.
  - Declares SSA signatures for Wasm functions plus runtime trampolines (memory grow/wait/notify, table grow, `ref.func`, memmove, termination check, listeners).
  - Initializes function-level lowering state and orchestrates entry-block setup (`LowerToSSA`).

- **Important symbols/configuration**
  - `Compiler` fields split into module-wide (`m`, `offset`, signature maps) and function-local state (`wasmFunctionBody`, locals/globals, memory vars, listener/source flags).
  - `declareSignatures(listenerOn)` computes signature IDs; listener mode changes ID spacing (`begin *= 3`).
  - `SignatureForWasmFunctionType` prepends implicit params: `executionContextPtr`, `moduleContextPtr`.
  - `declareNecessaryVariables` detects memory source (`MemorySection` vs imported memory), tracks `memoryShared`, declares global SSA vars and mutable-global index list.
  - Known-safe-bounds subsystem:
    - `recordKnownSafeBound`, `clearSafeBounds`, `resetAbsoluteAddressInSafeBounds`.
    - Block-end snapshots (`finalizeKnownSafeBoundsAtTheEndOfBlock`) and predecessor intersection (`initializeCurrentBlockKnownBounds`).

- **Dependencies / integration role**
  - Depends on `ssa.Builder` APIs, `wasm.Module` metadata, and `wazevoapi.ModuleContextOffsetData`.
  - Serves as the frontend control hub used by `lower.go` instruction lowering paths.

- **Risks**
  - Hard 64-bit assumption (`executionContextPtrTyp/moduleContextPtrTyp = I64`).
  - Signature ID arithmetic must stay consistent with all declared trampolines/listeners.
  - Safety-bound validity uses `bound > 0` sentinel; subtle if zero-length semantics ever matter.
  - Multiple-predecessor safe-bound merge intentionally drops absolute addresses; correctness depends on sealing/SSA dominance assumptions.

- **Study notes**
  - Good entry points: `Init` → `LowerToSSA` → `lowerBody`.
  - Track how `knownSafeBounds` is consumed in memory ops (`memOpSetup` in `lower.go`).

---

### [lower.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/frontend/lower.go)
- **Purpose**
  - Implements bytecode-to-SSA lowering for Wasm instructions via a large opcode dispatcher (`lowerCurrentOpcode`).
  - Manages Wasm stack machine simulation (`loweringState.values`) and structured control flow (`controlFrames`).
  - Emits SSA for scalar ops, control flow, calls, memory/table/data/element ops, SIMD (`OpcodeVecPrefix`), atomics, refs, tail calls.

- **Important symbols/configuration**
  - `loweringState`: `values`, `controlFrames`, `unreachable`, `unreachableDepth`, `pc`, temp br-table labels.
  - Control-frame kinds: function/loop/if(with|without else)/block; key for branch target arity (`brTargetArgNumFor`).
  - `needSourceOffsetInfo` maps Wasm PC to SSA source offsets.
  - `ensureTermination` injects `checkModuleExitCode` call on loop headers.
  - Memory/table safety:
    - `memOpSetup`, `atomicMemOpSetup`, `memAlignmentCheck`, `boundsCheckInMemory`, `boundsCheckInTable`, `boundsCheckInDataOrElementInstance`.
  - Call paths:
    - `prepareCall`, `prepareCallIndirect`, `lowerCall`, `lowerCallIndirect`, tail-call variants.
    - `storeCallerModuleContext` before host/import/trampoline interactions.
  - Post-call invalidation:
    - `reloadAfterCall` reloads memory base/len (if not shared) and mutable globals.

- **Dependencies / integration role**
  - Tight coupling to:
    - `ssa` instruction constructors and CFG API.
    - `wasm` opcode constants/decoding helpers.
    - `wazevoapi` offsets + exit codes + trampoline addresses.
    - `leb128` immediate decoding.
  - Core frontend execution engine: this file performs nearly all instruction semantics translation.

- **Risks**
  - Very large monolithic switch increases maintenance/error risk (especially PC increment and immediate parsing order).
  - Many `panic` paths assume prior Wasm validation; malformed/internal-state issues can still crash compilation.
  - Subtle unreachable-state transitions around nested control frames/`else`/`end`.
  - Shared-memory length loads use atomic 64-bit paths; correctness depends on runtime layout/ABI alignment.
  - Architecture-specific workaround (`runtime.GOARCH == "arm64"` in one SIMD conversion path) hints at backend divergence risk.
  - Tail-call lowering emits fallback return path; backend must reliably clean redundant paths.

- **Study notes**
  - Read in layers:
    1. `lowerBody` + control-flow opcodes (`block/loop/if/br/...`).
    2. Call pipeline (`prepare*`, `lower*Call*`, reload logic).
    3. Memory safety/caching (`memOpSetup` + known-safe-bound interaction from `frontend.go`).
    4. SIMD/atomic sections last (largest surface area).
  - Useful invariants: every opcode path must keep Wasm stack shape consistent with control frame expectations.

---

### [misc.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/frontend/misc.go)
- **Purpose**
  - Tiny helper mapping `wasm.Index` to `ssa.FuncRef` (`FunctionIndexToFuncRef`).

- **Important symbols/configuration**
  - `FunctionIndexToFuncRef(idx wasm.Index) ssa.FuncRef`.

- **Dependencies / integration role**
  - Bridges type systems between Wasm module indexing and SSA call references.
  - Used in direct call lowering path (`prepareCall` in `lower.go`).

- **Risks**
  - Minimal; correctness depends on shared assumption that function index space maps 1:1 to `ssa.FuncRef`.

- **Study notes**
  - Keep as explicit adapter to avoid scattering casts in lowering code.

---

### [sort_id.go](/home/sansha/Github/learn_archlinux/sources/virtualization-containers/moby/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/frontend/sort_id.go)
- **Purpose**
  - Utility sorter for `[]ssa.ValueID` used by safe-bound snapshot logic.

- **Important symbols/configuration**
  - `sortSSAValueIDs` uses `slices.SortFunc`.

- **Dependencies / integration role**
  - Supports deterministic, ordered intersection of known-safe-bound sets across CFG predecessors (`frontend.go`).

- **Risks**
  - Comparator uses `int(i)-int(j)`; typically fine for `ValueID` ranges here, but subtraction-style comparators can overflow in general.

- **Study notes**
  - Deterministic ordering is required for the linear multi-list intersection algorithm in `initializeCurrentBlockKnownBounds`.

