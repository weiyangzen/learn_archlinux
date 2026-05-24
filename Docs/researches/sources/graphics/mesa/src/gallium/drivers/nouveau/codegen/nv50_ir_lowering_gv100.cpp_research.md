# Research: sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/nv50_ir_lowering_gv100.cpp

Source group: `group-021076-27ca2e0f32fe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/nv50_ir_emit_nvc0.cpp`
- **Purpose:** Backend machine-code emitter for NVC0-class NVIDIA GPUs (and some GK10x paths), translating `nv50_ir::Instruction` into binary words plus reloc/fixup metadata.
- **Important symbols/configuration:**
  - `CodeEmitterNVC0` with core paths: `emitInstruction`, `getMinEncodingSize`, `prepareEmission`.
  - Encoding helpers: `emitForm_A/B/S`, `setImmediate*`, `emitPredicate`, `emitCondCode`, `emitLoadStoreType`, `emitCachingMode`.
  - Op-specific encoders: arithmetic (`emitFADD/FMUL/FMAD/...`), memory (`emitLOAD/STORE/ATOM/CCTL`), texture/surface (`emitTEX/TXQ/SU*`), control flow (`emitFlow/BAR`), warp ops (`emitSHFL/VOTE`).
  - Software scheduling path: `SchedDataCalculator`; enabled by `target->hasSWSched` and `writeIssueDelays`.
- **Dependencies:** `nv50_ir_target_nvc0.h` and core IR types (`Instruction`, `TexInstruction`, `FlowInstruction`, `DataType`, `CondCode`, file enums), target latency/dual-issue info, reloc/fixup plumbing.
- **Integration role:** Final codegen stage for NVC0-family targets selected by `TargetNVC0::getCodeEmitter`; consumes lowered/legalized IR and emits executable shader code.
- **Risks:**
  - Heavy reliance on `assert` for invariants; malformed/insufficiently lowered IR will fail hard.
  - Many architecture-generation conditionals (`GK104+`, `hasSWSched`) increase regression surface.
  - Bitfield packing is manual and dense; small mistakes silently corrupt binaries.
- **Study notes:** Trace one op end-to-end (`emitInstruction` switch → `emit*` helper → `emitForm_*` bit layout). Then study scheduler (`calcDelay/commitInsn/setDelay`) to understand encoded stall/dual-issue semantics.

---

### FILE: `sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/nv50_ir_from_nir.cpp`
- **Purpose:** Main NIR→NV50 IR conversion pipeline plus NIR preprocessing/lowering policy for Nouveau.
- **Important symbols/configuration:**
  - `Converter` class: builds CFG/IR (`visit` overloads for ALU/intrinsic/tex/CF), slot assignment (`assignSlots`), semantic/type/op mapping (`getOperation`, `getDType`, `convert(...)`).
  - Memory vectorization/legalization callbacks: `memVectorizeCb`, `getMemAccessSizeAlign`.
  - Pipeline driver: `Converter::run()` (NIR pass sequence, optimization loops, SSA conversion, info gather, IR emission).
  - Entry: `Program::makeFromNIR`.
  - Compiler options factory: `nvir_nir_shader_compiler_options` and chipset-specific static option objects.
- **Dependencies:** NIR APIs/passes, Mesa GLSL/TGSI semantic helpers, Nouveau IR builder/util/target interfaces, program info structs (`nv50_ir_prog_info`, `_out`).
- **Integration role:** Front door from Mesa’s common IR into Nouveau’s backend IR; establishes IO semantics, memory behavior, and legal op shapes expected by later lowering/legalization/emission.
- **Risks:**
  - Very large intrinsic/op switch surface; unsupported NIR ops assert/fail.
  - Subtle stage-specific IO/addressing logic (FS interpolation, tess/GS per-vertex paths, compact varyings).
  - Pass ordering is critical; reordering can break assumptions in converter and codegen.
- **Study notes:** Start with `run()` pass sequence, then `visit(nir_intrinsic_instr*)` and `visit(nir_tex_instr*)`, then slot assignment and system-value mapping for stage-specific behavior.

---

### FILE: `sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/nv50_ir_graph.cpp`
- **Purpose:** Generic graph implementation used by NV50 IR CFG/dataflow infrastructure.
- **Important symbols/configuration:**
  - `Graph`, nested `Node`/`Edge`, edge types (`TREE/FORWARD/BACK/CROSS`).
  - Mutation: `Node::attach/detach/cut`, `Edge::unlink`.
  - Traversal iterators: DFS (`DFSIterator`) and CFG order (`CFGIterator`).
  - Analysis helpers: `classifyEdges`, `reachableBy`, `findLightestPathWeight`.
- **Dependencies:** `nv50_ir_graph.h`, `nv50_ir.h`, utility stack/list/types.
- **Integration role:** Underpins `BasicBlock::cfg` traversal/classification used by scheduling, control-flow transforms, and pass iteration.
- **Risks:**
  - Manual intrusive edge lists are easy to misuse if invariants break.
  - `classifyEdges` walks both outgoing and incident edges; correctness depends on expected connectivity semantics.
  - Lifetime management is non-owning for node payloads (`data`), requiring external discipline.
- **Study notes:** Validate iterator behavior first (especially CFG iterator’s handling of CROSS/BACK), then inspect how passes consume edge classes.

---

### FILE: `sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/nv50_ir_graph.h`
- **Purpose:** Public interface for graph/edge/node abstractions and iterators.
- **Important symbols/configuration:**
  - `Graph::Edge::Type`, `EdgeIterator`, `Node::incidentCountFwd`, visitation sequencing (`visit`, `getSequence`).
  - Inline helpers for traversal (`outgoing`, `incident`, `parent`) and graph sequence management (`nextSequence`).
- **Dependencies:** `nv50_ir_util.h` iterator base/types; STL `vector`.
- **Integration role:** Contract consumed across passes/CFG operations; edge typing and iterator API shape pass algorithms.
- **Risks:** Header inlines expose low-level behavior directly; changes can subtly alter pass ordering/termination logic.
- **Study notes:** Keep `incidentCountFwd` semantics in mind; it is central to CFG iterator scheduling.

---

### FILE: `sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/nv50_ir_inlines.h`
- **Purpose:** Inline utility layer for IR typing, condition codes, classification predicates, and lightweight IR object methods.
- **Important symbols/configuration:**
  - Type/cond helpers: `reverseCondCode`, `inverseCondCode`, `typeSizeof`, `typeOfSize`, `isFloatType/isIntType/...`.
  - Op family checks: `isTextureOp`, `isSurfaceOp`, `isMemoryFile`.
  - IR convenience methods: `Instruction::asCmp/asFlow/asTex`, `Value::asImm/asSym/asLValue`, indirect/predicate accessors.
- **Dependencies:** Core enum/type definitions from NV50 IR headers.
- **Integration role:** Widely shared semantic glue used by converter, lowering, scheduler, and emitter.
- **Risks:** Small inline logic bugs propagate everywhere; `as*` classification ranges must stay in sync with enum layout.
- **Study notes:** Treat as semantic ground truth for type/file/op predicates before reading pass logic.

---

### FILE: `sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/nv50_ir_lowering_gm107.cpp`
- **Purpose:** GM107-era (Maxwell) lowering/legalization overrides on top of NVC0 lowering.
- **Important symbols/configuration:**
  - `GM107LegalizeSSA`: fixes/normalizes `PFETCH`, constant `LOAD`→`MOV`, `QUADON/QUADPOP` operand shaping.
  - `GM107LoweringPass`: rewrites unsupported/awkward ops:
    - manual TXD derivative quad dance (`handleManualTXD`),
    - derivative lowering via `SHFL+QUADOP` (`handleDFDX`),
    - `SUQ` rewrite to `TXQ` with handle logic and special MS/cube handling,
    - PFETCH/POPCNT transforms.
- **Dependencies:** `nv50_ir_target_nvc0.h`, build utilities, base `NVC0LoweringPass/NVC0LegalizeSSA`.
- **Integration role:** Chipset-specific adaptation layer ensuring emitted IR matches GM107 hardware capabilities/encoding expectations.
- **Risks:** Complex texture/quad rewrites are correctness-sensitive (lane behavior, array/shadow, cube normalization).
- **Study notes:** Compare `handleManualTXD` with NVC0 equivalent rationale; verify lane semantics and inserted `QUADON/QUADPOP` barriers.

---

### FILE: `sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/nv50_ir_lowering_gm107.h`
- **Purpose:** Declarations for GM107-specific lowering/legalization classes.
- **Important symbols/configuration:**
  - `GM107LoweringPass` (inherits `NVC0LoweringPass`) override points.
  - `GM107LegalizeSSA` (inherits `NVC0LegalizeSSA`) instruction-specific legalization hooks.
- **Dependencies:** `nv50_ir_lowering_nvc0.h`.
- **Integration role:** Registers GM107 pass specializations used by target-specific lowering pipeline.
- **Risks:** Minimal by itself; correctness depends on matching cpp implementations and base-class contracts.
- **Study notes:** Use as quick map of GM107-only transformations before diving into implementation.

---

### FILE: `sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/nv50_ir_lowering_gv100.cpp`
- **Purpose:** GV100-era (Volta+) legalization and lowering, extending GM107 behavior for newer ISA constraints/features.
- **Important symbols/configuration:**
  - `GV100LegalizeSSA` transforms: integer compare/select patterns, 64-bit add/mul-high decomposition, logic-op lowering to `LOP3_LUT`, shift lowering to `SHF`, explicit `WARPSYNC` before `SHFL`, flow and quad state handling.
  - `GV100LoweringPass` transforms: `EXTBF/INSBF` emulation sequences, integer-only CVT path (`handleI2I`), `PINTERP` expansion, `PRESIN` scaling, double min/max handling.
- **Dependencies:** Build util, target headers, GM107 legalization base.
- **Integration role:** Final ISA-conformance rewrites before emission on GV100+ chips, handling ops that changed semantics/support.
- **Risks:**
  - Multi-instruction replacements depend on precise flag/predicate behavior.
  - Comments note historical codegen mismatch concerns (e.g., IMNMX note), indicating fragile areas.
- **Study notes:** Audit `visit` switches for which ops are fully replaced vs adjusted; verify delete/reinsert behavior and predicate/FTZ propagation.

---

### FILE: `sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/nv50_ir_lowering_gv100.h`
- **Purpose:** Declarations for GV100-specific lowering and SSA legalization passes.
- **Important symbols/configuration:**
  - `GV100LoweringPass : Pass` with dedicated handlers (`handleDMNMX`, `handleEXTBF`, etc.).
  - `GV100LegalizeSSA : GM107LegalizeSSA` with per-op legalization handlers.
- **Dependencies:** `nv50_ir_lowering_gm107.h`.
- **Integration role:** Declares Volta-specific pass layer plugged into Nouveau backend pipeline.
- **Risks:** Header-only risk is low; primary concern is keeping handler set aligned with implementation and target ISA needs.
- **Study notes:** Use to quickly enumerate GV100-specific rewrite surface and inheritance boundaries.

