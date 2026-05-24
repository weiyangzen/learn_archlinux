# Research: sources/graphics/mesa/src/imagination/pco/pco_pygen_common.py

Source group: `group-021437-4dee0ee76ff5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/imagination/pco/pco_nir_tex.c`
- **Purpose:** Lowers NIR texture/image intrinsics into PCO-specific sampler/load/store/atomic intrinsics.
- **Important symbols/config:** `pco_nir_lower_tex()`, `pco_nir_lower_images()`, `lower_tex()`, `lower_image()`, `pco_emit_nir_smp()`, `pco_smp_params`; descriptor sources `nir_tex_src_backend1/2`; feature gates `PVR_HAS_FEATURE(...tpu_extended_integer_lookup)`, quirk `74056`; flags `data->common.uses.usclib`.
- **Dependencies:** NIR builder APIs, PCO builder intrinsics (`nir_smp_*_pco`, `nir_load_*_pco`), USC lib helpers (`usclib_tex_state_*`, `usclib_twiddle3d`), Rogue HW defs/meta fields.
- **Integration role:** Core lowering bridge between Vulkan-style resource references (already packed) and hardware-facing sampling/image operations, including special handling for buffer textures, cube/array, IA/subpass, shadow compare, format packing.
- **Risks:** `hw_array_support` hard-disabled with `UNREACHABLE` path; many assert-heavy assumptions on src typing/components; integer-coordinate path disabled when LOD is present; formatless write path is complex and explicitly TODO’d for register pressure/placement.
- **Study notes:** Track how `backend1/2` element indices and packed descriptors are consumed; verify shadow comparator clamping path (`UNORM` check via `PCO_IMAGE_META_PCK_INFO`); follow `pco_emit_nir_smp()` flag/data-word packing as the contract with backend encoding.

## `sources/graphics/mesa/src/imagination/pco/pco_nir_vk.c`
- **Purpose:** Vulkan-specific NIR lowering of descriptor derefs/resource index intrinsics into packed `(set,binding,elem)` forms used by later PCO passes.
- **Important symbols/config:** `pco_nir_lower_vk()`, `lower_vk_intr()`, `lower_vk_tex()`, `lower_load_vulkan_descriptor()`, `lower_tex_derefs()`, `lower_image_derefs()`, `set_resource_used()`, `add_txf_sampler()`.
- **Dependencies:** NIR deref/intrinsic APIs, PCO descriptor packing (`pco_pack_desc`, `pco_unpack_desc`), shader metadata (`data->common.desc_sets`, `uses.point_sampler`, `uses.ia_sampler`).
- **Integration role:** Must run before `pco_nir_tex.c`; it rewrites deref-based access into backend indices and records descriptor/binding usage for pipeline state.
- **Risks:** `array_elem_from_deref()` assumes simple deref shape and constant array index (`nir_src_as_uint`); fallback sampler insertion for `txf/txf_ms` can change sampling path semantics if descriptor is not combined image/sampler.
- **Study notes:** Cross-check how rewritten `nir_tex_src_backend1/2` maps exactly to `tex_elem/smp_elem` loads in `lower_tex()`.

## `sources/graphics/mesa/src/imagination/pco/pco_ops.h.py`
- **Purpose:** Generates `pco_ops.h` enum/limit definitions from Python op/mod/ref registries.
- **Important symbols/config:** Template emits `_PCO_OP_MAX_DESTS`, `_PCO_OP_MAX_SRCS`, `_PCO_OP_MAX_MODS`, `enum pco_op`, `enum pco_op_mod`, `enum pco_ref_mod`.
- **Dependencies:** `mako.template`, runtime data from `pco_ops` module.
- **Integration role:** Build-time codegen source of canonical op/mod/ref enum constants used across C code.
- **Risks:** Generation correctness depends on imported registry state/order; failures surface at build-time via template exception.
- **Study notes:** Good entry point for understanding enum surfaces without reading all C tables.

## `sources/graphics/mesa/src/imagination/pco/pco_ops.py`
- **Purpose:** Declarative catalog of PCO enums, modifiers, and op definitions.
- **Important symbols/config:** enum families (`OP_TYPE`, `REG_CLASS`, `IO`, etc.), ref mods (`RM_*`), op mods (`OM_*`), and op declarations (`O_*`, incl. `O_SMP`, atomics, control, pseudo ops).
- **Dependencies:** `pco_pygen_common` helpers (`enum_type`, `op_mod`, `hw_op`, `pseudo_op`, etc.).
- **Integration role:** Primary schema for generated headers/tables/builders; defines what instructions/modifiers exist and their operand arity/mod support.
- **Risks:** Central single-source definition means spec mistakes propagate widely; TODO markers indicate incomplete coverage (e.g., some op variants/gating).
- **Study notes:** Treat as IR ISA manifest; align any backend behavior (printer/optimizer/legalizer/encoder) against this file first.

## `sources/graphics/mesa/src/imagination/pco/pco_opt.c`
- **Purpose:** Implements several IR optimization and cleanup passes (mod prep/lowering, propagation, DCE, vec/comp simplifications).
- **Important symbols/config:** `pco_opt()`, `pco_opt_prep_mods()`, `pco_opt_back_prop()`, `pco_opt_fwd_prop()`, `pco_opt_prop_hw_comps()`, `pco_dce()`, `pco_shrink_vecs()`, `pco_opt_comp_only_vecs()`.
- **Dependencies:** PCO builder/ref helpers, bitset/dynarray/ralloc utilities, op/mod introspection tables (`pco_op_info`).
- **Integration role:** Pre-RA canonicalization and dead-code trimming to reduce pressure and simplify instruction forms.
- **Risks:** Side-effect model in `instr_has_side_effects()` is intentionally incomplete (TODOs); several conservative checks reduce optimization reach; there is dead-looking code after an early `return false` in pixout back-prop branch.
- **Study notes:** Follow pass ordering in `pco_opt()`; many transforms rely on MOV normalization and mod transfer invariants.

## `sources/graphics/mesa/src/imagination/pco/pco_print.c`
- **Purpose:** Pretty-printer/debug dumper for PCO shaders, instructions, instruction groups, CFG nodes, and binaries.
- **Important symbols/config:** `pco_print_shader()`, `pco_print_binary()`, `pco_print_shader_stats()`, `_pco_print_instr()`, `_pco_print_igrp()`, color helpers gated by `pco_color`, verbosity via `PCO_DEBUG_PRINT(VERBOSE)`.
- **Dependencies:** PCO IR metadata/op tables, stats (`pco_get_pvr_stats`), hexdump utility.
- **Integration role:** Diagnostics/inspection tool used across compiler development and debug pipelines.
- **Risks:** Output complexity is high in grouped+verbose mode; formatting correctness depends on encoding length bookkeeping and multiple assert assumptions.
- **Study notes:** Useful to understand IR phases and group encoding layout (`pco_calc_igrp_offsets` + verbose output).

## `sources/graphics/mesa/src/imagination/pco/pco_pygen_common.py`
- **Purpose:** Shared Python metamodel/utilities for defining enums/types/mods/bitfields/ops and generating C-facing metadata.
- **Important symbols/config:** `Type`, `EnumType`, `BitSet/BitStruct`, `op_mod/ref_mod`, `op()/hw_op()/pseudo_op()`, `VARIABLE = ~0`.
- **Dependencies:** Python `enum` module only; consumed by generator scripts like `pco_ops.py`.
- **Integration role:** Foundation of the codegen stack; enforces validation/invariants and constructs generated interface contracts.
- **Risks:** Global mutable registries and assert-based validation mean ordering/errors can hard-fail generation; 64-mod cap is enforced.
- **Study notes:** Best place to learn how builder signatures and mod bitmasks are synthesized.

## `sources/graphics/mesa/src/imagination/pco/pco_ra.c`
- **Purpose:** Register allocation (with spill support) for PCO IR, including vector/coalescing-specific preprocessing.
- **Important symbols/config:** `pco_ra()`, `pco_ra_func()`, `preproc_vecs()`, live-range/interference building, spill pipeline (`setup_spill_base()`, `spill()`), copy-cycle resolver (`emit_copies()`).
- **Dependencies:** Mesa RA library (`util/register_allocate.h`), hash/bitset/dynarray, Rogue HW register capacity helpers.
- **Integration role:** Converts SSA/vreg IR into concrete temp/vtxin regs and inserts spill/load/store operations when allocation fails.
- **Risks:** Strong current constraints (`entrypoint` only, 32-bit only asserts); approximate liveness/loop handling may be conservative; spill path reserves fixed temp registers and can cascade compile-time complexity.
- **Study notes:** Key to performance/debugging; inspect override logic for `VEC/COMP` and interference additions for repeat instructions.

## `sources/graphics/mesa/src/imagination/pco/pco_schedule.c`
- **Purpose:** Minimal post-pass scheduler inserting hazard waits (`WDF`) and optional `IDF` conversion for certain stores.
- **Important symbols/config:** `pco_schedule()`, checks for DRC sources, special handling for `ST32/ST32_REGBL` with `idf` mod.
- **Dependencies:** PCO builder/cursor helpers, instruction/ref inspectors.
- **Integration role:** Late hazard-fixup pass to ensure async memory/dependency correctness before final emission.
- **Risks:** Simple first-match behavior (break after first DRC source) may under-handle complex multi-DRC cases if they exist; not a full scheduler, mainly wait insertion.
- **Study notes:** Small but correctness-critical; validate with atomic/load-store heavy shaders.

