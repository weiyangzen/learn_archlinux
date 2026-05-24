# Research: sources/graphics/mesa/src/intel/vulkan_hasvk/anv_nir_apply_pipeline_layout.c

Source group: `group-021576-ccdab8b6604a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/intel/vulkan_hasvk/anv_image.c`
- **Purpose**: Core HasVK image lifecycle and layout logic: image creation/destruction, plane/surface allocation, memory requirements, memory binding, subresource layout queries, aux/fast-clear policy, and image/buffer view surface-state programming.
- **Important symbols/config**
  - Memory/layout: `image_binding_grow`, `add_primary_surface`, `add_aux_surface_if_supported`, `add_shadow_surface`, `check_memory_bindings`, `check_drm_format_mod`.
  - Creation paths: `add_all_surfaces_implicit_layout`, `add_all_surfaces_explicit_layout`, `anv_image_init`, `anv_image_init_from_create_info`.
  - Runtime policy: `anv_layout_to_aux_state`, `anv_layout_to_aux_usage`, `anv_layout_to_fast_clear_type`.
  - Descriptor state: `anv_image_fill_surface_state`, `anv_CreateImageView`, `anv_CreateBufferView`.
  - Key constants/flags: `ANV_OFFSET_IMPLICIT`, `MAX_BINDING_TABLE_SIZE`, `ISL_AUX_USAGE_*`, tiling/modifier handling (`VK_IMAGE_TILING_DRM_FORMAT_MODIFIER_EXT`).
- **Dependencies**
  - Heavy coupling to ANV internals (`anv_private.h`), ISL surface/tiling APIs, Vulkan helper utilities (`vk_*`), WSI helpers, and DRM modifier metadata (`isl_drm_modifier_*`, `drm_fourcc.h`).
- **Integration role**
  - Sits on critical path for `vkCreateImage`, `vkBindImageMemory2`, `vkGet*Image*Requirements*`, `vkGetImageSubresourceLayout*`, and image/buffer view object creation.
  - Provides aux-state decisions used by render/transition paths elsewhere.
- **Risks**
  - Many generation-specific branches (gfx7/8/9+) and modifier corner cases; regressions likely if adding new modifier/aux modes.
  - Complex binding/private BO rules for external sharing, aliasing, and swapchain replacement.
  - Fast-clear/non-zero-clear correctness depends on mutable format compatibility checks.
- **Study notes**
  - First read flow: `anv_image_init` -> `add_all_surfaces_*` -> `alloc_private_binding` -> checks.
  - Keep mental model of bindings (`MAIN`, `PLANE_n`, `PRIVATE`) and when aux/clear metadata is hidden in private BOs.
  - Cross-check aux-state functions with barrier/resolve code in command buffer paths.

---

### `sources/graphics/mesa/src/intel/vulkan_hasvk/anv_measure.c`
- **Purpose**: Runtime GPU timestamp measurement plumbing for command buffers and frame progression.
- **Important symbols/config**
  - Init/destroy: `anv_measure_device_init`, `anv_measure_init`, `anv_measure_reset`, `anv_measure_destroy`.
  - Snapshot lifecycle: `anv_measure_start_snapshot`, `anv_measure_end_snapshot`, `_anv_measure_snapshot`.
  - Submission/frame hooks: `_anv_measure_submit`, `_anv_measure_acquire`, `_anv_measure_endcommandbuffer`, `_anv_measure_beginrenderpass`, `_anv_measure_add_secondary`.
  - Config-driven behavior from `intel_measure_config` (`enabled`, `batch_size`, `event_interval`, flags).
- **Dependencies**
  - `common/intel_measure.h` data model and gather/publish functions.
  - ANV BO allocation (`anv_device_alloc_bo`) and command emission callback `cmd_emit_timestamp`.
- **Integration role**
  - Optional instrumentation path tied to cmd buffer recording/submission; queues snapshots to `measure_device->queued_snapshots` for later gather.
- **Risks**
  - Silent data loss when batch buffer is full (warning once).
  - Secondary/simultaneous-use command buffers have explicit limitations.
  - Thread-safety correctness depends on mutex discipline around queue list.
- **Study notes**
  - Follow event interval logic carefully: snapshots are paired start/end entries; odd/even `index` invariants matter.
  - Understand how `intel_measure_gather` is invoked on reset/destroy/acquire to flush pending data.

---

### `sources/graphics/mesa/src/intel/vulkan_hasvk/anv_measure.h`
- **Purpose**: Public/internal interface and fast-path macros for measurement hooks.
- **Important symbols/config**
  - Function declarations for lifecycle and hooks (`_anv_measure_*`).
  - Guard macros (`anv_measure_snapshot`, `anv_measure_submit`, etc.) that short-circuit unless measurement is enabled (`unlikely(...)` checks).
- **Dependencies**
  - `anv_private.h`, `common/intel_measure.h`.
- **Integration role**
  - Included by command buffer and device paths; macros avoid overhead when measurement is off.
- **Risks**
  - Macro guards rely on correct initialization of `cmd_buffer->measure` and device config.
- **Study notes**
  - Use macros, not raw `_anv_measure_*`, in hot paths to preserve cheap disabled behavior.

---

### `sources/graphics/mesa/src/intel/vulkan_hasvk/anv_nir.h`
- **Purpose**: Declarations and small inline policy helpers for ANV NIR lowering pipeline.
- **Important symbols/config**
  - Pass entry points: `anv_nir_lower_multiview`, `anv_nir_lower_ycbcr_textures`, `anv_nir_lower_ubo_loads`, `anv_nir_apply_pipeline_layout`, `anv_nir_compute_push_layout`.
  - Inline address-format policies: `anv_nir_ssbo_addr_format`, `anv_nir_ubo_addr_format` based on `has_a64_buffer_access` and robustness flags.
- **Dependencies**
  - NIR core (`nir/nir.h`), ANV types (`anv_private.h`), ELK robustness enums.
- **Integration role**
  - Shared contract between shader compile stages and lowering implementations.
- **Risks**
  - Address-format selection here must stay synchronized with lowering code assumptions.
- **Study notes**
  - Treat this header as the “policy surface” for buffer addressing and pass sequencing.

---

### `sources/graphics/mesa/src/intel/vulkan_hasvk/anv_nir_apply_pipeline_layout.c`
- **Purpose**: Main descriptor/pipeline-layout lowering pass; rewrites Vulkan-style descriptor intrinsics/derefs/tex/image ops into backend-ready resource indices, addresses, and binding-table/bindless mappings.
- **Important symbols/config**
  - State struct: `apply_pipeline_layout_state` tracks per-set usage, offsets, descriptor buffer usage, dynamic buffers.
  - Core lowering helpers: `build_res_index`, `build_res_reindex`, `build_desc_addr`, `build_buffer_addr_for_res_index`, `lower_*` intrinsic handlers.
  - Binding map construction and scoring: `binding_info`, `compare_binding_infos`, prioritization into `map->surface_to_descriptor` / `sampler_to_descriptor`.
  - Hashing outputs: `_mesa_blake3_compute` for surface/sampler map fingerprints.
- **Dependencies**
  - NIR builder/lowering APIs, ANV descriptor layout metadata, ELK/NIR helpers, Mesa set util and Blake3.
- **Integration role**
  - Central transform between SPIR-V/NIR descriptor semantics and Intel hardware descriptor model; feeds pipeline bind map used by runtime binding state emission.
- **Risks**
  - High complexity around mixed address formats (A64 vs 32-bit index/offset), bindless fallbacks, dynamic offsets, and variable pointers.
  - Incorrect scoring/offset assignment can cause subtle descriptor aliasing or wrong resource fetches.
  - Gfx7 texture swizzle workaround and YCbCr/immutable-sampler plane handling are easy regression points.
- **Study notes**
  - Read in phases: usage discovery -> map allocation/scoring -> pre-pass direct SSBO lowering -> generic lowering.
  - Track invariants around `MAX_BINDING_TABLE_SIZE`, `MAX_SAMPLER_TABLE_SIZE`, and `BINDLESS_OFFSET`.

---

### `sources/graphics/mesa/src/intel/vulkan_hasvk/anv_nir_compute_push_layout.c`
- **Purpose**: Computes push-constant and pushed-UBO register layout for shader stages and rewrites `load_push_constant` to `load_uniform`.
- **Important symbols/config**
  - Main pass: `anv_nir_compute_push_layout`.
  - Validation: `anv_nir_validate_push_layout`.
  - Key policy knobs: stage type, backend scalar-vs-vec4 limits (64 vs 32 regs), robustness mask injection for UBO.
- **Dependencies**
  - ELK compiler analysis (`elk_nir_analyze_ubo_ranges`), NIR builders, ANV push-constant struct layout, Blake3 hashing.
- **Integration role**
  - Produces `prog_data` and `anv_pipeline_bind_map.push_ranges` consumed by backend compilation and command emission.
- **Risks**
  - Offsets depend on packed struct layout (`offsetof(anv_push_constants, ...)`); drift can silently corrupt uniforms.
  - Robustness path adds push-mask requirements; mismatch with backend expectations is high-impact.
- **Study notes**
  - Verify relationship between `push_start/push_end`, `nir->num_uniforms`, `nr_params`, and push range lengths.
  - Check compute special-case for subgroup ID reservation.

---

### `sources/graphics/mesa/src/intel/vulkan_hasvk/anv_nir_lower_multiview.c`
- **Purpose**: Implements Vulkan multiview lowering for non-compute shaders via instance/view-index rewriting and layer output propagation.
- **Important symbols/config**
  - Entrypoint: `anv_nir_lower_multiview`.
  - Helpers: `build_instance_id`, `build_view_index`, replacement callbacks for `load_view_index`.
  - Behavior split:
    - `view_mask==0`: replace with zero.
    - Fragment: replace with `load_layer_id`.
    - Other stages: derive/stage-pass view index, set `VARYING_SLOT_LAYER` (and optional `VIEW_INDEX`).
- **Dependencies**
  - NIR builder, util bit helpers, GLSL type helpers.
- **Integration role**
  - Shader-stage adaptation supporting VK_KHR_multiview semantics without native per-view execution in all cases.
- **Risks**
  - Assumes single entrypoint and <=16 views in VS instancing path.
  - Geometry stage must re-store outputs after each `EmitVertex`; missing this causes undefined outputs.
- **Study notes**
  - Follow how compacted view index maps through sparse `view_mask` remap nibble table.

---

### `sources/graphics/mesa/src/intel/vulkan_hasvk/anv_nir_lower_ubo_loads.c`
- **Purpose**: Lowers global-constant UBO load intrinsics into optimized uniform-block loads or guarded generic global loads.
- **Important symbols/config**
  - Core: `lower_ubo_load_instr`.
  - Pass wrapper: `anv_nir_lower_ubo_loads` (runs divergence analysis first).
  - Uses `ANV_UBO_ALIGNMENT` assumptions (64-byte chunk strategy for constant offsets).
- **Dependencies**
  - NIR intrinsic/builder APIs.
- **Integration role**
  - Micro-optimization/correctness pass for UBO constant memory access patterns before backend.
- **Risks**
  - Relies on alignment and offset assumptions; changes in alignment contracts could break extraction logic.
  - Bounded-load path adds control-flow/select logic; must preserve exact out-of-bounds zeroing semantics.
- **Study notes**
  - Distinguish fast path (non-divergent + const offset) vs general path (dynamic offset, optional bounds check).

---

### `sources/graphics/mesa/src/intel/vulkan_hasvk/anv_nir_lower_ycbcr_textures.c`
- **Purpose**: Lowers immutable-sampler YCbCr texture ops into explicit per-plane texture fetches + channel swizzle + YCbCr-to-RGB conversion.
- **Important symbols/config**
  - Entrypoint: `anv_nir_lower_ycbcr_textures`.
  - Key helpers: `create_plane_tex_instr_implicit`, `implicit_downsampled_coords`, `channel_to_component`, `swizzle_channel`.
  - Uses `vk_ycbcr_conversion` state (chroma offsets/reconstruction, component mapping, model/range).
- **Dependencies**
  - ANV format metadata, NIR tex ops, `vk_nir_convert_ycbcr.h`.
- **Integration role**
  - Ensures sampler conversion semantics in shader when immutable YCbCr conversion is attached.
- **Risks**
  - Only handles constant array index for descriptor array derefs here; non-constant array indices bail out.
  - Correctness sensitive to per-plane swizzle/bit-depth accounting and chroma siting adjustments.
- **Study notes**
  - Track component ordering carefully: internal accumulator uses Cr/Y/Cb-oriented mapping then conversion remap.

---

### `sources/graphics/mesa/src/intel/vulkan_hasvk/anv_perf.c`
- **Purpose**: Intel performance query/profiling integration for Vulkan extensions (`VK_INTEL_performance_query`, `VK_KHR_performance_query`), including metric config/stream setup and counter result translation.
- **Important symbols/config**
  - Init paths: `anv_physical_device_init_perf`, `anv_device_perf_init`, `anv_device_perf_open`.
  - Extension APIs: `anv_InitializePerformanceApiINTEL`, `anv_Acquire/ReleasePerformanceConfigurationINTEL`, `anv_QueueSetPerformanceConfigurationINTEL`, profiling lock APIs.
  - Counter enumeration/translation tables: `intel_perf_counter_unit_to_vk_unit`, `intel_perf_counter_data_type_to_vk_storage`.
  - Result writeback: `anv_perf_write_pass_results`.
- **Dependencies**
  - `intel_perf` and `intel_perf_mdapi` subsystems, i915 perf stream APIs, Vulkan object helpers, Blake3 for counter UUID derivation.
- **Integration role**
  - Bridges Vulkan query interfaces to Intel OA/pipeline counter infrastructure and command-stream collection requirements.
- **Risks**
  - Feature gating by GPU generation and perf revision; unsupported paths intentionally return extension/timeout/incomplete statuses.
  - Correctness depends on metric set lifecycle and perf FD management across queue/device operations.
  - Unit conversion edge (`US` -> ns multiply) is manual and easy to overlook.
- **Study notes**
  - Keep track of debug flag effects (`DEBUG_NO_OACONFIG`) because behavior differs substantially.
  - `n_perf_query_commands` sizing is derived from query field layout; required for command buffer emission sizing elsewhere.

