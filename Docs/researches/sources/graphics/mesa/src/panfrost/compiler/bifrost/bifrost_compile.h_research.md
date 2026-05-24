# Research: sources/graphics/mesa/src/panfrost/compiler/bifrost/bifrost_compile.h

Source group: `group-021719-9eb55f9635cf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/bi_spill_ssa.c`
- **Purpose:** SSA spilling pass for Bifrost IR, implementing Braun/Hack-style next-use-driven spilling with live-range splitting and edge coupling.
- **Important symbols/config:** `dist_t`/`DIST_INFINITY`; sparse `next_uses`; `spill_ctx` and per-block `spill_block`; `W` (in-register set), `S` (spilled-live set), `k` pressure cap; `can_remat`/`remat_to`; `min_algorithm`, `limit`, `insert_coupling_code`; `bi_spill_ssa`.
- **Dependencies:** Mesa bitsets/hash tables/worklist/dynarray; Bifrost builder/IR (`bi_builder`, CFG/phi helpers, liveness/dominance utilities).
- **Integration role:** Runs before final non-SSA repair (`bi_repair_ssa`), mutates IR by inserting `memmov` spill/fill and remat code, handles phi-edge correctness and cross-block consistency.
- **Risks:** Assumes no critical edges (`bi_edge_to_block` asserts); spill placement around PHIs/backedges is subtle; remat profitability heuristic (`cmp_dist`) may bias spills; `instr_cycles()` is currently constant `1` (coarse model).
- **Study notes:** Read flow in order: global next-use (`global_next_use_distances`) → block entry set heuristics (`compute_w_entry*`, `compute_s_entry`) → local Belady pass (`min_algorithm`) → edge stitching (`insert_coupling_code`).

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/bi_swizzles.c.py`
- **Purpose:** Codegen script producing C table of allowed source swizzles per opcode.
- **Important symbols/config:** `TEMPLATE`; `SWIZZLE_MODS` (`lane/lanes/replicate/swz/widen/swap`); normalization of `'none'` to `'h01'`; output `bi_op_swizzles`.
- **Dependencies:** `bifrost_isa.py` (`parse_instructions`, `partition_mnemonics`), Mako templating.
- **Integration role:** Build-time generator feeding swizzle legality checks/lowering in compiler backend.
- **Risks:** Relies on ISA modifier naming conventions; incorrect XML/mod naming would silently alter supported swizzle masks.
- **Study notes:** Track how opcode modifiers become per-source sets; identity fallback is explicit for sources without swizzle mods.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/bi_swizzles.h`
- **Purpose:** Declaration for generated opcode/source swizzle support table.
- **Important symbols/config:** `extern uint32_t bi_op_swizzles[BI_NUM_OPCODES][BI_MAX_SRCS];`; note: Bifrost-only path (Valhall uses `va_src_info` flags).
- **Dependencies:** `bi_opcodes.h`, `compiler.h`.
- **Integration role:** Shared contract between generated C data and backend consumers.
- **Risks:** ABI drift if generator output shape or opcode count changes without synchronized rebuild.
- **Study notes:** Small file; value is in the generated companion and its users.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/bi_test.h`
- **Purpose:** Lightweight test helpers/macros for building and comparing Bifrost IR shaders/instructions.
- **Important symbols/config:** `bit_block`, `bit_builder`; structural comparators (`bit_instr_equal`, `bit_block_equal`, `bit_shader_equal`); `ASSERT_SHADER_EQUAL`; `INSTRUCTION_CASE`.
- **Dependencies:** core IR structs/list/dynarray utilities; test framework macro `ADD_FAILURE()`.
- **Integration role:** Enables pass-level golden tests by constructing tiny shaders and asserting post-pass IR equality.
- **Risks:** `bit_instr_equal` depends on `bi_instr` memory layout (skips pointer prefix then raw `memcmp`), so struct layout changes can invalidate assumptions.
- **Study notes:** Good entry point for authoring new pass tests quickly.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/bi_validate.c`
- **Purpose:** Debug-only IR validator suite (`#ifndef NDEBUG`) for SSA/liveness/preload/width/phi-order invariants.
- **Important symbols/config:** `bi_validate_initialization`, `bi_validate_preload`, `bi_validate_width`, `bi_validate_dest`, `bi_validate_phi_ordering`, top-level `bi_validate`; bypass flag `BIFROST_DBG_NOVALIDATE`.
- **Dependencies:** liveness computation, debug flags, IR printers.
- **Integration role:** Called at key pipeline checkpoints in compilation to catch illegal IR early.
- **Risks:** Disabled in release builds; validation is intentionally weaker for init checks (notes TODO).
- **Study notes:** Failures print shader and `exit(1)`, so this is a hard-stop correctness gate in debug workflows.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/bifrost.h`
- **Purpose:** Core Bifrost ISA/encoding definitions: enums, packed bitfield structs, clause formats, register modes, texture descriptors, constants helpers.
- **Important symbols/config:** `bifrost_header`, `bifrost_regs`, `bi_clause_format` table, `bifrost_reg_mode` + LUT, texture op structs (`bifrost_texture_operation`, dual variant), constants helpers (`bi_constant_field`).
- **Dependencies:** C stdint/assert/string; shared by packer/disassembler/compiler layers.
- **Integration role:** Canonical low-level contract for instruction/clause binary encoding and decode-related metadata.
- **Risks:** Packed bitfields are compiler/ABI-sensitive; any mismatch with hardware spec breaks codegen/disassembly correctness.
- **Study notes:** Treat as architecture spec mirror; clause format/LUT blocks are critical for packer logic.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/bifrost_compile.c`
- **Purpose:** Main NIR→BIR lowering and backend compilation pipeline for Bifrost/Valhall, including instruction selection, optimization scheduling, RA, packing, and stats.
- **Important symbols/config:** preload handling (`bi_preload`); vector split/collect cache (`bi_extract`, `bi_emit_cached_split`, `bi_emit_collect_to`); intrinsic/ALU emitters (`bi_emit_intrinsic`, `bi_emit_alu`); CFG emission (`emit_if/loop/cf_list`); pipeline driver `bi_compile_variant_nir`; stats gathering (`bi_gather_stats`, `va_gather_stats`).
- **Dependencies:** NIR APIs, panfrost shader info/inputs, Valhall/Bifrost-specific lowering/packing modules, debug/validation infra.
- **Integration role:** Central backend implementation bridging frontend NIR and final machine binary, with architecture-specific branches (`arch <=8` vs `>=9`).
- **Risks:** Very high complexity and phase coupling; many architecture gates (v9/v11/v14+ behavior) and implicit pass ordering constraints; correctness depends on repeated `bi_validate` checkpoints.
- **Study notes:** Best read by phases: emit IR → early/late lowering+opts → scheduling/RA → control flow/packing → stats/info emission. Keep an eye on arch-conditioned code paths and helper comments for rationale.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/bifrost_compile.h`
- **Purpose:** Public compile-side declarations and compiler option presets for Bifrost/Valhall NIR lowering.
- **Important symbols/config:** precompiled kernel sysval/arg layout constants; `bifrost_precompiled_kernel_info`; prepare/pack helpers; public compile API declarations; `DEFINE_OPTIONS` macro instantiating per-arch `nir_shader_compiler_options`.
- **Dependencies:** NIR headers, pan compiler info structs, dynarray.
- **Integration role:** Interface layer used by callers and by preprocessing/postprocessing stages; centralizes lowering capabilities/requirements per architecture.
- **Risks:** Option toggles strongly affect legal IR shape entering backend; wrong arch option selection can cause downstream unsupported op patterns.
- **Study notes:** `DEFINE_OPTIONS` is dense but key for understanding which NIR lowers are expected pre-backend.

## `sources/graphics/mesa/src/panfrost/compiler/bifrost/bifrost_isa.py`
- **Purpose:** Parses ISA XML into normalized instruction metadata used by code generators.
- **Important symbols/config:** parsers (`parse_instruction`, `parse_modifiers`, `parse_derived`, `parse_cond`); instruction collection (`parse_instructions`); IR simplification/partitioning (`simplify_to_ir`, `partition_mnemonics`); modifier ordering (`order_modifiers`); special `mod_names` mappings.
- **Dependencies:** `xml.etree.ElementTree`, `copy`, `itertools`, `OrderedDict`.
- **Integration role:** Build-time metadata foundation for autogenerated opcode tables/encoders/auxiliary files (including swizzle generation).
- **Risks:** Implicit assumptions about XML schema and modifier naming; pseudo/unused filtering switches change emitted compiler surface.
- **Study notes:** Understand this file before touching generator scripts; many backend tables inherit its normalization semantics (defaults, alias handling, modifier canonicalization).

