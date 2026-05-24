# Research: sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/frontend/frontend.go

Source group: `group-028999-7303a5412f13`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `frontend.go`
**Purpose**
- Defines `Compiler`, the long-lived frontend state that lowers one validated Wasm function at a time into wazevo SSA.
- Owns module-level setup (signature declaration, offsets, feature flags) plus per-function lowering state reset/init.

**Important symbols/configuration**
- `Compiler` fields split into module-scope (`m`, `offset`, signature caches, `ensureTermination`) and function-scope (`wasmFunction*`, locals/globals vars, memory flags, `loweringState`).
- Signature plumbing:
- `declareSignatures` builds SSA signatures for all Wasm function types plus runtime trampolines (`memoryGrowSig`, `tableGrowSig`, `refFuncSig`, `memoryWait*`, `memoryNotify`, `memmove`, listener before/after).
- `SignatureForWasmFunctionType` always prepends two implicit params: `executionContextPtr` and `moduleContextPtr` (`TypeI64` each).
- Lowering entrypoints:
- `Init(...)` resets builder/state for a specific function.
- `LowerToSSA()` creates entry block, binds implicit params + Wasm params/locals, declares memory/global vars, then delegates body lowering.
- Safety-bound cache for memory access optimization:
- `knownSafeBound`, `recordKnownSafeBound`, `clearSafeBounds`, block-end snapshot/intersection (`finalizeKnownSafeBoundsAtTheEndOfBlock`, `initializeCurrentBlockKnownBounds`).
- Type conversion helpers: `WasmTypeToSSAType`, `declareWasmGlobal`, block param helper.

**Dependencies**
- `ssa` builder/instruction/value/block APIs.
- `wasm` module metadata, value/function types.
- `wazevoapi` module-context offsets and var-length pools.
- `bytes` reader for block-type decoding support paths.

**Integration role**
- Core frontend coordinator used by lowerer methods in `lower.go`.
- Pre-declares all call signatures expected by backend/runtime trampolines so lowering can emit direct/indirect calls consistently.

**Risks**
- Hard 64-bit assumption (`executionContextPtrTyp`, refs-as-`I64`) limits portability.
- Uses `panic("TODO...")` on unhandled Wasm types, so future type additions can fail hard.
- Known-safe-bound bookkeeping is subtle; incorrect invalidation could miscompile bounds checks.

**Study notes**
- Read `LowerToSSA` first, then `declareNecessaryVariables`, then safe-bound lifecycle functions.
- Pay attention to listener signature ID layout; IDs are offset by type-section length and listener mode.

---

## `lower.go`
**Purpose**
- Implements opcode-by-opcode lowering from Wasm bytecode stream to SSA IR, including control flow, calls, memory/table ops, SIMD, atomics, and runtime trap exits.

**Important symbols/configuration**
- `loweringState`:
- Virtual Wasm operand stack (`values`), control stack (`controlFrames`), `pc`, unreachable-mode tracking, temporary `br_table` storage.
- Control-flow model:
- `controlFrame{kind, blk, followingBlock, blockType, originalStackLenWithoutParam, clonedArgs}`.
- Handles `block/loop/if/else/end/br/br_if/br_table/return/unreachable` and SSA block sealing.
- Main dispatcher:
- `lowerCurrentOpcode()` is the central switch; reads immediates (`readI32u`, `readMemArg`, etc.), emits SSA instructions, and advances `pc`.
- Function calls:
- `prepareCall`/`lowerCall` for direct/imported calls.
- `prepareCallIndirect`/`lowerCallIndirect` for table-based calls with null/type checks.
- Tail-call forms lowered with fallback return path (`lowerTailCallReturnCall*`).
- Memory/table/data/element operations:
- `memOpSetup` performs bounds checks and reuses known-safe-bound cache.
- `atomicMemOpSetup` adds alignment checks (`memAlignmentCheck`).
- Bulk ops lower to `memmove` trampoline (`callMemmove`), plus table/data/element helpers.
- State invalidation after calls:
- `reloadAfterCall` reloads memory base/len (if needed) and mutable globals.
- Listener integration:
- `callListenerBefore` at function entry, `callListenerAfter` before returns/jumps to return block (if enabled).
- Termination check:
- `ensureTermination` inserts periodic loop-exit-code trampoline check on loop headers.

**Dependencies**
- `ssa` for IR construction and atomic/SIMD/vector ops.
- `wasm` opcodes/types/decoder utilities.
- `wazevoapi` exit codes, execution-context/module-context offsets.
- `leb128`, `encoding/binary`, `math`, `runtime` for immediate decoding and arch-specific handling.

**Integration role**
- This is the concrete translation engine called by `Compiler.LowerToSSA`.
- Encodes runtime contract details (trap exit codes, trampoline addresses, module context layout) expected by wazevo backend/runtime.

**Risks**
- Large manual opcode switch is regression-prone when Wasm spec/features expand.
- Many `panic` paths for unsupported/unknown ops and decode failures; assumes prior validation.
- Correctness depends on precise `pc` increments around prefixed opcodes/immediates.
- Memory safety optimization cache must be invalidated on memory-base change (`reloadMemoryBaseLen`); missing invalidation would be dangerous.
- Architecture-specific branch (`runtime.GOARCH == "arm64"`) indicates backend nuance that can drift.

**Study notes**
- Trace one function through: `lowerBody` -> `lowerCurrentOpcode` -> helper emitters.
- For control flow, focus on `switchTo`, `insertJumpToBlock`, and control-frame push/pop behavior.
- For safety/traps, inspect `memOpSetup`, `boundsCheck*`, and `AsExitIfTrueWithCode` usage patterns.

---

## `misc.go`
**Purpose**
- Tiny helper mapping Wasm function index to SSA function reference.

**Important symbols/configuration**
- `FunctionIndexToFuncRef(idx wasm.Index) ssa.FuncRef` is a direct cast.

**Dependencies**
- `ssa.FuncRef`, `wasm.Index`.

**Integration role**
- Used by call lowering paths to form direct-call references.

**Risks**
- Assumes index-space mapping between module function indices and SSA `FuncRef` remains identity.

**Study notes**
- Minimal file; value is semantic naming rather than logic.

---

## `sort_id.go`
**Purpose**
- Utility to sort SSA value IDs deterministically.

**Important symbols/configuration**
- `sortSSAValueIDs(IDs []ssa.ValueID)` uses `slices.SortFunc` and integer difference comparator.

**Dependencies**
- Go `slices` package.
- `ssa.ValueID`.

**Integration role**
- Used by known-safe-bound snapshotting in `frontend.go` so predecessor-intersection logic can run on sorted ID lists.

**Risks**
- Comparator uses subtraction cast to `int`; practically safe for small IDs, but subtraction comparators can be fragile in general.

**Study notes**
- Behavior is simple but important for correctness of block-merge bound intersection.

