# Research: sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/nv50_ir_target_gm107.cpp

Source group: `group-021079-252efb98d3a6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/nv50_ir_target.cpp`
- **Purpose:** Core target-independent backend glue: target factory selection, code emission sizing/layout, binary emission, relocation/fixup table creation, and C ABI entrypoints for driver-side patching.
- **Important symbols/config:** `Target::operationSrcNr`, `Target::operationClass`, `Target::create()` chipset dispatch, `CodeEmitter::prepareEmission(*)`, `Program::emitBinary()`, `RelocEntry::apply()`, `nv50_ir_relocate_code()`, `nv50_ir_apply_fixups()`.
- **Dependencies:** IR types (`Program`, `Function`, `BasicBlock`, `Instruction`) from `nv50_ir.h`; target subclasses via `getTarget*`; memory/debug macros (`MALLOC`, `REALLOC`, `INFO`, `ERROR`).
- **Integration role:** Central bridge between legalized IR and final machine code buffer; also exposes runtime patch hooks consumed by Nouveau driver.
- **Risks:** emission prep mutates BB layout and may delete branch instructions; scheduling-size adjustment logic is architecture-coupled (`hasSWSched`); relocation/fixup APIs assume non-null valid blobs and trusted counts.
- **Study notes:** Understand the 4-byte/8-byte packing heuristics and odd-short-instruction handling first; that drives `binPos/binSize` correctness for all later emitters.

## `sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/nv50_ir_target.h`
- **Purpose:** Defines backend target abstraction and shared emission/relocation/fixup data structures.
- **Important symbols/config:** `Target` virtual contract (`insnCanLoad`, `isOpSupported`, `getFileSize`, `runLegalizePass`, etc.), `Target::OpInfo`, `OpClass`, `CodeEmitter`, `RelocEntry/RelocInfo`, `FixupEntry/FixupInfo/FixupData`.
- **Dependencies:** `nv50_ir.h` core IR enums/types; all architecture-specific targets inherit this.
- **Integration role:** Primary API boundary between generic optimization/legalization passes and per-GPU encoding rules/capabilities.
- **Risks:** bitfield-packed `FixupEntry` (`loc:20`) hard-limits shader instruction index; `entry[0]` flexible-array style requires strict allocation discipline.
- **Study notes:** `OpInfo` is the canonical per-op capability matrix; most target behavior differences reduce to how each subclass initializes/queries it.

## `sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/nv50_ir_target_gm107.cpp`
- **Purpose:** Maxwell (GM107+) target specialization over NVC0-era base.
- **Important symbols/config:** `TargetGM107::isOpSupported`, `isReuseSupported`, `isBarrierRequired`, latency/read-latency tables, `isCS2RSV`, `runLegalizePass` stage routing.
- **Dependencies:** `nv50_ir_target_gm107.h`, `nv50_ir_lowering_gm107.h`, builtins blob `lib/gm107.asm.h`, inherited NVC0 legalization (`NVC0LegalizePostRA`).
- **Integration role:** Supplies Maxwell-specific scheduling/resource constraints and legalizer pipeline, while reusing much of NVC0 infrastructure.
- **Risks:** several TODO-level heuristics (`canDualIssue` always false, coarse latency constants) may leave performance on table; barrier classification completeness is critical for correctness.
- **Study notes:** Reuse-cache and barrier decisions are the key Maxwell additions; compare against NVC0 behavior when debugging stalls/hazards.

## `sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/nv50_ir_target_gm107.h`
- **Purpose:** Declares GM107 target subclass interface.
- **Important symbols/config:** overrides for emitter creation, legalization, builtins, op/load/scheduling capability queries.
- **Dependencies:** inherits `TargetNVC0` from `nv50_ir_target_nvc0.h`.
- **Integration role:** Compile-time contract for Maxwell backend pieces (`createCodeEmitterGM107`, legalizer passes).
- **Risks:** correctness depends on cpp-side overrides staying aligned with inherited defaults.
- **Study notes:** Minimal header; behavior is primarily in `.cpp` plus inherited NVC0 code.

## `sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/nv50_ir_target_gv100.cpp`
- **Purpose:** Volta (GV100/Turing path) specialization with its own op-info mapping and emitter/legalization path.
- **Important symbols/config:** `TargetGV100::initOpInfo`, local `opInfo_*` tables + `getOpInfo(Instruction*)`, `isModSupported`, `insnCanLoad`, `isSatSupported`, `runLegalizePass`, `getCodeEmitter` (`CodeEmitterGV100`), workaround builtin blob.
- **Dependencies:** `nv50_ir_target_gv100.h`, `nv50_ir_lowering_gv100.h`, `nv50_ir_emit_gv100.h`, inherited GM107/NVC0 logic.
- **Integration role:** Adapts generic NV50 IR ops to Volta ISA forms via explicit op-selection table and legality checks.
- **Risks:** many `XXX`/hardcoded paths (e.g., builtin workaround, `JOIN`/`JOINAT` handling) indicate known technical debt; unsupported mapping returns `NULL` in `getOpInfo` relies on caller robustness.
- **Study notes:** This file is effectively the ISA selection layer for GV100; tracing `getOpInfo` switch is the fastest way to understand encoding choice per IR op/type/file combo.

## `sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/nv50_ir_target_gv100.h`
- **Purpose:** Declares GV100 subclass API.
- **Important symbols/config:** overrides for Volta emitter, legalization, operand/mod/sat/load support.
- **Dependencies:** inherits GM107 target (`nv50_ir_target_gm107.h`).
- **Integration role:** Header contract connecting GV100 lowering + emitter with shared target framework.
- **Risks:** declares `initProps(...)` private helper not visible in provided cpp implementation (possible dead/deferred API).
- **Study notes:** Real differentiation lives in `initOpInfo` and mapping logic in `.cpp`.

## `sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/nv50_ir_target_nv50.cpp`
- **Purpose:** Original NV50-class target implementation (pre-Fermi) with legacy encoding constraints and driver IO mapping.
- **Important symbols/config:** `initOpInfo` with `_initProps`, `insnCanLoad` mode matrix, `isOpSupported` feature gating by chipset, `parseDriverInfo` + sysval location recording, file size/unit tables.
- **Dependencies:** `nv50_ir_target_nv50.h`, TGSI/system-value enums (`pipe/p_shader_tokens.h`), base `Target`.
- **Integration role:** Defines oldest hardware semantics, address spaces, and restrictions that legalization/scheduling must honor.
- **Risks:** very constraint-heavy `insnCanLoad` and indirect addressing rules are brittle; many ops hard-disabled (e.g., `OP_EXIT`, `OP_MEMBAR`, `OP_XMAD`) so pass ordering must lower around them.
- **Study notes:** For NV50 bugs, inspect `mode` encoding in `insnCanLoad` first; many “can’t encode” failures originate there.

## `sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/nv50_ir_target_nv50.h`
- **Purpose:** Declares NV50 target class and NV50-specific state.
- **Important symbols/config:** overrides for legality/predicate/sat/scheduling/file/sysval behavior; private `sysvalLocation[]` and `wposMask`.
- **Dependencies:** base `nv50_ir_target.h`.
- **Integration role:** Interface tying legacy NV50 backend logic into generic compile pipeline.
- **Risks:** internal sysval state must be initialized via `parseDriverInfo` before address queries are reliable.
- **Study notes:** Header is straightforward; most complexity is in cpp legality checks.

## `sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/nv50_ir_target_nvc0.cpp`
- **Purpose:** Fermi/Kepler/Maxwell-base target implementation and capability model used by multiple newer subclasses.
- **Important symbols/config:** builtin code/offset selection (`gf100/gk104/gk110`), op property tables (`_initProps*`), `initOpInfo`, `insnCanLoad` immediate/const/xmad constraints, `getFileSize` thread-dependent GPR budget, `canDualIssue`, latency/throughput models.
- **Dependencies:** `nv50_ir_target_nvc0.h`, embedded builtins headers, base `Target`.
- **Integration role:** Core mid-generation target baseline; GM107 and GV100 inherit and override selective behavior.
- **Risks:** many heuristics/tables are approximate; encoding legality for immediates/const buffers is highly opcode/subop-specific and easy to regress.
- **Study notes:** `initProps` + `insnCanLoad` together explain most “why this source form is rejected” cases.

## `sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/nv50_ir_target_nvc0.h`
- **Purpose:** Declares NVC0 target API, builtins constants, and scheduling helper declaration.
- **Important symbols/config:** `NVC0_BUILTIN_*` ids, emitter factory methods (`createCodeEmitterNVC0/GK110`), legality and perf-query overrides, `calculateSchedDataNVC0`.
- **Dependencies:** base `nv50_ir_target.h`.
- **Integration role:** Shared interface layer for NVC0-family compilation and architecture-specific emitters.
- **Risks:** large virtual surface; mismatches between declaration and subclass overrides can silently fall back to less-specific behavior.
- **Study notes:** useful as map of extension points consumed by GM107/GV100 subclasses.

## `sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/nv50_ir_util.cpp`
- **Purpose:** Implements shared utility containers/helpers used across IR and backend passes.
- **Important symbols/config:** `DLList`, `Stack`, `Interval`, `BitSet` method implementations (allocation, iteration, range ops, set algebra, free-range search).
- **Dependencies:** corresponding header macros/types, Mesa alloc/debug helpers.
- **Integration role:** foundational low-level data structures for CFG walks, allocator state, liveness/RA bitsets, and worklists.
- **Risks:** potential correctness bug in `Interval::length()` (`len += r->bgn - r->end` appears sign-inverted); bit-manipulation edge cases (`BitSet::fill` when size%32==0) are subtle and high-impact.
- **Study notes:** `BitSet::findFreeRange` has specialized fast paths (1/2/3/4-bit and chunked modes); understand this before touching register allocation logic.

## `sources/graphics/mesa/src/gallium/drivers/nouveau/codegen/nv50_ir_util.h`
- **Purpose:** Declares common utilities, memory/debug macros, intrusive lists, dynamic containers, intervals/bitsets, memory pool, and cloning policies.
- **Important symbols/config:** logging/assert macros (`ERROR/WARN/INFO/FATAL`), allocator placement-new helpers (`new_Instruction` etc.), `DLList` macros, `ArrayList`, `BitSet`, `MemoryPool`, `ClonePolicy`/`ShallowClonePolicy`/`DeepClonePolicy`.
- **Dependencies:** Mesa utility headers (`u_inlines.h`, `u_memory.h`), STL (`<memory>`, `<map>`), C runtime.
- **Integration role:** ubiquitous infrastructure layer beneath most NV50 IR components; establishes custom allocation patterns and lightweight collections.
- **Risks:** macro-heavy intrusive APIs are powerful but unsafe under misuse; `MemoryPool`/manual lifetime model requires strict ownership discipline.
- **Study notes:** cloning-policy templates are key for IR duplication semantics; they centralize shallow vs deep clone behavior without hard-coding strategy into node types.

