# Research: sources/graphics/mesa/src/amd/vulkan/nir/radv_nir_lower_primitive_shading_rate.c

Source group: `group-020783-f5354eca1ec5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/amd/vulkan/nir/radv_meta_nir.c`
- **Purpose:** Central factory for RADV “meta” NIR shaders (clear/copy/blit/resolve/decompress/retile/indirect-copy helper shaders) used for driver-internal Vulkan meta ops.
- **Important symbols/config:** `radv_meta_nir_init_shader`, `radv_meta_nir_get_global_ids`, `radv_meta_nir_build_resolve_shader_core`; many builders encode fixed push-constant layouts and workgroup sizes (`64`, `8x8`, `16x16`).
- **Dependencies:** NIR builder/intrinsics, Vulkan enums (`VkImageAspectFlags`, `VkResolveModeFlagBits`), AMD addressing helpers (`ac_nir_htile_addr_from_coord`, `ac_nir_dcc_addr_from_coord`), surface metadata (`radeon_surf`).
- **Integration role:** Generates runtime-specialized internal shaders consumed by RADV meta paths instead of app shaders; covers graphics and compute pipelines.
- **Risks:** Strong ABI coupling to push-constant byte offsets and descriptor bindings; per-sample loops/array sizing assumptions (`samples` up to 8 in several paths); subtle cache/barrier requirements (explicit device-scope barriers for some decompress/expand paths).
- **Study notes:** Start from resolve/clear/copy families and map each function to the corresponding Vulkan meta command path; verify push-constant structs alongside callers.

## `sources/graphics/mesa/src/amd/vulkan/nir/radv_meta_nir.h`
- **Purpose:** Public declaration surface for RADV meta NIR shader builders.
- **Important symbols/config:** `enum radv_meta_resolve_compute_type`; function pointer typedef `radv_meta_nir_texel_fetch_build_func`; declarations for resolve/clear/copy/blit and indirect-copy builders.
- **Dependencies:** Vulkan core types, `nir_defines.h`, forward decls for `radeon_surf` and `amd_gfx_level`.
- **Integration role:** Contract between meta command orchestration code and shader-construction implementations.
- **Risks:** Header/API drift from `radv_meta_nir.c` would break compile-time linkage quickly; semantics drift (push-constant layouts) would fail at runtime.
- **Study notes:** Use this as index of all meta shader capabilities and entry points.

## `sources/graphics/mesa/src/amd/vulkan/nir/radv_nir.h`
- **Purpose:** Top-level declarations for RADV NIR lowering/optimization passes.
- **Important symbols/config:** Pass entry points like `radv_nir_lower_descriptors`, `radv_nir_lower_abi`, `radv_nir_lower_call_abi`, cooperative matrix passes, FS-specific lowerings.
- **Dependencies:** AMD family enums, NIR types, RADV pipeline/shader info forward declarations.
- **Integration role:** Shared compiler pipeline interface across RADV compilation stages.
- **Risks:** Ordering-sensitive pass interactions are not encoded here; caller must apply correct pass sequencing.
- **Study notes:** Treat as pass catalog; then inspect each `radv_nir_lower_*` implementation for prerequisites and metadata expectations.

## `sources/graphics/mesa/src/amd/vulkan/nir/radv_nir_export_multiview.c`
- **Purpose:** Injects multiview layer export (`gl_Layer = ViewIndex`) for VS/TES/GS.
- **Important symbols/config:** `export_multiview`, `export_multiview_per_emit`, `radv_nir_export_multiview`; writes `VARYING_SLOT_LAYER`.
- **Dependencies:** NIR IO intrinsics and shader metadata updates.
- **Integration role:** Ensures multiview routing without requiring shader author to write layer output.
- **Risks:** Explicitly excludes mesh shaders; asserts shader does not already write layer.
- **Study notes:** GS path is per-emit injection; VS/TES path appends once at function end.

## `sources/graphics/mesa/src/amd/vulkan/nir/radv_nir_lower_abi.c`
- **Purpose:** Replaces AMD-specific NIR ABI intrinsics with concrete SGPR/ring/query/state-derived values and atomic ops.
- **Important symbols/config:** `lower_abi_state`, `lower_abi_instr`, `load_ring`, `load_gsvs_ring`, `GET_SGPR_FIELD_NIR`.
- **Dependencies:** `ac_nir` arg unpack/load helpers, RADV shader args/state keys, NGG/tess/streamout constants and offsets.
- **Integration role:** Core bridge from abstract shader intrinsics to hardware ABI wiring before backend codegen.
- **Risks:** High sensitivity to bitfield definitions and SGPR layout; stage-conditional logic is extensive and easy to regress.
- **Study notes:** Follow switch cases by intrinsic family (tessellation, NGG culling, queries, streamout, sample positions).

## `sources/graphics/mesa/src/amd/vulkan/nir/radv_nir_lower_call_abi.c`
- **Purpose:** Lowers function-call ABI for ACO-style indirect calls, adds system call params, and rewrites call/callee conventions (including tail calls).
- **Important symbols/config:** `radv_nir_lower_callee_signature`, `lower_call_abi_for_callee`, `lower_call_abi_for_call`, `is_tail_call_compatible`.
- **Dependencies:** `aco_nir_call_attribs.h`, NIR call/param intrinsics, wave-size-dependent ballot/read-invocation behavior.
- **Integration role:** Enables executable cross-function call flow and return-param transport in lowered NIR.
- **Risks:** Tail-call legality checks are strict; ABI mismatch handling is complex; incorrect param/discardable handling can silently corrupt call state.
- **Study notes:** Read in two passes: signature expansion first, then per-function body rewrite for params/returns/tail-call PC handling.

## `sources/graphics/mesa/src/amd/vulkan/nir/radv_nir_lower_cooperative_matrix.c`
- **Purpose:** Major lowering pass translating cooperative-matrix types/intrinsics/calls into explicit vector+lane operations for AMD hardware layouts.
- **Important symbols/config:** `lower_cmat_*` family, `radv_nir_cmat_length`, `convert_use`, `shuffle_xor_imm`, `radv_nir_opt_cooperative_matrix`.
- **Dependencies:** NIR cmat intrinsics, GLSL cmat type metadata, gfx-level and wave-size behavior (notably GFX11 vs GFX11.7+ layout differences).
- **Integration role:** Makes cooperative matrix operations backend-emittable and applies hardware-specific optimizations/modifier folding.
- **Risks:** Extremely complex lane-layout transforms and signed/type conversion paths; mistakes likely produce numerically plausible but wrong results.
- **Study notes:** First understand representation rules (`length`, `mul`, use A/B/ACC), then load/store mapping, then muladd/convert/reduce paths.

## `sources/graphics/mesa/src/amd/vulkan/nir/radv_nir_lower_descriptors.c`
- **Purpose:** Lowers Vulkan descriptor/resource intrinsics and tex/image derefs into AMD descriptor loads/handles (set pointers, heaps, bindless forms).
- **Important symbols/config:** `lower_descriptors_state`, `visit_vulkan_resource_index`, `get_sampler_desc`, `load_push_constant`, `lower_descriptors_tex`.
- **Dependencies:** RADV descriptor set layout, shader args, compiler hardware quirks (`has_image_load_dcc_bug`, `disable_tg4_trunc_coord`, aniso workaround).
- **Integration role:** Critical descriptor ABI conversion stage before backend; also lowers push constants and resource heap access.
- **Risks:** Non-uniform vs uniform descriptor paths differ significantly; descriptor size/offset math is fragile; push-constant inlining logic has many corner cases.
- **Study notes:** Trace one path end-to-end (e.g., sampled texture deref -> `get_sampler_desc` -> tex src rewrite).

## `sources/graphics/mesa/src/amd/vulkan/nir/radv_nir_lower_fs_barycentric.c`
- **Purpose:** Reconstructs/interprets barycentric coordinates for point/line/triangle primitives, including sample/offset variants and provoking-vertex handling.
- **Important symbols/config:** `lower_interp_center_smooth`, `lower_barycentric_coord_at_sample`, `lower_triangle`, `radv_nir_lower_fs_barycentric`.
- **Dependencies:** NIR barycentric/sample-position intrinsics, rasterization sample settings from graphics state.
- **Integration role:** Ensures correct barycentrics under dynamic primitive types and sample settings.
- **Risks:** Primitive-type branching plus dynamic sample count logic is easy to mis-handle; smooth interpolation path relies on derivative math correctness.
- **Study notes:** Pay special attention to triangle provoking-vertex remap and dynamic `vgt_outprim_type == -1` path.

## `sources/graphics/mesa/src/amd/vulkan/nir/radv_nir_lower_fs_intrinsics.c`
- **Purpose:** Lowers selected FS intrinsics tied to RADV state/ABI (`sample_mask_in`, adjusted `frag_coord.z`, barycentric-at-sample behavior, input-attachment coord).
- **Important symbols/config:** `pass`, `radv_nir_lower_fs_intrinsics`, `lower_load_input_attachment`.
- **Dependencies:** FS shader args (`sample_coverage`, `ps_state`, `ancillary`), graphics-state flags (`adjust_frag_coord_z`, dynamic MSAA).
- **Integration role:** Late FS specialization where behavior depends on runtime pipeline state and AMD argument packing.
- **Risks:** Frag-Z adjustment intentionally manipulates fast-math flags; sample mask logic depends on PS iter-mask encoding.
- **Study notes:** Compare with `radv_nir_lower_fs_barycentric.c`; there is overlapping sample-position logic but different scope.

## `sources/graphics/mesa/src/amd/vulkan/nir/radv_nir_lower_hit_attrib_derefs.c`
- **Purpose:** Lowers RT payload/hit-attribute deref loads/stores to explicit AMD RT intrinsics with byte/bit packing logic.
- **Important symbols/config:** `radv_nir_lower_rt_vars`, `lower_rt_var_deref`, `radv_nir_lower_hit_attrib_derefs`, `radv_nir_lower_ray_payload_derefs`.
- **Dependencies:** NIR deref lowering helpers, RT-specific intrinsics (`load/store_*_ray_payload_amd`, `load/store_hit_attrib_amd`).
- **Integration role:** Removes high-level deref representation from RT data paths so backend sees explicit ABI accesses.
- **Risks:** Bit-size-specific pack/unpack paths (1/8/16/32/64) are error-prone; offset computation must remain aligned with variable layout lowering.
- **Study notes:** Understand base offset + driver_location + const deref offset flow before inspecting per-bit-size handling.

## `sources/graphics/mesa/src/amd/vulkan/nir/radv_nir_lower_immediate_samplers.c`
- **Purpose:** Replaces embedded/immutable sampler derefs with immediate `vec4` sampler descriptors when indexing is constant.
- **Important symbols/config:** `lower_immediate_samplers`, `radv_nir_lower_immediate_samplers`, `tex->embedded_sampler`, immutable sampler lookup via set layout.
- **Dependencies:** RADV sampler descriptor builders and descriptor layout metadata.
- **Integration role:** Early simplification reducing runtime descriptor fetches for eligible samplers.
- **Risks:** Only valid for non-indirect sampler indexing; wrong constant-index flattening would select incorrect sampler descriptor.
- **Study notes:** Check interaction with later descriptor-lowering pass to ensure no duplicate/contradictory sampler rewriting.

## `sources/graphics/mesa/src/amd/vulkan/nir/radv_nir_lower_intrinsics_early.c`
- **Purpose:** Early canonicalization of a few intrinsics (`is_sparse_texels_resident`, sparse residency AND, optional view-index-to-zero).
- **Important symbols/config:** `pass`, `radv_nir_lower_intrinsics_early`.
- **Dependencies:** Generic NIR intrinsic pass machinery.
- **Integration role:** Simplifies shader IR before heavier lowering stages.
- **Risks:** `load_view_index -> 0` must be used only when multiview behavior is intentionally disabled/known constant.
- **Study notes:** Small file but sequencing-sensitive; intended as early cleanup.

## `sources/graphics/mesa/src/amd/vulkan/nir/radv_nir_lower_io.c`
- **Purpose:** Handles generic NIR IO lowering plus RADV-specific IO slot mapping and per-stage lowering to memory/rings.
- **Important symbols/config:** `radv_nir_lower_io`, `radv_map_io_driver_location`, `radv_nir_lower_io_to_mem`, `radv_nir_lower_draw_id_to_zero`.
- **Dependencies:** Core NIR IO passes and `ac_nir` stage-specific IO-to-memory helpers.
- **Integration role:** Converts shader in/out variables into forms expected for stage linking and hardware transport.
- **Risks:** Stage-conditional pathways are extensive (VS/TCS/TES/GS/TASK/MESH); wrong map function when stages unlinked can break interface ABI.
- **Study notes:** Separate concerns: generic NIR IO lowering first, then stage transport lowering (`ac_nir_lower_*_to_mem`).

## `sources/graphics/mesa/src/amd/vulkan/nir/radv_nir_lower_primitive_shading_rate.c`
- **Purpose:** Re-encodes primitive shading rate output into hardware bit layout for AMD, with stage/gfx-level-specific packing.
- **Important symbols/config:** `radv_nir_lower_primitive_shading_rate`; maps Vulkan-style rates to X/Y bits then shifts differently on GFX10/11 and mesh vs non-mesh.
- **Dependencies:** Primitive shading rate varying location and AMD rasterization primitive constants.
- **Integration role:** Required for correct VRS export semantics.
- **Risks:** Bit placement differs by architecture and stage; incorrect shifts produce valid-looking but wrong shading rates.
- **Study notes:** Verify shift constants (`x_rate_shift`, `y_rate_shift`) against ISA docs for target gfx generation.

## `sources/graphics/mesa/src/amd/vulkan/nir/radv_nir_lower_printf.c`
- **Purpose:** Lowers `nir_intrinsic_printf` to RADV debug printf argument emission.
- **Important symbols/config:** `pass`, `radv_build_printf_args`, cleanup via `nir_split_struct_vars` and `nir_lower_vars_to_ssa`.
- **Dependencies:** `radv_debug_nir`, `util/u_printf` format metadata, NIR struct deref loads.
- **Integration role:** Enables runtime shader printf debugging through driver-managed logging buffers/mechanisms.
- **Risks:** Relies on `printf_info` indexing and argument packing consistency; debug-only path but can impact compile correctness if metadata mismatches.
- **Study notes:** Follow: intrinsic -> unpack arg struct fields -> `radv_build_printf_args` -> remove intrinsic -> cleanup passes.

