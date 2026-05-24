# Research: sources/graphics/mesa/src/gallium/drivers/r300/compiler/radeon_remove_constants.c

Source group: `group-021102-700369cf7a03`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [`sources/graphics/mesa/src/gallium/drivers/r300/compiler/radeon_program_print.c`](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/r300/compiler/radeon_program_print.c)
- **Purpose:** Pretty-printer for Radeon IR (`rc_program`) to `stderr`, including normal and pair instructions, swizzles, predicates, texture metadata, and control-flow indentation.
- **Important symbols/config:** `rc_print_program`, `rc_print_normal_instruction`, `rc_print_pair_instruction`, `update_branch_depth`, `rc_print_comparefunc`; enum-to-string helpers for texture targets/presub ops.
- **Dependencies:** `radeon_compiler_util.h`, `radeon_program.h`, opcode metadata via `rc_get_opcode_info`, swizzle macros (`GET_SWZ`, `GET_BIT`), inline constant conversion `rc_inline_to_float`.
- **Integration role:** Debug/diagnostics layer used to inspect transformed/lowered programs during compiler passes.
- **Risks:** Assumes balanced IF/ELSE/ENDIF and LOOP nesting (`assert` on depth transitions); unknown swizzles log runtime errors; formatting paths for unusual enum values degrade to `BAD_*` placeholders.
- **Study notes:** Useful anchor when validating behavior of transform passes (`TEX`, regalloc, FC lowering); compare pre/post-pass dumps.

### [`sources/graphics/mesa/src/gallium/drivers/r300/compiler/radeon_program_tex.c`](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/r300/compiler/radeon_program_tex.c)
- **Purpose:** Texture-instruction legalization/expansion pass for fragment programs (`TEX/TXP/TXB/TXD/TXL/KIL`), adapting to R300/R500 hardware limits.
- **Important symbols/config:** `radeonTransformTEX`; helpers `scale_texcoords`, `projective_divide`; wrap handling for `RC_WRAP_REPEAT`, `RC_WRAP_MIRRORED_REPEAT`, `RC_WRAP_MIRRORED_CLAMP`; constants `RC_STATE_R300_TEXRECT_FACTOR`, `RC_STATE_R300_TEXSCALE_FACTOR`.
- **Dependencies:** Compiler state (`r300_fragment_program_compiler`, per-unit wrap/NPOT flags), IR builders (`rc_insert_new_instruction`, `rc_find_free_temporary`), constant helpers (`rc_constants_add_state`, `rc_constants_add_immediate_scalar`).
- **Integration role:** Mid-pipeline IR mutator before scheduling/codegen; rewrites sources/dests and inserts temporaries to enforce legal texture coordinate and destination forms.
- **Risks:** Increases temp pressure and instruction count; relies on SSA-like non-reuse assumptions in later passes; wrap/NPOT/projective interactions are complex and easy to regress.
- **Study notes:** Trace transformed TEX blocks with `radeon_program_print.c`; verify texture target rewrite (`RECT -> 2D`) and TXP W-preservation paths.

### [`sources/graphics/mesa/src/gallium/drivers/r300/compiler/radeon_program_tex.h`](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/r300/compiler/radeon_program_tex.h)
- **Purpose:** Public declaration for texture transform pass.
- **Important symbols/config:** `int radeonTransformTEX(struct radeon_compiler*, struct rc_instruction*, void*)`.
- **Dependencies:** `radeon_compiler.h`, `radeon_program.h`.
- **Integration role:** Hook target for instruction-walk transform framework.
- **Risks:** API is typeless on `void *data`; caller/callee contract must match compiler subtype.
- **Study notes:** Find caller registration to confirm pass order relative to swizzle/legalization and constant cleanup.

### [`sources/graphics/mesa/src/gallium/drivers/r300/compiler/radeon_regalloc.c`](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/r300/compiler/radeon_regalloc.c)
- **Purpose:** Register allocation support: class definitions, interval overlap checks, interference graph construction, and RA-set initialization.
- **Important symbols/config:** `rc_class_list_fp`, `rc_class_list_vp`, `rc_find_class`, `rc_build_interference_graph`, `rc_init_regalloc_state`, precomputed `q_values_fp/q_values_vp`.
- **Dependencies:** Mesa RA utilities (`ra_alloc_reg_set`, `ra_alloc_reg_class`, `ra_add_reg_conflict`, `ra_set_finalize`), variable/live-interval structures, `ralloc`.
- **Integration role:** Supplies allocator with legal register classes/writemask compatibility and interference constraints for FP/VP paths.
- **Risks:** `rc_find_class` iterates with `RC_REG_CLASS_FP_COUNT` regardless list type (tight coupling assumption); overlap semantics are strict-boundary sensitive; wrong q-values would cause over/under-constrained coloring.
- **Study notes:** Cross-check how callers choose class lists and whether VP path ever calls `rc_find_class` with FP loop bound assumptions.

### [`sources/graphics/mesa/src/gallium/drivers/r300/compiler/radeon_regalloc.h`](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/r300/compiler/radeon_regalloc.h)
- **Purpose:** RA public types/API for r300 compiler.
- **Important symbols/config:** `enum rc_reg_class` / `rc_reg_class_vp`; `rc_regalloc_state`, `register_info`, `rc_class`; helpers `reg_get_index`, `reg_get_writemask`, `get_reg_id`.
- **Dependencies:** `util/register_allocate.h`, `util/ralloc.h`, `radeon_variable.h`.
- **Integration role:** Shared contract between variable analysis, interference building, and allocation passes.
- **Risks:** `classes` array sized by FP count in `rc_regalloc_state` even when VP path active (works if indexed carefully); bitfield layout in `register_info` is compiler/ABI sensitive.
- **Study notes:** Verify all class-ID indexing is consistent with enum values and RA class creation order.

### [`sources/graphics/mesa/src/gallium/drivers/r300/compiler/radeon_remove_constants.c`](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/r300/compiler/radeon_remove_constants.c)
- **Purpose:** Remove/pack constants and remap constant references; handles externals, immediates (scalar/vector), state constants, and optional DCE disable/reladdr constraints.
- **Important symbols/config:** `rc_remove_unused_constants`; state struct `const_remap_state`; passes: mark used, force external usage, place/merge constants, remap reads, rebuild constant list.
- **Dependencies:** Dataflow read iteration (`rc_for_all_reads_src`), constant APIs (`rc_constants_add_immediate_scalar`, `rc_constants_destroy`, `rc_constants_print`), bit ops (`util_bitcount`).
- **Integration role:** Late optimization reducing constant footprint and preparing remap table for shader constant emission.
- **Risks:** Complex remap invariants; relative-addressing path must avoid external reshuffle (`assert` guards this); subtle swizzle/index remap bugs can silently corrupt shader results.
- **Study notes:** Validate `out_remap_table` ownership/lifetime in callers; inspect scalar-external merge path and remapped swizzle correctness with debug constant print.

### [`sources/graphics/mesa/src/gallium/drivers/r300/compiler/radeon_remove_constants.h`](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/r300/compiler/radeon_remove_constants.h)
- **Purpose:** Declaration for constant cleanup/remap pass.
- **Important symbols/config:** `void rc_remove_unused_constants(struct radeon_compiler *c, void *user)`.
- **Dependencies:** `radeon_compiler.h`.
- **Integration role:** Compiler pass entry point; `user` used as out-param for remap table.
- **Risks:** Untyped `void *user` requires exact caller convention.
- **Study notes:** Locate caller to confirm remap table consumption and free path.

### [`sources/graphics/mesa/src/gallium/drivers/r300/compiler/radeon_swizzle.h`](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/r300/compiler/radeon_swizzle.h)
- **Purpose:** Hardware swizzle capability interface.
- **Important symbols/config:** `rc_swizzle_split`, `rc_swizzle_caps` with callbacks `IsNative` and `Split`; exported `r300_vertprog_swizzle_caps`.
- **Dependencies:** `radeon_program.h` (opcode/src-register types).
- **Integration role:** Allows swizzle legalization/lowering code to query target-specific native source forms and split strategy.
- **Risks:** Callback contract correctness is critical; bad `Split` behavior can produce invalid ALU operands/phases.
- **Study notes:** Follow implementations of `r300_vertprog_swizzle_caps` to understand actual hardware constraints.

### [`sources/graphics/mesa/src/gallium/drivers/r300/compiler/radeon_variable.c`](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/r300/compiler/radeon_variable.c)
- **Purpose:** Builds variable/use-def structures, friend grouping, live intervals, and rewrite helpers used by register allocation and transformations.
- **Important symbols/config:** `rc_get_variables`, `rc_variable_change_dst`, `rc_variable_compute_live_intervals`, `rc_variable_readers_union`, `rc_variable_list_get_writers*`.
- **Dependencies:** Dataflow reader discovery (`rc_get_readers*`), pair-source utilities (`rc_pair_*`), flow-control helpers (`rc_match_*loop`, `rc_get_flow_control_inst`), memory pool/list helpers.
- **Integration role:** Core analysis layer bridging IR semantics to allocatable variables with channel-level liveness.
- **Risks:** Loop-aware interval extension is heuristic-heavy; friend-grouping depends on reader intersection identity; `rc_variable_list_get_writers_one_reader` assumes writer list exists.
- **Study notes:** Inspect callsites expecting non-NULL writer lists; verify two-pass variable discovery rationale around TEX vs pair writers after pair translation.

### [`sources/graphics/mesa/src/gallium/drivers/r300/compiler/radeon_variable.h`](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/r300/compiler/radeon_variable.h)
- **Purpose:** Public variable/liveness API and data structures.
- **Important symbols/config:** `struct live_intervals`, `struct rc_variable` (writer, readers, per-channel live intervals, friend chain), exported analysis/rewrite/query functions.
- **Dependencies:** `radeon_compiler.h`.
- **Integration role:** Shared interface for dataflow analysis, regalloc, and destination/source rewriting.
- **Risks:** Friend-linked structure can grow deep; API consumers must respect pool-backed allocation lifetime.
- **Study notes:** Track ownership of `Readers` arrays from dataflow routines to avoid stale pointers across mutating passes.

### [`sources/graphics/mesa/src/gallium/drivers/r300/compiler/radeon_vert_fc.c`](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/r300/compiler/radeon_vert_fc.c)
- **Purpose:** Lowers high-level vertex-program flow control (`IF/ELSE/ENDIF`, `BGNLOOP/BRK/ENDLOOP`) into predicate-based machine-level ops.
- **Important symbols/config:** `rc_vert_fc`; helper lowerers `lower_bgnloop/lower_brk/lower_endloop/lower_if`; predicate helpers `build_pred_src/dst`; temp reservation via `reserve_predicate_reg`.
- **Dependencies:** Compiler IR insertion/mutation, flow-control opcodes (`RC_ME_*`, `RC_VE_*`), write scanning (`rc_for_all_writes_mask`), hardware limits (`R300_VS_MAX_LOOP_DEPTH`, `R500_PVS_MAX_LOOP_DEPTH`).
- **Integration role:** Mandatory control-flow legalization before backend emission on hardware lacking direct high-level branch semantics.
- **Risks:** Predicate temp exhaustion hard-fails compilation; nesting-depth handling is delicate; correctness depends on branch/loop depth bookkeeping and proper pred push/pop sequencing.
- **Study notes:** Audit `LoopsReserved` usage (declared/checked but not visibly updated here); verify depth-limit enforcement and predicate stack behavior in deeply nested test shaders.

