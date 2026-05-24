# Research: sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/nv50_ir_emit_gk110.cpp

Source group: `group-021074-908a237f2775`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/meson.build](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/meson.build)
- **Purpose:** Defines the `nouveau_codegen` static library build unit for the nv50 IR/codegen stack.
- **Important symbols/config:** `files_libnouveau_codegen` source list, `libnouveau_codegen` static library target, hidden symbol visibility, and `idep_nouveau_codegen` dependency exposing `nv50_ir_driver.h`.
- **Dependencies:** Include dirs (`inc_src`, `inc_include`, `inc_gallium`, `inc_gallium_aux`) and build deps (`dep_libdrm`, `idep_mesautil`, `idep_nir_headers`).
- **Integration role:** Aggregates frontend IR, lowering, RA, per-arch emitters/targets into one reusable codegen library consumed by Gallium Nouveau.
- **Risks:** Source-list drift (missing/new files), hidden symbols masking expected exports, dependency mismatch across Mesa subprojects.
- **Study notes:** Use this file as the map of codegen modules and architecture split (`nv50`, `nvc0`, `gm107`, `gv100`).

## [sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/nv50_ir.cpp](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/nv50_ir.cpp)
- **Purpose:** Implements core IR object behavior (values, instructions, program lifetime) plus C entrypoint `nv50_ir_generate_code`.
- **Important symbols/config:** `Modifier` composition, `ValueRef`/`ValueDef` use-def maintenance, `Instruction` source/def mutation helpers, `TexInstruction` target/format tables, `Program` allocator pools, and the pipeline in `nv50_ir_generate_code` (NIR import → legalize → SSA → optimize → RA → emit).
- **Dependencies:** `nv50_ir.h`, target interface (`Target::create/destroy`, legalize passes), driver ABI (`nv50_ir_prog_info*`), Mesa/NIR shader enums, util math helpers (`util_logbase2*`, power-of-two checks).
- **Integration role:** Runtime bridge from driver-provided shader info to final binary/metadata; centralizes IR semantics used by all passes and emitters.
- **Risks:** Manual ownership/list unlinking is invariant-heavy; many `assert`/type assumptions can hard-fail on malformed IR; format translation defaults to assert on unknown `pipe_format`; return-code path uses multiple negative codes with limited diagnostics.
- **Study notes:** Trace `nv50_ir_generate_code` first for end-to-end flow, then inspect `ValueRef::getImmediate`, `ValueDef::replace`, and instruction source index mutation (`moveSources`) for SSA/optimization correctness.

## [sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/nv50_ir.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/nv50_ir.h)
- **Purpose:** Master IR API: opcode/type enums, register files, modifiers, IR class declarations, CFG/function/program abstractions, and pass framework.
- **Important symbols/config:** `operation` enum, `NV50_IR_SUBOP_*` macro space, `DataType`/`DataFile`/`CondCode`, `Value` hierarchy, `Instruction` flags/fields, `TexInstruction` metadata, `BasicBlock`/`Function`/`Program`, `Pass`.
- **Dependencies:** Utility/graph infrastructure (`nv50_ir_util.h`, `nv50_ir_graph.h`), driver-facing defs (`nv50_ir_driver.h`), STL containers.
- **Integration role:** Contract shared across builders, optimization passes, architecture targets, emitters, and driver glue.
- **Risks:** Very macro-heavy subOp encoding with weak type safety; packed bitfields and implicit conventions can break silently; large enum surface increases mismatch risk between passes and emitters.
- **Study notes:** Keep a quick reference of `DataFile` semantics and `Instruction` flag bits; many lowering/legalization decisions depend on these exact fields.

## [sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/nv50_ir_bb.cpp](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/nv50_ir_bb.cpp)
- **Purpose:** Implements `Function`/`BasicBlock` lifecycle, instruction list manipulation, CFG split/relink operations, and generic `Pass` traversal.
- **Important symbols/config:** `insertHead/Tail/Before/After`, `remove`, `permuteAdjacent`, `splitBefore/After`, `initiatesSimpleConditional`, `Function::orderInstructions`, `Pass::run/doRun`.
- **Dependencies:** IR core (`nv50_ir.h`), graph edge typing and iterators.
- **Integration role:** Structural editing layer used by SSA, optimizations, and code emission ordering.
- **Risks:** Pointer/link invariants are strict (phi/entry/exit bookkeeping); split logic intentionally does not rebuild dom tree automatically; traversal behavior differs by `ordered`/`skipPhi` flags and can affect pass correctness.
- **Study notes:** When debugging CFG bugs, inspect block `phi/entry/exit` transitions and edge movement in `splitCommon`.

## [sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/nv50_ir_build_util.cpp](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/nv50_ir_build_util.cpp)
- **Purpose:** Provides high-level IR construction helpers for common instruction patterns, constants/symbols, flow ops, and post-RA 64-bit splitting.
- **Important symbols/config:** `mkOp*`, `mkLoad/mkStore`, `mkInterp/mkFetch`, `mkCmp/mkTex`, `mkSelect`, `mkSplit`, immediate intern table (`imms`), `mkSysVal/mkTSVal`, `split64BitOpPostRA`.
- **Dependencies:** IR classes plus utility helpers like `cloneShallow/cloneForward`, type sizing helpers, and target ABI assumptions for carry/flags.
- **Integration role:** Used by frontends/lowering passes to generate canonical IR while preserving use-def consistency.
- **Risks:** Immediate cache is bounded/open-addressed and may stop interning at load factor threshold; `split64BitOpPostRA` mutates live instructions with strong assumptions on op/source layout; several paths rely on asserts for unsupported forms.
- **Study notes:** For transformation work, prefer these constructors over manual `Instruction` wiring to avoid broken def/use links.

## [sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/nv50_ir_build_util.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/nv50_ir_build_util.h)
- **Purpose:** Declares `BuildUtil` API and inlines builder state management/insertion primitives.
- **Important symbols/config:** Stateful cursor (`bb`, `pos`, `tail`), `setPosition`, `insert`, scratch/SSA allocators, `mkBMov`, immediate hash helper, constant `NV50_IR_BUILD_IMM_HT_SIZE`.
- **Dependencies:** Depends on IR declarations/types from `nv50_ir.h`.
- **Integration role:** Thin convenience layer that standardizes how passes append/prepend around current instruction/block.
- **Risks:** Builder is mutable and context-sensitive; incorrect `setPosition` usage can insert into wrong block/order; hash function is simple and collision-prone by design.
- **Study notes:** Always verify `pos/tail` semantics before bulk insertion in transformation passes.

## [sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/nv50_ir_driver.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/nv50_ir_driver.h)
- **Purpose:** Driver/codegen ABI header defining shader input/output structs, chipset constants, debug flags, and public C API for compilation/fixups/serialization.
- **Important symbols/config:** `nv50_ir_prog_info`, `nv50_ir_prog_info_out`, varying/sysval structs, `NVISA_*_CHIPSET`, debug macros, `assignSlots` callback, serialization/deserialization APIs.
- **Dependencies:** Mesa shader enums, util macros/blob, NIR forward declarations.
- **Integration role:** Stable interface between Gallium/Nouveau driver and nv50 IR codegen pipeline.
- **Risks:** ABI layout compatibility is critical; conditional debug flags (`NDEBUG`) alter behavior visibility; opt-level note documents known NVK interaction risk at level 4 (MemoryOpt).
- **Study notes:** Treat this as the contract boundary; changes here require careful cross-component coordination and serialization version discipline.

## [sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/nv50_ir_emit_gk110.cpp](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/nv50_ir_emit_gk110.cpp)
- **Purpose:** GK110-specific machine code emitter translating nv50 IR instructions into Fermi/Kepler binary encodings.
- **Important symbols/config:** `CodeEmitterGK110`, encoding forms (`emitForm_21`, `emitForm_C`, `emitForm_L`), per-op emitters (`emitADD/MUL/TEX/LOAD/FLOW/...`), relocation/fixup hooks (`gk110_interpApply`, `gk110_selpFlip`), scheduler delay handling.
- **Dependencies:** `nv50_ir_target_nvc0.h`, `CodeEmitter`/`TargetNVC0`, IR op/type/modifier model, fixup/reloc infrastructure.
- **Integration role:** Final backend stage for GK110-class targets; consumes legalized, RA-assigned IR and emits instruction stream plus reloc/fixup metadata.
- **Risks:** Extensive hardcoded bitfield packing and ISA magic constants are fragile; many assert-based validity checks (bad for unexpected IR); control-flow PC-relative encoding depends on precise code size/alignment and optional issue-delay injection.
- **Study notes:** Start by learning the three encoding forms and predicate/immediate helpers, then follow `emitInstruction` dispatch to map each IR opcode to binary encoding logic.

