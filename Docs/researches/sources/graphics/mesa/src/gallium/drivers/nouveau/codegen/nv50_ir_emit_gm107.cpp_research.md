# Research: sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/nv50_ir_emit_gm107.cpp

Source group: `group-021075-18146970604b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/nv50_ir_emit_gm107.cpp`

- **Purpose:** Backend encoder for Maxwell GM107 (`CodeEmitterGM107`) plus a software scheduling/control-code pass (`SchedDataCalculatorGM107`) that fills per-instruction `sched` bits and optionally emits issue-delay bundles.
- **Important symbols/config:**
  - `CodeEmitterGM107::emitInstruction` dispatches almost all IR ops to `emit*` encoders.
  - Bitfield helpers: `emitField`, `emitGPR/PRED/SYS/ADDR/CBUF/IMMD`.
  - `writeIssueDelays = target->hasSWSched`; when enabled, inserts extra scheduling words and writes 21-bit control codes.
  - `prepareEmission(Program*)` adjusts BB/function binary sizes for scheduling bundle overhead (`sizeToBundlesGM107`).
  - Fixup hooks: `gm107_interpApply`, `gm107_selpFlip` via `addInterp`.
  - Scheduler core: barrier allocation (`insertBarriers`), scoreboard hazard tracking (`recordWr/checkRd`), reuse flags (`setReuseFlag`), stall/yield/barrier/reuse bit emitters.
- **Dependencies:** `nv50_ir_target_gm107.h`, `nv50_ir_sched_gm107.h`, IR classes (`Instruction`, `FlowInstruction`, `TexInstruction`, `CmpInstruction`, `Function`, `BasicBlock`, `Program`), util type helpers, reloc/fixup infrastructure.
- **Integration role:** Primary codegen path for GM107-class targets; target factory `TargetGM107::createCodeEmitterGM107` instantiates it and emission prep runs scheduling before binary layout finalization.
- **Risks/fragility:**
  - Heavy use of hardcoded bit positions/opcodes and `assert`; unsupported IR shapes fail hard.
  - Many op paths branch by source file (GPR/const/immediate); wrong legalization upstream can cause asserts.
  - Barrier allocation is local to BB with conservative cross-BB waits; correctness-focused but can over-stall.
  - Immediate encoding paths (`longIMMD`, F64 high-bit handling) are easy regression points.
- **Study notes:** Read in layers: generic field/modifier helpers → op-family emitters (flow, fp, int, mem, tex, su) → `emitInstruction` dispatch → scheduler pass and `prepareEmission` size adjustments.

---

## `sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/nv50_ir_emit_gv100.cpp`

- **Purpose:** Volta/Turing-era GV100 emitter (`CodeEmitterGV100`) for 128-bit instructions, reusing GM107 scheduler metadata (`nv50_ir_sched_gm107.h`) and writing `insn->sched` into instruction word 3.
- **Important symbols/config:**
  - Form-A abstraction (`FA_*` flags, `emitFormA*`) centralizes RRR/RRI/RRC/RIR/RCR variants and src modifier support.
  - `emitInstruction` maps IR ops to specialized encoders across control/fp/int/mem/tex/surface/misc.
  - `code[3]` post-write: `code[3] &= 0x000001ff; code[3] |= insn->sched << 9;`.
  - Chipset conditionals (`targ->getChipset() < 0x170`) change memory ordering/semantics encodings.
  - BB preparation removes redundant terminal branches to next block (`prepareEmission(BasicBlock*)`).
  - Interp fixups via `gv100_interpApply` / `gv100_selpFlip`.
- **Dependencies:** `nv50_ir_emit_gv100.h`, `nv50_ir_sched_gm107.h`, TargetGV100, Program driver info (`prog->driver->io.auxCBSlot`), IR instruction subclasses.
- **Integration role:** Main emitter for GV100+ targets; schedules with existing GM107 scheduler logic, then emits fixed 16-byte instructions.
- **Risks/fragility:**
  - Several `assert(0)` / `XXX` gaps (e.g., some integer/logical forms, some predicate/CC extensions, partial immediate surface handle path).
  - BAR on `chipset >= 0x170` intentionally replaced with NOP due noted illegal param behavior.
  - Correctness depends on upstream lowering to supported op shapes (unsupported branches degrade to `emitNOP`).
- **Study notes:** Focus first on `emitFormA` selection logic and per-family emitters; then inspect chipset-specific ordering bits and final scheduling field packing.

---

## `sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/nv50_ir_emit_gv100.h`

- **Purpose:** Declaration and inline encoding utilities for GV100 emitter, including bit packing, predicate defaults, operand encoders, and method surface for all opcode families.
- **Important symbols/config:**
  - `emitInsn` initializes 128-bit instruction and default predicate encoding.
  - `emitField` writes arbitrary bit ranges, including 64-bit boundary crossing across `code[0..3]`.
  - Inline modifier/system/register helpers: `emitABS/NEG/NOT/SAT/RND/FMZ/PDIV/O/P`, `emitSYS`, `emitBTS`, `emitGPR`, `emitPRED`, `emitCBUF`, `emitIMMD`, `emitADDR`.
  - Declares all `emit*` functions used by `emitInstruction` in `.cpp`.
- **Dependencies:** `nv50_ir_target_gv100.h` and shared IR/storage abstractions from base emitter hierarchy.
- **Integration role:** Contract + low-level encoding primitives for `nv50_ir_emit_gv100.cpp`; centralizes semantics of field placement and operand encoding.
- **Risks/fragility:**
  - Bit-packing relies on reinterpret-casting `code` words as `uint64_t`; sensitive to layout/aliasing assumptions.
  - Many helpers assert on unsupported modifier/file/type combinations; legalization errors surface here first.
  - `emitIMMD` special-cases F64 by taking upper 32 bits only.
- **Study notes:** Treat this as the canonical bit-layout reference for GV100. Most `.cpp` emitters are straightforward compositions of these inlines.

---

## `sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/nv50_ir_emit_nv50.cpp`

- **Purpose:** Legacy NV50/Tesla emitter (`CodeEmitterNV50`) with mixed 4-byte/8-byte encodings, multiple instruction forms, and extensive per-op specialized encoding.
- **Important symbols/config:**
  - Form builders: `emitForm_MAD`, `emitForm_ADD`, `emitForm_MUL`, `emitForm_IMM`.
  - Operand/file routing: `setSrcFileBits`, `setSrc`, `setDst`, `setImmediate`, address register helpers.
  - Condition/flag handling: `emitCondCode`, `emitFlagsRd`, `emitFlagsWr`.
  - Type/rounding/load-store helpers: `emitLoadStoreSize*`, `roundMode_*`.
  - Control-flow emission: `emitFlow`, plus `emitPRERETEmu` relocation handling.
  - Size policy: `getMinEncodingSize` and late widening via `makeInstructionLong`; exit compaction via `replaceExitWithModifier`.
- **Dependencies:** `nv50_ir.h`, `nv50_ir_target_nv50.h`, reloc/fixup infra, target op metadata (`Target::OpInfo`, `operationSrcNr`), shader stage (`Program::Type`) for addressing modes.
- **Integration role:** NV50 backend codegen chosen by `TargetNV50::getCodeEmitter`; also mutates final CFG encoding details (exit replacement) during emission prep.
- **Risks/fragility:**
  - Very dense legacy encoding logic with stage-specific branches (fragment/geometry/compute).
  - Numerous assumptions that problematic ops were lowered beforehand; unsupported cases return errors.
  - Instruction resizing and epilogue-exit rewriting alter block sizes/positions late; relocation-sensitive.
- **Study notes:** Start with form/operand plumbing and `getMinEncodingSize`, then inspect op emitters by family. The control-flow and late-size-adjustment logic is key for understanding final binary layout correctness.

