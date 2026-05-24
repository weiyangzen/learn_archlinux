# Research: sources/graphics/mesa/src/intel/vulkan/anv_nir_lower_unaligned_dispatch.c

Source group: `group-021556-5fef43fc8a65`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/intel/vulkan/anv_internal_kernels.h`
- **Purpose:** Defines packed parameter blocks passed from ANV CPU code to internal GPU kernels (indirect draws, query copy, memcpy, DGC variants, dump helper).
- **Important symbols/config:** `anv_gen_indirect_params`, `anv_query_copy_params`, `anv_memcpy_params`, `anv_dgc_gfx_params`, `anv_dgc_cs_params`, `anv_dgc_rt_params`, `anv_dgc_dump_params`; flags fields reference `ANV_GENERATED_FLAG_*`/`ANV_COPY_QUERY_FLAG_*`.
- **Dependencies:** `libintel_shaders.h` for `PACKED` and shared shader-side ABI assumptions.
- **Integration role:** ABI contract layer between command buffer emission code and precompiled/internal kernels that read these structs directly from memory.
- **Risks:** ABI fragility (packing/alignment/order must stay exact), generation-specific fields (`only used on Gfx9`) can be misused, mixed 32/64-bit fields require strict layout discipline.
- **Study notes:** Treat as wire format; any field addition/reorder requires synchronized kernel and host-side updates.

## `sources/graphics/mesa/src/intel/vulkan/anv_kmd_backend.c`
- **Purpose:** Runtime selector returning the kernel-mode-driver backend implementation.
- **Important symbols/config:** `anv_kmd_backend_get(enum intel_kmd_type)`, switch on `INTEL_KMD_TYPE_I915/XE/STUB`.
- **Dependencies:** Backend providers `anv_i915_kmd_backend_get`, `anv_xe_kmd_backend_get`, `anv_stub_kmd_backend_get`.
- **Integration role:** Single dispatch point used by device initialization to bind ANV to concrete KMD ops.
- **Risks:** Unsupported enum returns `NULL`; callers must handle this cleanly.
- **Study notes:** Minimal but central indirection seam for i915 vs xe behavior.

## `sources/graphics/mesa/src/intel/vulkan/anv_kmd_backend.h`
- **Purpose:** Declares KMD backend vtable and VM bind abstractions used by ANV.
- **Important symbols/config:** `struct anv_kmd_backend` function pointers (`gem_create`, `gem_mmap`, `vm_bind`, `queue_exec_locked`, etc.); `enum anv_vm_bind_op`; `enum anv_vm_bind_flags` (`ANV_VM_BIND_FLAG_SIGNAL_BIND_TIMELINE`); `struct anv_vm_bind`.
- **Dependencies:** Vulkan core types, sync primitives (`vk_sync_wait/signal`), Intel device/KMD enums.
- **Integration role:** Defines the contract implemented by i915/xe/stub backends and consumed by core device/queue/BO code.
- **Risks:** Locking contract split (`queue_exec_locked` vs `queue_exec_async`) is easy to misuse; backend divergence can cause subtle behavior differences.
- **Study notes:** Read alongside backend-specific implementations to understand policy vs mechanism split.

## `sources/graphics/mesa/src/intel/vulkan/anv_measure.c`
- **Purpose:** Implements command-buffer/device-level performance measurement capture and publishing.
- **Important symbols/config:** `anv_measure_*` lifecycle (`device_init`, `init`, `reset`, `destroy`, `submit`, `acquire`); snapshot helpers `anv_measure_start_snapshot`/`anv_measure_end_snapshot`; config gates via `intel_measure_config`.
- **Dependencies:** `common/intel_measure.h`, ANV BO allocation/release, timestamp emit callback `device->cmd_emit_timestamp`, atomics and mutex/list utilities.
- **Integration role:** Hooks into command recording/submission/frame acquire paths to gather GPU timestamps or CPU-only timing depending on config.
- **Risks:** Explicit unsupported path for reused command buffers without reset; drops data when batch full; simultaneous-use secondary buffers are warned/skipped; correctness depends on matching begin/end snapshot pairing.
- **Study notes:** Key behavior pivots on `cpu_measure`, `event_interval`, engine class (copy/video capture points), and filtering by shader/renderpass flags.

## `sources/graphics/mesa/src/intel/vulkan/anv_measure.h`
- **Purpose:** Public interface and lightweight gating macros for measurement hooks.
- **Important symbols/config:** APIs `_anv_measure_*` plus macro wrappers `anv_measure_snapshot`, `anv_measure_submit`, etc. guarded by `unlikely(...)`.
- **Dependencies:** `anv_private.h`, shared `intel_measure` types.
- **Integration role:** Keeps call sites cheap when measurement is disabled while preserving explicit hook points.
- **Risks:** Macro-based gating relies on valid `cmd_buffer->measure` / device config state; misuse in new call paths can bypass intended lifecycle.
- **Study notes:** Entry points map directly to implementation functions in `anv_measure.c`.

## `sources/graphics/mesa/src/intel/vulkan/anv_nir.h`
- **Purpose:** Central ANV NIR pass interface plus helper macros for driver push constants/uniform loads.
- **Important symbols/config:** `anv_load_driver_uniform*` macros; address-format helpers `anv_nir_ssbo_addr_format`/`anv_nir_ubo_addr_format`; pass declarations (`apply_pipeline_layout`, `compute_push_layout`, descriptor/resource lowering, multiview, analysis passes).
- **Dependencies:** NIR core, ANV private types, BRW robustness flags.
- **Integration role:** Shared API surface connecting pipeline compilation stages across multiple pass source files.
- **Risks:** Macro offset helpers tightly couple to `struct anv_push_constants` layout.
- **Study notes:** `anv_pipeline_push_map` lifetime comment is important: temporary mapping between layout-apply and push-layout computation.

## `sources/graphics/mesa/src/intel/vulkan/anv_nir_apply_pipeline_layout.c`
- **Purpose:** Major lowering pass that maps Vulkan descriptors to ANV/Intel resource representations and builds binding/sampler/push maps.
- **Important symbols/config:** `apply_pipeline_layout_state`; resource-index pack/unpack (`build_res_index`, `unpack_res_index`); binding table builders (`build_packed_binding_table`, `build_device_bindable_binding_table`); lowering passes (`lower_direct_buffer_instr`, `apply_pipeline_layout`); final entry `anv_nir_apply_pipeline_layout`.
- **Dependencies:** NIR builder/passes, BRW/NIR helpers, descriptor layout metadata, genxml bitfield helpers, hashing (`_mesa_blake3_compute`).
- **Integration role:** Converts high-level descriptor intrinsics/derefs/tex/image ops into concrete BTI or bindless/A64-style accesses and emits deterministic bind maps used by later compiler and runtime state programming.
- **Risks:** Extremely stateful/branchy logic (descriptor layout type, LSC availability, bindless constraints, dynamic offsets, embedded samplers, HW workarounds); small mistakes in offset/stride packing can silently break resource access.
- **Study notes:** Understand this in phases: usage discovery -> table assignment -> direct-buffer opportunistic lowering -> general intrinsic lowering -> bind map hashing.

## `sources/graphics/mesa/src/intel/vulkan/anv_nir_clear_shader_analysis.c`
- **Purpose:** Heuristic analysis pass to classify shaders as “clear/init memory” style.
- **Important symbols/config:** `struct clear_state`; `intrin_analysis`; return flags `ANV_PIPELINE_BEHAVIOR_CLEAR_TYPED` and `ANV_PIPELINE_BEHAVIOR_CLEAR_UNTYPED` via `anv_nir_clear_shader_analysis`.
- **Dependencies:** NIR intrinsic traversal and `enum anv_pipeline_behavior`.
- **Integration role:** Supplies pipeline behavior hints when all stores are constant-valued.
- **Risks:** Conservative but heuristic; atomics count as writes but never constant, so mixed patterns quickly disable classification.
- **Study notes:** Newer file (2026) with narrow scope; likely intended for scheduling/cache policy decisions elsewhere.

## `sources/graphics/mesa/src/intel/vulkan/anv_nir_compute_push_layout.c`
- **Purpose:** Computes final push-constant/push-UBO layout and lowers eligible loads to push/inline data paths.
- **Important symbols/config:** `gather_push_data`, `compute_final_push_range`, `anv_nir_compute_push_layout`; lowering helpers `lower_ubo_or_pointer_to_push_data_intel`, `lower_to_push_data_intel`, `lower_to_inline_data_intel`; validation/shrink helpers.
- **Dependencies:** BRW compiler device info and prog_data, push-range analysis (`anv_nir_analyze_push_constants_ranges`), NIR passes, hash utilities.
- **Integration role:** Decides what gets pushed vs pulled, programs `map->push_ranges`, updates `prog_data` params/workaround fields, and rewrites IR loads accordingly.
- **Risks:** Hardware limits (max ranges/registers), stage-specific quirks, and workaround-dependent padding make this fragile; incorrect range shrinking can desync shader expectations and runtime payload.
- **Study notes:** This is the bridge from abstract descriptor/push usage to concrete backend payload layout.

## `sources/graphics/mesa/src/intel/vulkan/anv_nir_lower_descriptor_heap.c`
- **Purpose:** Lowers descriptor-heap style NIR operations to Intel bindless handles/descriptor memory loads.
- **Important symbols/config:** handle builders (`build_surface_handle`, `build_sampler_handle`, `build_descriptor_addr`), intrinsic lowerers for heap image/buffer/param ops, entry `anv_nir_lower_descriptor_heap`.
- **Dependencies:** NIR builder, genxml RENDER_SURFACE_STATE fields, physical-device feature checks (`intel_has_extended_bindless`, `buffer_length_in_aux_addr`).
- **Integration role:** Enables VK descriptor-buffer/heap-oriented shader paths by translating heap offsets into backend-understandable resource accesses.
- **Risks:** Hardware-format parsing of surface state fields is error-prone; non-uniform and 64-bit atomic constraints affect lowering viability.
- **Study notes:** Conceptually parallels parts of `anv_nir_apply_pipeline_layout.c` but starts from heap-offset intrinsics instead of set/binding intrinsics.

## `sources/graphics/mesa/src/intel/vulkan/anv_nir_lower_driver_values.c`
- **Purpose:** Replaces generic intrinsics for driver-provided values with ANV-specific uniform/reloc loads.
- **Important symbols/config:** lowerers for `load_constant`, `load_base_workgroup_id`, `load_subgroup_id`, `load_ray_query_global_intel`, `load_num_workgroups`; entry `anv_nir_lower_driver_values`.
- **Dependencies:** driver uniform macros, reloc constants, device version checks.
- **Integration role:** Normalizes shader IR to ANV runtime data plumbing (push constants/indirect dispatch metadata).
- **Risks:** Sentinel-based indirect `num_workgroups` path (`UINT32_MAX` in x component) requires producer/consumer agreement.
- **Study notes:** Small pass but critical for compute/ray query correctness across generations.

## `sources/graphics/mesa/src/intel/vulkan/anv_nir_lower_multiview.c`
- **Purpose:** Implements Vulkan multiview lowering via primitive replication when possible, otherwise instancing-based emulation.
- **Important symbols/config:** `anv_nir_lower_multiview`, `anv_check_for_primitive_replication`; helper state for remapping instance/view indices.
- **Dependencies:** NIR multiview helpers, util bit operations, debug option `ANV_PRIMITIVE_REPLICATION_MAX_VIEWS`.
- **Integration role:** Rewrites `load_view_index` and related outputs (`VARYING_SLOT_LAYER`, optional view-index varying) across non-compute stages.
- **Risks:** Stage/topology constraints for replication are strict; remap logic assumes <=16 views in instancing path.
- **Study notes:** Two-path design is key: performance-oriented replication vs broadly compatible instance-math approach.

## `sources/graphics/mesa/src/intel/vulkan/anv_nir_lower_resource_intel.c`
- **Purpose:** Post-processing for `resource_intel` intrinsics: push-block index fixups and bindless handle/source compaction.
- **Important symbols/config:** `anv_nir_update_resource_intel_block`, `anv_nir_lower_resource_intel`; checks for `nir_resource_intel_pushable`, `nir_resource_intel_bindless`, embedded samplers.
- **Dependencies:** NIR intrinsic mutation, descriptor layout type, physical-device bindless capabilities.
- **Integration role:** Ensures push promotion metadata is accurate and reduces shader instructions for bindless resource handle construction.
- **Risks:** Pass ordering is mandatory (before/after push-layout as comments state); wrong order degrades or breaks push detection.
- **Study notes:** This is a cleanup/optimization pass with correctness impact on pushable arrayed bindings.

## `sources/graphics/mesa/src/intel/vulkan/anv_nir_lower_ubo_loads.c`
- **Purpose:** Lowers UBO global-constant load forms into optimized global constant loads with optional bounds/null-cacheline fallback.
- **Important symbols/config:** `lower_ubo_load_addr`, `lower_ubo_load_instr`, `anv_nir_lower_ubo_loads`; handles `load_global_constant_offset` and `..._bounded`.
- **Dependencies:** reloc IDs for null cacheline address, NIR extract/mask ops, `ANV_UBO_ALIGNMENT`.
- **Integration role:** Improves constant-offset UBO access efficiency and enforces robust bounded behavior.
- **Risks:** Alignment and suboffset extraction logic is subtle; bounded masking path depends on correct vector mask construction.
- **Study notes:** Distinguishes uniform+constant-offset fast path from general dynamic path.

## `sources/graphics/mesa/src/intel/vulkan/anv_nir_lower_unaligned_dispatch.c`
- **Purpose:** Inserts early-return guard for compute invocations beyond `cs.unaligned_invocations_x`.
- **Important symbols/config:** `anv_nir_lower_unaligned_dispatch`; compares `global_invocation_id.x` against driver uniform and emits `nir_jump_return`.
- **Dependencies:** NIR builder and driver-uniform load helper.
- **Integration role:** Shader-side guard for dispatch granularity/unaligned tail handling.
- **Risks:** Only checks X dimension; correctness depends on upstream convention that only X tail needs suppression.
- **Study notes:** Very focused pass, likely paired with dispatch setup that encodes valid X span.

## `sources/graphics/mesa/src/intel/vulkan/anv_nir_push_constants_analysis.c`
- **Purpose:** Analyzes candidate UBO/pointer accesses to choose high-value push ranges.
- **Important symbols/config:** `anv_nir_analyze_push_constants_ranges`; block/range scoring (`benefit`, `length`, `score`), `push_block_info.offsets` bitmap, pointer-pattern matcher `anv_nir_is_pushable_pointer`.
- **Dependencies:** hash table + dynarray utilities, NIR traversal, `anv_pipeline_push_map`.
- **Integration role:** Feeds `anv_nir_compute_push_layout` with ranked candidate ranges for promotion under push-register limits.
- **Risks:** Heuristic ranking may miss profitable combinations; intentionally does not merge nearby ranges, so fragmentation can reduce gains.
- **Study notes:** Read with compute-push-layout file to see how ranked ranges are truncated and integrated with driver/app push constants.

