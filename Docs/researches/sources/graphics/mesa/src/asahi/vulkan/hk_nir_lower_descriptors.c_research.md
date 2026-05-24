# Research: sources/graphics/mesa/src/asahi/vulkan/hk_nir_lower_descriptors.c

Source group: `group-020809-76827bc2a5d2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/asahi/vulkan/hk_nir_lower_descriptors.c`
- Purpose: NIR lowering pass that rewrites Vulkan descriptor/sysval/image/texture access into AGX-friendly root-table, bindless, and explicit-address forms.
- Important symbols/configuration: `lower_descriptors_ctx`, `load_descriptor()`, `hk_lower_uvs_index()`, SSBO-specific `lower_ssbo_*` path, `clamp_desc_array_bounds` derived from pipeline robustness.
- Dependencies: NIR builder/intrinsics APIs, Honeykrisp descriptor layout types (`hk_descriptor_set_layout*`), AGX ABI/root descriptor offsets, Vulkan descriptor enums.
- Integration role: Called from shader lowering (`hk_nir_lower_descriptors`); runs in two passes (general lowering, then complex SSBO lowering) before explicit IO/address-mode lowering.
- Risks: `lower_load_constant()` is currently `UNREACHABLE` (TODO); several hard assumptions (`.w` offset zero, stride packing into high bits); behavior depends heavily on correct root table layout.
- Study notes: Track how resource index/reindex chains are folded (`is_idx_intrin`), and how robustness toggles clamping and bounded address formats.

## FILE: `sources/graphics/mesa/src/asahi/vulkan/hk_nir_passthrough_gs.c`
- Purpose: Builds a passthrough geometry shader that forwards VS/TES outputs to GS outputs and emits matching primitive topology.
- Important symbols/configuration: `hk_nir_passthrough_gs()`, `hk_passthrough_gs_key`, primitive reduction logic (`u_reduced_prim`), clip/cull combined-slot handling, optional XFB cloning.
- Dependencies: NIR builder, `nir_xfb_info`, Mesa primitive helpers, shader varying slot enums.
- Integration role: Internal helper for pipelines needing a GS stage (including transform-feedback-related flows) without custom GS logic.
- Risks: Explicitly masks out bounding-box varyings (`XXX` comment); relies on prior preprocess/lowering ordering for some semantics.
- Study notes: The clip/cull remap path is subtle (`*_DIST1` folded into slot 0 with offset); verify component counts for partial clip/cull arrays.

## FILE: `sources/graphics/mesa/src/asahi/vulkan/hk_physical_device.c`
- Purpose: Physical-device bring-up and capability publication (extensions, features, properties), memory/queue/sync setup, WSI init, and memory-budget queries.
- Important symbols/configuration: `hk_get_device_extensions()`, `hk_get_device_features()`, `hk_get_device_properties()`, `hk_create_drm_physical_device()`, `HK_SYSMEM` override, pipeline cache UUID hashing.
- Dependencies: DRM (`xf86drm`), Asahi AGX device APIs, Vulkan runtime helpers (`vk_physical_device_*`, syncobj helpers), WSI common.
- Integration role: Central Vulkan ICD device discovery/initialization path; provides advertised Vulkan profile and runtime heap/queue topology.
- Risks: Large hardcoded capability table can drift from real behavior; several TODO/FIXME markers (e.g., `timestampPeriod`, sparse/image edge cases); error cleanup has fragile branches (e.g., `master_fd` close checks).
- Study notes: Good file to map claimed Vulkan feature bits to implementation maturity; also captures memory-budget policy (90% budget cap and heap usage accounting).

## FILE: `sources/graphics/mesa/src/asahi/vulkan/hk_physical_device.h`
- Purpose: Declares `hk_physical_device` state and public physical-device lifecycle APIs.
- Important symbols/configuration: `struct hk_physical_device`, `struct hk_memory_heap`, `struct hk_queue_family`, `hk_create_drm_physical_device()`, `HK_USE_WSI_PLATFORM` define.
- Dependencies: AGX device structs, Vulkan physical-device base types, sync and WSI headers.
- Integration role: Shared contract for device creation/destruction and runtime state consumed by queue/memory/WSI/shader code.
- Risks: Fixed-size arrays (`mem_heaps[3]`, `queue_families[3]`) require call sites to stay within limits.
- Study notes: `dev` field is reused for memory-budget reporting; `debug_compile_lock` couples here with shader compilation paths.

## FILE: `sources/graphics/mesa/src/asahi/vulkan/hk_private.h`
- Purpose: Driver-wide constants, small utility structs/macros, and perf debug logging helpers.
- Important symbols/configuration: limits like `HK_MAX_SETS`, `HK_MAX_DYNAMIC_BUFFERS`, `HK_MAX_DESCRIPTORS`, alignments (`HK_MIN_*`), `hk_addr_range`, `perf_debug*` macros.
- Dependencies: Vulkan util/log wrappers and AGX debug flag usage.
- Integration role: Core configuration header included across most Vulkan driver units.
- Risks: Constants encode ABI/contracts across compiler/runtime; mismatches can silently corrupt descriptor or bounds assumptions.
- Study notes: `HK_SSBO_BOUNDS_CHECK_ALIGNMENT` and descriptor/memory limits directly influence shader lowering and properties advertisement.

## FILE: `sources/graphics/mesa/src/asahi/vulkan/hk_query_pool.c`
- Purpose: Implements Vulkan query pool lifecycle and operations (reset, begin/end, timestamp write, CPU result readback, GPU copy).
- Important symbols/configuration: `hk_query_pool` BO layout (`query_start`, `query_stride`), `hk_reports_per_query()`, availability handling (`hk_has_available`), timeout (`HK_QUERY_TIMEOUT`), multiview zero-fill behavior.
- Dependencies: libagx query/copy/reset helpers, command-buffer control stream hooks, descriptor table for occlusion remap, Vulkan query APIs.
- Integration role: Bridges Vulkan query semantics to AGX hardware/query buffers and command stream operations.
- Risks: Pipeline-stat query availability timing is marked questionable (`XXX`); timeout path can device-loss after 2s; timestamp path has explicit flush/split behavior with performance implications.
- Study notes: Understand the two storage models: direct per-pool report data vs occlusion indirection through global occlusion descriptor table.

## FILE: `sources/graphics/mesa/src/asahi/vulkan/hk_query_pool.h`
- Purpose: Declares query-pool object layout used by query implementation.
- Important symbols/configuration: `struct hk_query_pool` fields (`query_start`, `query_stride`, `bo`, timestamp `handle`, `oq_queries`).
- Dependencies: Vulkan `vk_query_pool` base type, AGX BO forward declaration.
- Integration role: Shared object definition for query API entrypoints and command encoding.
- Risks: BO mapping/lifetime assumptions are implicit; timestamp `handle` validity must match kernel binding state.
- Study notes: `oq_queries` is critical for cleanup and occlusion-index remap management.

## FILE: `sources/graphics/mesa/src/asahi/vulkan/hk_queue.c`
- Purpose: Queue submission engine, including normal submit, empty submit sync propagation, sparse bind processing, command packing, and DRM submit ioctl dispatch.
- Important symbols/configuration: `queue_submit_empty`, `queue_submit_looped`, `asahi_fill_{cdm,vdm}_command`, sparse bind builder (`hk_bind_builder`), priority mapping, queue init/finish.
- Dependencies: DRM syncobj + Asahi submit UAPI, command-buffer/control-stream structs, image/buffer memory layout helpers, util dynarray/list.
- Integration role: Runtime execution boundary between Vulkan queue submits and kernel command queues/synchronization.
- Risks: Submit failure path asserts/crashes (`assert(0)` after ioctl error); wait dedup is O(n²); batching >1 command per submit intentionally disabled due known flakes.
- Study notes: Sparse image bind logic includes miptail special handling and RW/RO shadow mappings; this is key for sparse residency correctness.

## FILE: `sources/graphics/mesa/src/asahi/vulkan/hk_queue.h`
- Purpose: Declares queue object and queue lifecycle APIs.
- Important symbols/configuration: `struct hk_queue` with DRM queue id, syncobj, virt ring index, and timeline tracking; `hk_queue_init/finish`.
- Dependencies: Vulkan queue base and private driver types.
- Integration role: Shared queue state used by submission, sync, and device management.
- Risks: Timeline value monotonicity is central to correctness; misuse breaks fence/semaphore ordering.
- Study notes: `virt_ring_idx = priority + 1` convention is consumed by virtio submit path.

## FILE: `sources/graphics/mesa/src/asahi/vulkan/hk_sampler.c`
- Purpose: Vulkan sampler creation/destruction and translation into AGX packed sampler descriptors, including custom-border and YCbCr plane handling.
- Important symbols/configuration: `pack_sampler()`, address/filter/compare translators, `is_border_color_custom()`, per-plane sampler heap allocation, `lod_bias_fp16`.
- Dependencies: AGX sampler pack formats, Vulkan sampler helpers, YCbCr conversion state, sampler heap management.
- Integration role: Produces hardware sampler handles and metadata consumed later by descriptor lowering and shader sampling paths.
- Risks: Custom-border emulation depends on dual-plane strategy and perf toggles (`HK_PERF(..., NOBORDER)`); sampler heap pressure is explicitly constrained.
- Study notes: Border-color component mapping (`SAMPLER_BORDER_COLOR_COMPONENT_MAPPING_CREATE_INFO_EXT`) is handled at creation time and stored in `custom_border`.

## FILE: `sources/graphics/mesa/src/asahi/vulkan/hk_sampler.h`
- Purpose: Defines `hk_sampler` object layout.
- Important symbols/configuration: `custom_border`, `has_border`, `plane_count`, `lod_bias_fp16`, `planes[2]` hardware references.
- Dependencies: Device/physical/private headers and Vulkan sampler base structs.
- Integration role: Object shared between descriptor layout, shader lowering (custom border/min LOD paths), and sampler heap lifetime management.
- Risks: Plane count capped at 2; assumptions must stay aligned with creation logic.
- Study notes: Stores both API-level sampler metadata (`vk_sampler`) and hardware handle(s).

## FILE: `sources/graphics/mesa/src/asahi/vulkan/hk_shader.c`
- Purpose: Main shader pipeline: NIR preprocess/lowering, feature/robustness handling, variant compilation, fast-linking, upload, serialization/deserialization, and executable introspection.
- Important symbols/configuration: `hk_lower_nir()`, `hk_compile_nir()`, stage keys (`hk_vs_key`, `hk_fs_key`), custom border/min LOD lowering passes, `hk_fast_link()`, `hk_device_shader_ops`.
- Dependencies: NIR core + many AGX-specific lowering/compile/link helpers, Vulkan shader framework, pipeline state/features, descriptor layouts.
- Integration role: Converts SPIR-V/NIR into AGX binaries and runtime shader objects used by graphics/compute pipelines and shader objects.
- Risks: Multiple TODO/heuristic paths (multiview duplication hack, robustness shortcuts, partial IR reporting); `hk_deserialize_shader()` re-initializes `linked.lock` after `hk_init_link_ht()` which is worth auditing.
- Study notes: Read in this order: preprocess (`hk_preprocess_nir_internal`) -> lowering (`hk_lower_nir`) -> per-stage variant assembly (`hk_compile_shader`) -> backend compile/upload (`hk_compile_nir`, `hk_upload_shader`).

## FILE: `sources/graphics/mesa/src/asahi/vulkan/hk_shader.h`
- Purpose: Declares shader object model, variant taxonomy, compile/link APIs, and shared helper contracts for descriptor/UVS lowering.
- Important symbols/configuration: `hk_shader_info`, variant enums (`HK_VS_VARIANT_*`, `HK_GS_VARIANT_*`), `hk_api_shader`, `hk_linked_shader`, `hk_buffer_addr_format()`.
- Dependencies: AGX compile/link/USC types, NIR XFB, Vulkan shader/pipeline cache interfaces.
- Integration role: Type backbone connecting shader compilation, pipeline linking, command encoding, and cache serialization.
- Risks: Packed/bitfield structs rely on ABI/layout assumptions (`static_assert`s); large embedded XFB arrays can be easy to misuse.
- Study notes: `hk_buffer_addr_format()` is the key robustness-to-address-mode bridge reused by SPIR-V options and explicit IO lowering.

## FILE: `sources/graphics/mesa/src/asahi/vulkan/hk_wsi.c`
- Purpose: Initializes/finalizes WSI integration and defines present-capability checks.
- Important symbols/configuration: `hk_init_wsi()`, `hk_finish_wsi()`, `hk_wsi_proc_addr()`, `hk_wsi_can_present_on_device()` (rejects virtio, allows platform bus).
- Dependencies: WSI common layer, DRM device query, instance options.
- Integration role: Hooks physical device into Mesa Vulkan WSI stack for swapchain/present operations.
- Risks: Present support decision is intentionally narrow (platform bus, non-virtio), so environment mismatches can disable presentation.
- Study notes: `supports_scanout=false` and `supports_modifiers=true` are explicit policy choices worth validating against platform behavior.

## FILE: `sources/graphics/mesa/src/asahi/vulkan/hk_wsi.h`
- Purpose: WSI API declarations for physical-device lifecycle integration.
- Important symbols/configuration: `hk_init_wsi()`, `hk_finish_wsi()`.
- Dependencies: `hk_physical_device` definition.
- Integration role: Lightweight interface consumed by physical-device create/destroy paths.
- Risks: Minimal on its own; correctness depends on paired init/finish calls.
- Study notes: Keep include layering simple; this header is intentionally thin.

## FILE: `sources/graphics/mesa/src/asahi/vulkan/meson.build`
- Purpose: Build manifest for Honeykrisp Vulkan driver objects, generated entrypoints, static `libhk`, shared ICD library, and ICD JSON targets.
- Important symbols/configuration: `hk_files`, `hk_entrypoints` custom target, dependency list `hk_deps`, `libhk`, `libvulkan_asahi`, ICD generation (`asahi_icd`, `_dev_icd`), `VK_DRIVER_FILES` devenv export.
- Dependencies: Vulkan XML generators, Python tooling, Mesa/Asahi internal libs, libdrm/NIR/Vulkan util/wsi deps.
- Integration role: Defines how all source units in this work item become the Vulkan driver binary and runtime manifest.
- Risks: API-version string is hardcoded (`1.4`) in ICD generation; missing file list updates will silently omit new sources.
- Study notes: Useful entry point for mapping source-to-binary integration and generated entrypoint flow.

