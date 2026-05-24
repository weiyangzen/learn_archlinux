# Research: sources/graphics/mesa/src/amd/compiler/instruction_selection/aco_select_nir_intrinsics.cpp

Source group: `group-020724-6f468b2441a9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/amd/compiler/instruction_selection/aco_select_nir_intrinsics.cpp`

**Purpose**
- Core NIR-intrinsic lowering file for ACO instruction selection on AMD GPUs.
- Translates a very large set of `nir_intrinsic_*` ops into ACO IR (`Builder`, `aco_opcode`, pseudo ops), including memory, subgroup, interpolation, image/buffer/global/scratch/shared accesses, atomics, barriers, exports, ray/BVH ops, and call ABI param handling.

**Important symbols / configuration**
- Main dispatcher: `visit_intrinsic(isel_context*, nir_intrinsic_instr*)`.
- Load/store framework: `LoadEmitInfo`, `EmitLoadParameters`, `emit_load()` with callbacks:
  - `smem_load_callback`, `mubuf_load_callback`, `mubuf_load_format_callback`,
  - `global_load_callback`, `scratch_load_callback`, `mtbuf_load_callback`.
- Addressing and format selection:
  - `lower_global_address()`, `get_smem_opcode()`, `get_mubuf_global_rsrc()`.
- Data shaping utilities:
  - `emit_extract_vector`, `emit_vector_as_uniform`, `split_store_data`, `split_buffer_store`.
- Wave/subgroup ops:
  - `emit_mbcnt`, `emit_bpermute`, `emit_masked_swizzle`, `emit_reduction_instr`, `emit_rotate_by_constant`.
- Memory model helpers:
  - `get_memory_sync_info`, `translate_nir_scope`, `emit_barrier`, cache-flag helpers.
- Hardware/arch conditionals everywhere (`gfx_level`, wave32/64, GFX6→GFX12 feature splits).

**Dependencies**
- Internal ACO: `aco_builder.h`, `aco_instruction_selection.h`, `aco_ir.h`.
- NIR analyses/intrinsics: `nir_range_analysis.h`, NIR scalar/range/divergence helpers.
- AMD common helpers: `ac_descriptors.h`, `ac_nir.h`, `amdgfxregs.h`, format/cache/address constants.
- Heavy reliance on `isel_context` state (`program`, `args`, `allocated_vec`, shader stage metadata).

**Integration role**
- Central glue layer between NIR mid-level semantics and target-specific ACO IR before later optimization/RA/emission.
- Encodes ABI and stage contracts (PS/TCS/LS/NGG specifics, export rules, helper-lane behavior, scratch/call param conventions).
- Ensures memory semantics and cache flags survive lowering to ISA-relevant opcodes.

**Risks**
- Extremely branchy arch/stage logic; regressions likely when adding new intrinsics or GFX generations.
- Subtle correctness hazards in alignment/offset overflow splitting and SGPR/VGPR form transitions.
- Divergence/WQM/exact mode interactions (`demote`, `discard`, subgroup ops) are easy to break.
- Memory ordering bugs possible if `sync`/cache bits mismatch intrinsic semantics.
- Large switch default-aborts; missing lowering path causes hard compile failure.

**Study notes**
- Read in passes:
  1. `visit_intrinsic` switch map.
  2. Unified load path (`LoadEmitInfo` + callbacks).
  3. Shared/global/scratch/address lowering.
  4. Subgroup/reduction/wave ops.
- Build a table by intrinsic family (buffer/image/shared/global/subgroup) with selected opcode formats and GFX constraints.
- Pay attention to pseudo ops (`p_*`) because later passes legalize many of these abstractions.

---

## `sources/graphics/mesa/src/amd/compiler/instruction_selection/aco_select_ps_epilog.cpp`

**Purpose**
- Builds dedicated PS epilog shader variant logic: clamp/alpha-test handling, MRT/MRTZ export packing/conversion, dual-source export behavior, null export fallback.

**Important symbols / configuration**
- Entry: `select_ps_epilog(...)`.
- Color post-processing: `emit_clamp_alpha_test()`.
- Export construction:
  - `export_fs_mrt_color()` chooses conversion/packing by `spi_shader_col_format`.
  - `export_fs_mrtz()` emits depth/stencil/samplemask/alpha export.
  - `export_mrt()`, `create_fs_null_export()`.
- Controls from `aco_ps_epilog_info`:
  - `clamp_color`, `alpha_to_one`, `alpha_func`, `spi_shader_col_format`,
  - per-slot type bits (`color_types`, int8/int10 flags), dual-source and write-all-CB flags,
  - null-export policy and MRTZ-related toggles.

**Dependencies**
- ACO builder/IR plus AMD register format constants (`amdgfxregs.h`).
- Utility conversion helper `convert_int(...)` and export helpers (`create_fs_dual_src_export_gfx11`).

**Integration role**
- Final color/depth/stencil/samplemask ABI formatting layer before `s_endpgm`.
- Converts generic shader outputs to hardware export packet layout demanded by CB/DB and target GFX generation.

**Risks**
- Format-dependent packing/conversion is dense; incorrect channel masks or compression bits can silently corrupt render targets.
- GFX11 COMPR/export behavior differs; portability bugs likely around this split.
- Alpha-test discard changes control-flow liveness and exactness requirements.

**Study notes**
- Trace one slot through `export_fs_mrt_color()` for each major format class (`32_*`, `FP16`, `*_16_ABGR`).
- Verify where type widening/packing happens versus where enabled channel mask is set.
- Keep a quick matrix: `col_format -> opcode path -> enabled mask -> compr behavior`.

---

## `sources/graphics/mesa/src/amd/compiler/instruction_selection/aco_select_ps_prolog.cpp`

**Purpose**
- Builds PS prolog shader logic that preconditions inputs for the main fragment shader: polygon stipple kill, interpolation argument rewrites, samplemask rewriting, optional color interpolation pass-through.

**Important symbols / configuration**
- Entry: `select_ps_prolog(...)`.
- Feature blocks:
  - `emit_polygon_stipple()`.
  - `overwrite_interp_args()` for center/centroid/sample override policies.
  - `overwrite_samplemask_arg()` for per-sample semantics/helper behavior.
  - `passthrough_all_args()` and `interpolate_color_args()` for ABI register handoff.
- Core config source: `aco_ps_prolog_info` flags (`poly_stipple`, `bc_optimize_*`, force interp modes, two-sided color, color read mask, needs_wqm).

**Dependencies**
- ACO builder/IR, shared interpolation helpers (`emit_interp_instr`, `emit_interp_mov_instr`, `select_vec2`, argument accessors).

**Integration role**
- Front-end stage-specific prelude that rewrites argument values/registers so the main FS binary can be simpler and specialize by pipeline state.

**Risks**
- Arg-index remapping is sensitive; wrong `arg_temps` assignment can misroute shader inputs.
- Samplemask logic and helper-lane handling can break API correctness for per-sample shading.
- Two-sided color interpolation path depends on correct front/back attribute indexing.

**Study notes**
- Follow final `regs` vector assembly to understand ABI output contract from prolog to main shader.
- Compare force-* interpolation flags pairwise to see which args are overwritten.
- Validate WQM/exact transitions near end (`needs_wqm`, `program->needs_exact`).

---

## `sources/graphics/mesa/src/amd/compiler/instruction_selection/aco_select_trap_handler.cpp`

**Purpose**
- Generates trap handler shader that captures wave state to memory for debugging/diagnostics: SGPR/VGPR/LDS dump plus key HW registers, then restores execution state and exits.

**Important symbols / configuration**
- Entry: `select_trap_handler_shader(...)`.
- Memory dump helpers:
  - `dump_sgpr_to_mem()`, `dump_vgprs_to_mem()`, `dump_lds_to_mem()`.
  - `save_or_restore_vgprs()` for preserved VGPR subset.
- Resource descriptor bit manipulation:
  - `enable_thread_indexing()` / `disable_thread_indexing()` toggling `ADD_TID_ENABLE`.
- Uses `aco_trap_handler_layout` offsets heavily (`offsetof(...)`) to serialize state layout.

**Dependencies**
- ACO builder/IR, AMD register definitions (`amdgfxregs.h`), trap layout/limits constants (`NUM_SAVED_VGPRS`, `program->dev.sgpr_limit`).
- GFX-generation conditionals for TTMP registers, reg access paths, VGPR indexing instructions, status register differences.

**Integration role**
- Specialized standalone compute-stage shader generated by compiler backend for trap handling infrastructure.

**Risks**
- Very hardware-specific register assumptions; fragile across new GFX levels.
- Incorrect layout offsets or indexing stride breaks captured dump integrity.
- Loop/indexing logic for VGPR/LDS dump can hang or overrun if size computation is wrong.
- Must restore `m0`, `exec`, and `scc` correctly; otherwise post-trap behavior is undefined.

**Study notes**
- Map trap flow in order: save status/m0/exec -> fetch TMA/descriptor -> dump state -> restore -> `s_endpgm`.
- Cross-check GFX8/9/10/11/12 branch points before modifying.
- Keep `aco_trap_handler_layout` open while reading to verify every `offsetof` target.

