# Research: sources/graphics/mesa/src/imagination/pco/pco_nir_lower_null_descriptors.c

Source group: `group-021436-37db9bc9527c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/imagination/pco/pco_legalize.c`
- **Purpose:** Pre/post-RA legalization pass that rewrites illegal register mappings, expands pseudo-ops, and inserts required fencing/indexing helpers.
- **Important symbols/config:** `ref_needs_olchk()`, `insert_mov_ref()`, `try_legalize_src_mappings()`, `legalize_pseudo()`, `try_legalize_large_hwreg_offsets()`, `try_legalize_ditr_fence()`, `pco_pre_ra_legalize()`, `pco_post_ra_legalize()`.
- **Dependencies:** `pco_op_info` mapping metadata (`src_intrn_map` / `dest_intrn_map`), builder helpers (`pco_mbyp`, `pco_movs1`, `pco_movi32`, atomic builders), register/ref utilities.
- **Integration role:** Final correctness gate before encoding; converts abstract/pseudo forms into hardware-encodable forms and marks `shader->is_legalized`.
- **Risks:** Heavy reliance on `assert()` constraints (single index register, offset span < 256); pseudo expansion uses fixed `idx_reg_num = 0`; `xfer_op_mods()` may leave non-transferable mods behind.
- **Study notes:** Trace OLCHK propagation in `insert_mov_ref()` and the two-pass post-RA flow (first structural legalization, then pseudo lowering).

## `sources/graphics/mesa/src/imagination/pco/pco_map.h.py`
- **Purpose:** Mako generator for `pco_map.h` containing inline mapping/variant/encoding helpers.
- **Important symbols/config:** Generated enum mapping functions, `pco_map_reg_bank/index`, `pco_igrp_*_variant()`, `pco_map_igrp()`, `pco_instr_map_encode()`, source/dest/ISS encoding helpers.
- **Dependencies:** `enum_maps`, `group_maps`, `encode_maps`, `I_SRC`, `I_DST` from `pco_map.py`; Mako `Template`.
- **Integration role:** Produces the C-side glue that maps legalized IR refs/mods into concrete instruction-group bit encodings.
- **Risks:** Template-driven `UNREACHABLE("")` paths mean spec mismatches fail hard at runtime; correctness is tightly coupled to Python spec completeness.
- **Study notes:** Follow generated variant selection first (`*_variant`), then corresponding `*_map_encode` dispatcher.

## `sources/graphics/mesa/src/imagination/pco/pco_map.py`
- **Purpose:** Declarative mapping DSL/spec for op encoding and instruction-group construction.
- **Important symbols/config:** `enum_map()`, `EncodeMap`, `GroupMap`, `encode_map()`, `group_map()`, `OpRef`/`SRC`/`DEST`, large tables for op variants and phase wiring.
- **Dependencies:** `pco_isa` and `pco_ops` type/op metadata; consumed by `pco_map.h.py`.
- **Integration role:** Single source of truth for enum remaps, variant conditions, phase assignment, IO routing, and `src/dest` mapping metadata used by legalization/encoding.
- **Risks:** Very assert-heavy; small spec errors break codegen generation; large handwritten mapping surface is regression-prone.
- **Study notes:** Read `encode_map()` mechanics (field spec + variant conds) before reading massive per-op declarations; then read `group_map()` for cross-phase composition patterns.

## `sources/graphics/mesa/src/imagination/pco/pco_nir.c`
- **Purpose:** Central NIR pipeline orchestration for PCO: options, preprocessing, linking, lowering, postprocessing, and shader-data gathering.
- **Important symbols/config:** `spirv_options`, `nir_options`, `pco_nir_opt()`, `pco_preprocess_nir()`, `pco_link_nir()`, `pco_rev_link_nir()`, `pco_lower_nir()`, `pco_postprocess_nir()`, `should_spill_shmem()`.
- **Dependencies:** Broad NIR pass stack plus many PCO-specific passes (`pco_nir_lower_*`, `pco_nir_pfo`, `pco_nir_pvi`, etc.), runtime device limits.
- **Integration role:** Defines pass ordering and stage-specialized lowering behavior; updates `pco_data` capability/usage flags used downstream.
- **Risks:** Pass-order sensitivity is high; optimization loops are complex; postprocess loop uses `progress` control flow that is easy to get wrong in maintenance.
- **Study notes:** Track by stage (FS/VS/CS) and by phase (preprocess → link → lower → postprocess) rather than linearly.

## `sources/graphics/mesa/src/imagination/pco/pco_nir_algebraic.py`
- **Purpose:** Generates custom algebraic rewrite passes (`pco_nir_lower_algebraic`, `_late`).
- **Important symbols/config:** `lowered_fround_even()`, `lower_insert_extract`, `lower_b2b`, `lower_scmp`, optional condition `!options->lower_scmp`.
- **Dependencies:** `nir_algebraic` generator module, command-line `--import-path`.
- **Integration role:** Supplies target-specific canonicalization patterns used from NIR optimization loops.
- **Risks:** Pattern precision/ordering affects legality and code quality; fround-even decomposition depends on exact compare patterns.
- **Study notes:** Distinguish “early” vs “late” rewrites; late set includes compare/bool lowering and insert/extract canonicalization.

## `sources/graphics/mesa/src/imagination/pco/pco_nir_compute.c`
- **Purpose:** Compute-only pass inserting an invocation-instance validity guard around entrypoint body.
- **Important symbols/config:** `insert_instance_check()`, `pco_nir_compute_instance_check()`.
- **Dependencies:** NIR CF extraction/reinsertion APIs, `nir_load_workgroup_size`, `nir_load_local_invocation_index`.
- **Integration role:** Prevents out-of-range local invocation execution when flattened instance index exceeds computed workgroup size.
- **Risks:** Structural transformation of entire entry CF list is invasive; relies on non-empty body and non-internal shaders.
- **Study notes:** Good example of control-flow wrapping pattern using `nir_cf_extract` + `nir_cf_reinsert`.

## `sources/graphics/mesa/src/imagination/pco/pco_nir_io.c`
- **Purpose:** I/O lowering utilities for offset normalization and shared-memory-to-global remapping.
- **Important symbols/config:** `lower_io()`, `pco_nir_lower_io()`, `lower_shared_io_to_global()`, `pco_nir_lower_shared_io_to_global()`.
- **Dependencies:** NIR IO intrinsics, custom PCO intrinsics (`load_cluster_num_pco`, `load_slot_num_pco`, `load_shared_base_ptr`), hardware constants.
- **Integration role:** Normal path shifts byte offsets to dword offsets; spill path rewrites shared ops to global memory accesses with computed WG offset.
- **Risks:** Assumes `base == 0` via asserts; address arithmetic correctness depends on `shared_size`, slot layout, and alignment propagation.
- **Study notes:** Understand WG indexing branch (`local_size <= ROGUE_MAX_INSTANCES_PER_TASK`) to reason about physical shared backing layout.

## `sources/graphics/mesa/src/imagination/pco/pco_nir_lower_null_descriptors.c`
- **Purpose:** Protects descriptor/image/texture accesses by predicating on null-descriptor checks and returning zero for destination-producing ops.
- **Important symbols/config:** `get_is_null()`, `lower()`, `pco_nir_lower_null_descriptors()`, options bitmask (`*_image`, `*_ubo`, `*_ssbo`, `*_texture`).
- **Dependencies:** NIR descriptor helpers (`nir_is_null_descriptor`, `nir_get_io_index_src`, texture deref lookup).
- **Integration role:** Vulkan robustness/null-descriptor compliance path in main lowering pipeline.
- **Risks:** Only listed intrinsics are covered; phi-rewrite fixup is subtle and sensitive to CFG/SSA assumptions.
- **Study notes:** Follow the if/else rewrite carefully: original instr is moved into `if (!is_null)`, then merged with phi.

## `sources/graphics/mesa/src/imagination/pco/pco_nir_pvfio.c`
- **Purpose:** Large stage-IO lowering module for fragment outputs/feedback, vertex attribute unpacking, interpolation lowering, clip/cull linking, multiview plumbing, and selected intrinsic rewrites.
- **Important symbols/config:** `pfo_state`/`pvi_state`, `pack_to_format()`/`unpack_from_format()`, `pco_nir_pfo()`, `pco_nir_pvi()`, `pco_nir_point_size()`, `pco_nir_lower_interpolation()`, `pco_nir_link_clip_cull_vars()`, `pco_nir_link_multiview()`.
- **Dependencies:** util format descriptors, NIR format pack/unpack ops, many PCO-specific intrinsics (`load_fs_meta_pco`, `isp_feedback_pco`, etc.).
- **Integration role:** Implements hardware-facing FS/VS IO conventions and metadata-driven behavior (alpha-to-one, color-write-enable, discard/sample/depth feedback paths).
- **Risks:** Hardcoded metadata bit positions (not symbolic) are fragile; format conversion path has strict assumptions; output sinking/reordering must preserve semantics.
- **Study notes:** Split study into domains: FS color/depth/discard handling, VS attrib import, clip/cull + multiview linking, interpolation math path.

## `sources/graphics/mesa/src/imagination/pco/pco_nir_sync.c`
- **Purpose:** Sync/subgroup/atomic lowering, including usclib-backed emulation paths.
- **Important symbols/config:** `pco_nir_lower_barriers()`, `lower_barrier()`, `pco_nir_lower_atomics()`, `lower_global_atomic_intrinsic()`, `lower_usclib_atomic()`, `pco_nir_lower_subgroups()`.
- **Dependencies:** usclib helpers (`usclib_barrier`, atomic emulation calls), workgroup size/hardware limits, NIR intrinsic rewrite APIs.
- **Integration role:** Converts unsupported/expensive primitives into target-supported forms, toggling `data->common.uses.usclib` and barrier usage flags.
- **Risks:** Barrier lowering mutates shared-memory layout (`info.shared_size` + zero-init requirement); subgroup lowering enforces subgroup size 1 semantics globally.
- **Study notes:** Atomic path is two-step: normalize global atomic intrinsic shape, then selectively emulate compare-swap via usclib.

