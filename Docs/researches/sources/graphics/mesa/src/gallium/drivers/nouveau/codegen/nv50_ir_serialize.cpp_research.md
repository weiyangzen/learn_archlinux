# Research: sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/nv50_ir_serialize.cpp

Source group: `group-021078-48bad2bd01e9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/nv50_ir_peephole.cpp`

- **Purpose:** Main SSA/post-RA peephole optimization pipeline for Nouveau NV50 IR. Defines many local passes and pass ordering in `Program::optimizeSSA` and `Program::optimizePostRA`.
- **Important symbols/config:**
  - Instruction helpers: `Instruction::isNop()`, `Instruction::isDead()`, equality checks for CSE.
  - Core passes: `CopyPropagation`, `MergeSplits`, `LoadPropagation`, `IndirectPropagation`, `ConstantFolding`, `ModifierFolding`, `AlgebraicOpt`, `LateAlgebraicOpt`, `Split64BitOpPreRA`, `MemoryOpt`, `FlatteningPass`, `PostRaLoadPropagation`, `LocalCSE`, `GlobalCSE`, `DeadCodeElim`.
  - Pass gating macro: `RUN_PASS(level, pass, method)` uses optimization level thresholds.
- **Dependencies:**
  - IR core (`nv50_ir.h`), target capability queries (`nv50_ir_target.h`), builder utilities (`nv50_ir_build_util.h`), util math helpers (`u_math.h`).
  - Heavy reliance on target hooks like `isOpSupported`, `insnCanLoad`, `insnCanLoadOffset`, `mayPredicate`.
- **Integration role:** Central mid-end + late optimization stage between SSA construction and final codegen/scheduling; transforms IR to target-friendly forms (XMAD lowering patterns, predication flattening, memory coalescing, constant folding).
- **Risks/edge cases:**
  - Correctness depends on many target-specific constraints (immediate encodings, commutativity exceptions, XMAD flags, locked/unlocked load/store semantics).
  - `MemoryOpt` alias assumptions are conservative but explicitly note imperfect overlap modeling for some image/buffer cases.
  - Some rewrites are architecture-conditional and could regress on new chipsets if capability checks drift.
- **Study notes:** Read pass order first (`optimizeSSA`, `optimizePostRA`), then trace high-impact passes: `ConstantFolding`, `AlgebraicOpt`, `MemoryOpt`, `FlatteningPass`. Many optimizations intentionally re-run (`DeadCodeElim`, `LocalCSE`) to clean up new opportunities.

---

### `sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/nv50_ir_print.cpp`

- **Purpose:** Human-readable IR/debug output layer with ANSI color support and structured dump helpers for program metadata.
- **Important symbols/config:**
  - Text rendering tables: `operationStr`, `DataTypeStr`, `CondCodeStr`, semantic/subop string tables.
  - Formatting methods: `Modifier::print`, `LValue::print`, `ImmediateValue::print`, `Symbol::print`, `Instruction::print`.
  - Pass-based dumping: `PrintPass` (`visit(Function/BasicBlock/Instruction)`), wired via `Function::print()` and `Program::print()`.
  - Runtime color switch: `NV50_PROG_DEBUG_NO_COLORS`.
  - External info dumper: `nv50_ir_prog_info_out_print(...)`.
- **Dependencies:** IR object model + target/driver headers; debug logging macro path via `INFO`.
- **Integration role:** Diagnostics and developer introspection for IR and output metadata, used across compilation stages.
- **Risks/edge cases:**
  - `nv50_ir_prog_info_out_print` emits JSON-like text with formatting inconsistencies (e.g., commas/newlines), so output is debugging-oriented, not strict JSON.
  - String tables must stay aligned with enums (`STATIC_ASSERT` only used for some arrays).
- **Study notes:** Useful for understanding IR invariants quickly; compare output before/after peephole/RA to validate transformations.

---

### `sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/nv50_ir_ra.cpp`

- **Purpose:** Register allocation subsystem for NV50 IR, including live analysis, constraint insertion, graph-coloring allocation, coalescing, and spill code insertion.
- **Important symbols/config:**
  - `RegisterSet`: bitset-backed occupancy model per register file, file-unit conversions, max tracking.
  - `RegAlloc` orchestration:
    - `PhiMovesPass` (critical-edge splitting + phi move insertion),
    - live sets/intervals (`buildLiveSets`, `BuildIntervalsPass`),
    - `InsertConstraintsPass` (texture/load/store/union/split/merge hardware register-shape constraints).
  - `GCRA`: interference graph, coalescing (`JOIN_MASK_*`), simplify/select phases, spill candidate scoring.
  - `SpillCodeInserter`: materializes spill/unspill through local memory or cross-file CVT/moves.
  - Entry point: `Program::registerAllocation()`.
- **Dependencies:** IR CFG/SSA structures, target capability/layout APIs, architecture-specific texture constraints across NV50→GV100+ families.
- **Integration role:** Late core backend phase turning SSA virtual values into concrete physical registers while respecting target encoding/hazard constraints.
- **Risks/edge cases:**
  - Complex target-specific texture argument packing and constraint moves are fragile if opcode formats evolve.
  - Coalescing forces across compound/fixed regs can create subtle constraints; code has guarded/forced paths.
  - Spill retry loop is bounded; comments note limitations for repeated retries with spill-slot range fixups.
- **Study notes:** Best reading path: `execFunc()` pipeline, then `InsertConstraintsPass`, then `GCRA::allocateRegisters`, then `SpillCodeInserter::run`.

---

### `sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/nv50_ir_sched_gm107.h`

- **Purpose:** Declaration of GM107 scheduler scoreboarding/dependency-barrier calculation pass.
- **Important symbols/config:**
  - `SchedDataCalculatorGM107` pass with per-BB scoreboard state.
  - `RegScores` tracks read/write readiness for GPR (`r[256]`), predicate (`p[8]`), flags (`c`), with rebasing and max-merging helpers.
  - Scheduling emission helpers: yield/stall/reuse and dep-bar fields (`emit*`, `get*`).
  - Barrier analysis hooks: `insertBarriers`, `needRdDepBar`, `needWrDepBar`.
- **Dependencies:** `Pass`, `Instruction`, `TargetGM107` types from IR/target headers.
- **Integration role:** Backend scheduling metadata computation for Maxwell-family codegen timing and hazard mitigation.
- **Risks/edge cases:** Header-only declaration here; correctness hinges on matching implementation and on fixed-size assumptions (`256` GPR, `8` predicate regs) aligning with hardware model.
- **Study notes:** Pair with corresponding `.cpp` implementation to understand actual latency model and dependency-bar decisions.

---

### `sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/nv50_ir_serialize.cpp`

- **Purpose:** Binary serialization/deserialization of `nv50_ir_prog_info` and `nv50_ir_prog_info_out` (including code, reloc/fixup metadata, shader IO/props, NIR payload).
- **Important symbols/config:**
  - API functions:
    - `nv50_ir_prog_info_serialize`
    - `nv50_ir_prog_info_out_serialize`
    - `nv50_ir_prog_info_out_deserialize`
  - `FixupApplyFunc` enum maps function pointers to serialized tags and back.
  - Uses `blob_write_*`, `blob_read_*`, `blob_copy_bytes`.
- **Dependencies:** Mesa blob utils, NIR serializer, driver/IR fixup/reloc structures and apply callbacks.
- **Integration role:** Persistence/cache transport boundary for compiled shader metadata and machine code.
- **Risks/edge cases:**
  - ABI/format stability risk: struct layout and function-tag enum ordering must remain synchronized across producer/consumer builds.
  - Deserializer allocates buffers (`MALLOC`, `CALLOC_VARIANT_LENGTH_STRUCT`) and trusts stream ordering; malformed blobs can fail assertions.
  - Function-pointer mapping is explicit and fails hard on unknown apply tags.
- **Study notes:** Treat this as a versioned binary contract; any new fixup apply function requires enum + serialize + deserialize updates.

---

### `sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/nv50_ir_ssa.cpp`

- **Purpose:** Conversion of pre-SSA NV50 IR into SSA, including dominator-tree/frontier computation and rename pass.
- **Important symbols/config:**
  - `DominatorTree` (Lengauer-Tarjan style) with `findDominanceFrontiers()`.
  - Pre-SSA analyses: `Function::buildLiveSetsPreSSA`, `buildDefSetsPreSSA`.
  - SSA conversion: `Function::convertToSSA()`.
  - `RenamePass` stack-based renaming, undefined value synthesis via `mkUndefined` (inserts `OP_NOP` defs at entry).
- **Dependencies:** CFG graph APIs (`Graph`, `BasicBlock`), IR Value/Instruction model, target-native register file mapping.
- **Integration role:** Foundational mid-end phase enabling downstream optimizations and register allocation assumptions.
- **Risks/edge cases:**
  - Phi insertion depends on dominance frontier + live-in pruning; CFG mutations later must preserve phi/source ordering rules.
  - Undefined use handling is explicit (`mkUndefined`) and may mask upstream IR construction issues if overused.
- **Study notes:** Read in algorithm order: live sets → dominators/frontiers → phi placement → rename DFS. This file sets invariants many later passes rely on.

