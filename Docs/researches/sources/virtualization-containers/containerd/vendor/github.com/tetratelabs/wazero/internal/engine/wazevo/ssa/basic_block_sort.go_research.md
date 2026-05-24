# Research: sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/ssa/basic_block_sort.go

Source group: `group-029000-2402bf0957cf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/vendor/github.com/tetratelabs/wazero/internal/engine/wazevo/ssa/basic_block.go`
- **Purpose:** Core CFG node model for SSA “block argument” form (params instead of PHI ops), instruction list ownership, predecessor/successor tracking, and block metadata (sealed, invalid, loop-header, dominator-tree links).
- **Important symbols/config:** `BasicBlock` interface; `basicBlock` struct fields (`params`, `preds`, `success`, `lastDefinitions`, `unknownValues`, `singlePred`, `loopNestingForestChildren`); `basicBlockIDReturnBlock`; `insertInstruction`, `addPred`, `validate`, `resetBasicBlock`.
- **Dependencies:** `Instruction`, `Builder`/`builder`, `Type`/`Value`, `wazevoapi.VarLength` and reset helpers.
- **Integration role:** Used by builder construction (`DefineVariable`, sealing, branch insertion) and by passes (loop detection/layout/dominator tree).
- **Risks:** Strict panics for CFG invariants; adding preds after `Seal` panics; duplicate non-`BrTable` edge panics. Correct pass ordering and branch-arg arity are critical.

### `.../ssa/basic_block_sort.go`
- **Purpose:** Deterministic sort for successor block slices.
- **Important symbols/config:** `sortBlocks` using `slices.SortFunc`; prioritizes return-block ordering and then `rootInstr.id`.
- **Dependencies:** `basicBlock`, Go `slices`.
- **Integration role:** Called by `passSortSuccessors` before dominator/RPO computation.
- **Risks:** Ordering policy is subtle (return blocks get priority); impacts DFS/RPO and thus downstream layout heuristics.

### `.../ssa/builder.go`
- **Purpose:** Main SSA construction engine and public API (`Builder`), including value/block/instruction allocation, variable definition lookup, SSA sealing, iteration, and debug formatting.
- **Important symbols/config:** `builder` pools (`basicBlocksPool`, `instructionsPool`, `varLengthPool`), `findValue` algorithm (sealed/incomplete CFG + placeholders), `Seal`, `InsertInstruction`, aliasing (`alias`, `resolveAlias`), pass-state flags (`donePreBlockLayoutPasses`, etc.).
- **Dependencies:** `wazevoapi` pools/varlength/map reset; `instructionReturnTypes`; block/instruction/value types; pass functions.
- **Integration role:** Frontend lowers into this builder; later passes optimize/layout/finalize; backend reads `ValuesInfo`, block order, dominators, source offsets.
- **Risks:** `findValue` recursion may overflow on extreme CFG depth (noted TODO); correctness depends on proper sealing and predecessor wiring; alias resolution must run before DCE/refcount-sensitive logic.

### `.../ssa/cmp.go`
- **Purpose:** Enum definitions for integer/float comparison conditions plus stringification and signedness helper.
- **Important symbols/config:** `IntegerCmpCond`, `FloatCmpCond`, `Signed()`, `String()` panic on invalid.
- **Dependencies:** Used by instruction constructors/formatters (`Icmp`, `Fcmp`, vector cmp variants).
- **Integration role:** Encodes compare semantics in compact immediates (`u1`) for backend lowering.
- **Risks:** Invalid enum values panic; ensure frontend/backend agree on condition encoding.

### `.../ssa/funcref.go`
- **Purpose:** Strongly-typed function reference ID for direct calls.
- **Important symbols/config:** `FuncRef` + `String()` (`f%d`).
- **Dependencies:** `Instruction.AsCall`, call formatting, backend call lowering.
- **Integration role:** Stable symbolic call target across SSA pipeline.
- **Risks:** None major; ID namespace consistency is external.

### `.../ssa/instructions.go`
- **Purpose:** SSA instruction schema, opcode universe, side-effect and return-type tables, constructors/accessors, branch/call helpers, and debug formatter.
- **Important symbols/config:** `Instruction` flat union fields (`u1/u2/v/v2/v3/vs/rValue/rValues`), `Opcode` enum, `instructionSideEffects`, `instructionReturnTypes`, many `AsX` constructors, `Format`, `BranchData`, `CallData`.
- **Dependencies:** `Type`, `Value`, `FuncRef`, `Signature`, `wazevoapi.Values/ExitCode`, builder alias/source-offset logic.
- **Integration role:** Canonical IR payload used by passes and backend lowering; side-effect table drives DCE and grouping; return-type table drives value allocation.
- **Risks:** High maintenance surface: every new opcode must be wired into side effects, return types, format, and stringer. Notable suspicious spots to verify:
  - `AsF32const` sets `typ = TypeF64` (likely bug).
  - `Format` for `OpcodeExtractlane` signedness check uses `i.u1 != 0` (index bits can misreport signedness).
  - Tail-call format branch checks `OpcodeCallIndirect` in tail-call case (likely typo).

### `.../ssa/pass.go`
- **Purpose:** Pass pipeline orchestration and core optimization passes (dead block, redundant phi/param elimination, nop elimination, DCE).
- **Important symbols/config:** `RunPasses` phase ordering; `passDeadBlockEliminationOpt`; `passRedundantPhiEliminationOpt`; `passDeadCodeEliminationOpt`; `passNopInstElimination`; `passSortSuccessors`.
- **Dependencies:** Builder iterators, dominator/RPO prerequisites, instruction side-effect metadata, alias resolution.
- **Integration role:** Converts raw SSA into cleaner, layout-ready CFG/IR with liveness/refcount metadata.
- **Risks:** Phase order is semantically critical; DCE assumes side-effect table completeness; redundant-phi loop can iterate many rounds on large CFGs.

### `.../ssa/pass_blk_layouts.go`
- **Purpose:** Block placement and critical-edge splitting for better fallthrough and stable post-layout CFG.
- **Important symbols/config:** `passLayoutBlocks`, `maybeInvertBranches`, `splitCriticalEdge`, `markFallthroughJumps`, `swapInstruction`.
- **Dependencies:** Dominator/RPO info, predecessor metadata, branch instruction mutation.
- **Integration role:** Produces final `reversePostOrderedBasicBlocks`, injects trampoline blocks, and sets fallthrough markers used by backend code emission.
- **Risks:** CFG surgery is fragile: predecessor info, branch arguments, and instruction links must stay consistent; branch inversion intentionally skips blocks with branch args.

### `.../ssa/pass_cfg.go`
- **Purpose:** CFG analyses: reverse-postorder discovery, immediate dominators, loop-header detection, loop nesting forest, dominator tree, and LCA sparse-table prep.
- **Important symbols/config:** `passCalculateImmediateDominators`, `calculateDominators` (Cooper et al. style), `subPassLoopDetection`, `passBuildLoopNestingForest`, `passBuildDominatorTree`, `dominatorSparseTree`.
- **Dependencies:** Sorted successors, valid/sealed CFG, `reversePostOrder` indices, block tree links (`child/sibling`).
- **Integration role:** Supplies dominance queries (`Idom`, `LowestCommonAncestor`) and loop hierarchy used by later lowering/optimization logic.
- **Risks:** Relies on consistent reachability and predecessor sets; sparse table/euler arrays assume proper sizing and reset; malformed CFG causes panics.

### `.../ssa/signature.go`
- **Purpose:** Function signature model for call/call-indirect type resolution.
- **Important symbols/config:** `Signature{ID, Params, Results, used}`, `SignatureID`, compact `String()` format (`sigX:paramTypes_resultTypes`, `v` for void).
- **Dependencies:** Builder signature registry and instruction return-type inference for call opcodes.
- **Integration role:** Call instructions carry `SignatureID`; builder resolves to concrete result types during insertion.
- **Risks:** Missing signature registration leads to panic in call return-type resolution.

### `.../ssa/ssa.go`
- **Purpose:** Package-level design contract and algorithm references.
- **Important symbols/config:** Documentation of block-argument SSA choice and paper reference for SSA construction.
- **Dependencies:** Conceptual alignment for `findValue`/sealing implementation.
- **Integration role:** Explains why code uses params/args rather than explicit PHI nodes.
- **Risks:** None runtime; important for maintainers to interpret terminology correctly.

### `.../ssa/type.go`
- **Purpose:** IR type system and SIMD lane taxonomy.
- **Important symbols/config:** `Type` enum (`I32`, `I64`, `F32`, `F64`, `V128`), helpers (`IsInt`, `IsFloat`, `Bits`, `Size`), `VecLane` enum/stringer.
- **Dependencies:** Instruction constructors/formatting, value encoding, extension and vector ops.
- **Integration role:** Central type metadata across SSA construction, validation, and backend lowering.
- **Risks:** Panics on invalid enum values; adding new types requires broad table and constructor updates.

### `.../ssa/vs.go`
- **Purpose:** Encoded identities for source variables and SSA values, including packed type and producer-instruction metadata.
- **Important symbols/config:** `Variable` (top 4 bits store type), `Value` (type in high 4 bits, instruction ID bits 32–59), `ValueInvalid`, `Values` alias (`VarLength[Value]`), formatting helpers with annotations/refcount display.
- **Dependencies:** Builder allocation/lookup, instruction producer mapping, `wazevoapi.VarLength`.
- **Integration role:** Lightweight packed representation enabling fast identity/type access without extra structs.
- **Risks:** Bit-packing limits (variable count, instruction ID range); incorrect packing/typing silently corrupts SSA semantics.

