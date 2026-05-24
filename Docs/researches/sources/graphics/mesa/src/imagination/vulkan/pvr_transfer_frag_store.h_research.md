# Research: sources/graphics/mesa/src/imagination/vulkan/pvr_transfer_frag_store.h

Source group: `group-021446-6cd00c149a0e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/imagination/vulkan/pvr_formats.h`
- Purpose: Central format abstraction layer for PowerVR Vulkan, mapping `VkFormat` to TPU/PBE/hardware-specific format semantics and transfer shader pixel-source modes.
- Important symbols/configuration: `enum pvr_pbe_accum_format`; large `enum pvr_transfer_pbe_pixel_src` (hash-sensitive `*_NUM = 54`); bind flags (`PVR_BIND_*`); `struct pvr_format{ tex/depth/stencil/bind }`; inline helpers like `pvr_vk_format_is_fully_normalized()` and `pvr_vk_format_get_common_color_channel_count()`.
- Dependencies: Mesa format utilities (`util/format/u_formats.h`), Vulkan format helpers (`vk_format.h`), per-arch dispatch (`PVR_PER_ARCH` from `pvr_macros.h`).
- Integration role: Used by image/transfer/render setup paths to choose swizzles, pack modes, accum formats, and hardware compatibility checks.
- Risks: `PVR_TRANSFER_PBE_PIXEL_SRC_NUM` is explicitly tied to shader hashing logic (commented FIXME), so enum reorder/additions can silently break cache/hash compatibility.
- Study notes: The depth/stencil conversion tables in comments document intended transfer behavior and are key to understanding DS blit/merge shader selection.

### FILE: `sources/graphics/mesa/src/imagination/vulkan/pvr_framebuffer.h`
- Purpose: Declares framebuffer-side runtime structures connecting Vulkan framebuffer objects to render-state, render-target datasets, and SPM state.
- Important symbols/configuration: `struct pvr_render_target` (`rt_dataset[]`, `valid_mask`, mutex); `struct pvr_render_state` (PPP state BO, render targets, SPM scratch/EOT/bgobj arrays); `struct pvr_framebuffer`.
- Dependencies: `pvr_limits.h` (`PVR_MAX_MULTIVIEW`), Vulkan object framework (`vk_object.h`), list management.
- Integration role: Bridge between render-pass HW setup and actual per-framebuffer GPU state allocations.
- Risks: `valid_mask` + `rt_dataset[]` consistency is critical; concurrent access protection exists (`pthread_mutex_t`) but correctness depends on callers.
- Study notes: `pvr_arch_render_state_setup()` is arch-specialized, so behavior differs by backend generation despite shared struct layout.

### FILE: `sources/graphics/mesa/src/imagination/vulkan/pvr_free_list.c`
- Purpose: Implements PM free-list creation/destruction used for parameter-buffer page management.
- Important symbols/configuration: alignment rules derived from `ROGUE_BIF_PM_FREELIST_BASE_ADDR_ALIGNSIZE`, SLC cache line, entry size (`uint32_t` per page), runtime cap `max_free_list_size`.
- Dependencies: device runtime info, winsys free-list ops, BO allocator, HW utils (`pvr_get_slc_cache_line_size`).
- Integration role: Produces driver-level `pvr_free_list` wrapping BO + winsys freelist object for render-target datasets/SPM.
- Risks: Commented FIXME on GPU-uncached mapping vs SLC alignment rationale suggests architectural uncertainty; potential future cleanup needed.
- Study notes: The size-alignment derivation comment is important for understanding why free-list sizes are much larger than raw page counts imply.

### FILE: `sources/graphics/mesa/src/imagination/vulkan/pvr_free_list.h`
- Purpose: Public API/type for free-list lifecycle.
- Important symbols/configuration: `struct pvr_free_list { device, size, bo, ws_free_list }`; `pvr_free_list_create/destroy`.
- Dependencies: Vulkan core types, forward-declared BO/device/winsys structs.
- Integration role: Shared handle passed into winsys and RT dataset logic.
- Risks: Header guard end comment says `PVR_FREE_LIST` while macro is `PVR_FREE_LIST_H` (cosmetic inconsistency).
- Study notes: `size` is BO storage size for free-list entries, not directly PM page count.

### FILE: `sources/graphics/mesa/src/imagination/vulkan/pvr_hw_pass.h`
- Purpose: Defines compiled hardware render-pass schedule representation (`hwsetup`) derived from logical Vulkan subpasses.
- Important symbols/configuration: resolve/access enums (`pvr_resolve_type`, `pvr_renderpass_hwsetup_input_access`), `struct pvr_renderpass_hwsetup_render/subpass/eot_surface`, `subpass_map`.
- Dependencies: `pvr_mrt.h` (`usc_mrt_setup`, load-op state), Vulkan load/resolve enums, per-arch create/destroy entrypoints.
- Integration role: Core intermediate model consumed by framebuffer/render-state setup and job submission planning.
- Risks: Many pointer-owned arrays (`color_initops`, `input_access`, `eot_surfaces`) imply complex allocation/lifetime discipline.
- Study notes: Tracks both on-chip initialization and end-of-tile stores/resolves, making it the key object for merge/split render decisions.

### FILE: `sources/graphics/mesa/src/imagination/vulkan/pvr_image.c`
- Purpose: Implements image creation/init/layout/memory-bind/subresource-layout logic for PowerVR images.
- Important symbols/configuration: memory layout selection (`LINEAR`, `TWIDDLED`, `3DTWIDDLED`), DRM modifier handling (currently linear-only), per-plane physical extent + mip layout computation, `get_pbe_stride_align()`.
- Dependencies: Vulkan image helpers (`vk_image_*`), format/ycbcr utilities, WSI swapchain helpers, memory binding helpers (`pvr_bind_memory`).
- Integration role: Produces canonical image plane/mip metadata consumed by descriptors, render attachment setup, and layout queries.
- Risks: In `pvr_image_init()`, failed `pvr_pick_modifier()` only triggers `assert` without error return path; in non-assert builds this can continue with invalid state.
- Study notes: Layer-size logic deliberately includes full mip-chain padding to 1x1x1 for HW stride expectations; important for address calculations.

### FILE: `sources/graphics/mesa/src/imagination/vulkan/pvr_image.h`
- Purpose: Defines image/image-view structures and plane/aspect helpers.
- Important symbols/configuration: `struct pvr_mip_level`, `struct pvr_image_plane`, `struct pvr_image` (`plane_count`, `alignment`, `total_size`), aspect-to-plane mapping helpers, `struct pvr_image_view` with prepacked descriptor words.
- Dependencies: Vulkan base image/image_view structs, common PVR descriptor/memory-layout types.
- Integration role: Shared data model used by image init, descriptor updates, render/transfer code.
- Risks: `mip_levels[14]` is fixed-size; safety depends on `vk.mip_levels` validation upstream.
- Study notes: `pvr_single_plane*()` asserts are deliberate guardrails to prevent accidental multiplanar misuse.

### FILE: `sources/graphics/mesa/src/imagination/vulkan/pvr_instance.c`
- Purpose: Vulkan instance creation/destruction and physical-device enumeration over DRM nodes.
- Important symbols/configuration: instance extension table, DRM compatibility probes (`pvr_drm_device_is_compatible*`), DRI option table parsing, build SHA extraction via build-id.
- Dependencies: libdrm, Mesa vk framework, WSI entrypoints/options, debug/driconf subsystems.
- Integration role: Entry point that discovers render/display nodes, initializes per-instance config, and wires physical-device enumerate/destroy callbacks.
- Risks: Enumeration chooses first compatible platform render node; multi-device systems may need more nuanced policy.
- Study notes: `vk_icdGetInstanceProcAddr` exported explicitly for loader/`LD_PRELOAD` interoperability.

### FILE: `sources/graphics/mesa/src/imagination/vulkan/pvr_instance.h`
- Purpose: Defines `pvr_instance` wrapper over `vk_instance`.
- Important symbols/configuration: `active_device_count`, DRI option caches, `driver_build_sha`, `force_vk_vendor`.
- Dependencies: `vk_instance.h`, xmlconfig, blake3 constants.
- Integration role: Shared state between instance-level create path and physical-device init/properties.
- Risks: `force_vk_vendor` user override can intentionally skew vendorID reporting.
- Study notes: `driver_build_sha` feeds UUID/pipeline-cache identity downstream.

### FILE: `sources/graphics/mesa/src/imagination/vulkan/pvr_job_common.h`
- Purpose: Shared render-job PBE state packing interfaces and surface/render parameter contracts.
- Important symbols/configuration: `enum pvr_pbe_gamma`; `struct pvr_pbe_surf_params`; `struct pvr_pbe_render_params`; per-arch helpers (`pbe_pack_state`, `pbe_get_src_format_and_gamma`, `setup_tiles_in_flight`).
- Dependencies: Rogue HW defs/enums, device/runtime info, common types.
- Integration role: Standardizes inputs to low-level PBE control-word generation.
- Risks: Struct comments indicate partial/legacy semantics (`with_packed_usc_channel` nuances), easy to misuse without arch-specific context.
- Study notes: `pvr_pbe_surf_params` mixes format metadata with address/layout/clip-affecting values, so callsites must ensure coherent population.

### FILE: `sources/graphics/mesa/src/imagination/vulkan/pvr_job_compute.h`
- Purpose: Declares compute job submission interface.
- Important symbols/configuration: `pvr_arch_compute_job_submit(ctx, sub_cmd, wait, signal_sync)`.
- Dependencies: compute context/subcommand types, Vulkan sync abstraction.
- Integration role: Queue submission path hook for compute workloads.
- Risks: Minimal header, so ordering/synchronization semantics are hidden in arch implementation.
- Study notes: Uses `PVR_PER_ARCH`, consistent with render/transfer submission model.

### FILE: `sources/graphics/mesa/src/imagination/vulkan/pvr_job_context.h`
- Purpose: Declares render/compute/transfer context objects and context-switch program resources.
- Important symbols/configuration: `ROGUE_NUM_SHADER_STATE_BUFFERS=2`; `rogue_sr_programs`; `pvr_render_ctx`, `pvr_compute_ctx`, `pvr_transfer_ctx`; creation/destruction APIs.
- Dependencies: PDS/USC upload types, winsys context handles, transfer fragment store.
- Integration role: Long-lived per-queue-context state container for submission and prebuilt context-switch microprograms.
- Risks: Many BO/upload pointers across nested structs increase teardown complexity and leak risk if partial init fails.
- Study notes: Transfer context enforces DMA-kick upper bounds at compile time with preprocessor error checks.

### FILE: `sources/graphics/mesa/src/imagination/vulkan/pvr_job_render.h`
- Purpose: Render-job payload definition and related helpers for submit path.
- Important symbols/configuration: `pvr_rt_mtile_info`; large `struct pvr_render_job` (flags, DS attachment metadata, per-view state, PBE reg words); submit API and RT dataset creation API.
- Dependencies: Rogue HW defs, common types, sync objects, render contexts.
- Integration role: Concrete command packet model assembled from render-pass/framebuffer/pipeline state before winsys submission.
- Risks: Bitfield-heavy flags and multiview state toggles are easy to combine incorrectly; DS attachment assumptions note dynamic rendering caveat.
- Study notes: Separate regular and partial-render (`pr_*`) fields show explicit SPM/PR integration.

### FILE: `sources/graphics/mesa/src/imagination/vulkan/pvr_job_transfer.h`
- Purpose: Transfer job submission API and transfer command flag definitions.
- Important symbols/configuration: flags like `PVR_TRANSFER_CMD_FLAGS_FILL`, `FAST2D`, `DSMERGE`, `PICKD`; `pvr_arch_transfer_job_submit`.
- Dependencies: transfer subcommand/context and sync interfaces.
- Integration role: Used by command-buffer transfer path to dispatch blits/copies/resolves via transfer queue.
- Risks: Bitmask flags represent semantic modes; invalid combinations likely unchecked here.
- Study notes: DS merge flags align with depth/stencil conversion matrix from format/transfer code.

### FILE: `sources/graphics/mesa/src/imagination/vulkan/pvr_macros.h`
- Purpose: Core shared macro utilities for valgrind hooks, arch dispatch, and typed writes.
- Important symbols/configuration: `VG(x)` wrappers; one-time `pvr_finishme`; `PVR_WRITE` type/offset-checked writer; `PVR_ARCH_DISPATCH(_RET)` and `PVR_PER_ARCH`.
- Dependencies: build config (`HAVE_VALGRIND`), logging/assert helpers.
- Integration role: Foundational glue enabling single-source multi-arch callsites and debug instrumentation.
- Risks: `PVR_PER_ARCH` only defined when specific build macro set; wrong include order can break symbol expansion.
- Study notes: `PVR_WRITE` alignment/static-type assertions are useful guard against CS packing bugs.

### FILE: `sources/graphics/mesa/src/imagination/vulkan/pvr_mrt.h`
- Purpose: Multiple render target (MRT) resource allocation model plus load-op shader state types/APIs.
- Important symbols/configuration: `usc_mrt_desc/resource/setup`; load-op structures (`pvr_load_op`, `pvr_load_op_state`); mask-size static asserts; many per-arch init/generate/cleanup APIs.
- Dependencies: PDS upload types, render-pass HW setup types, limits (`PVR_MAX_COLOR_ATTACHMENTS`).
- Integration role: Determines on-chip output register vs tile-buffer placement and drives generated load/clear programs.
- Risks: Typo in API parameter `num_renger_targets` (cosmetic but error-prone); many dynamic arrays/pointers require strict lifecycle handling.
- Study notes: `hash` field in `usc_mrt_setup` implies caching/reuse of placement plans.

### FILE: `sources/graphics/mesa/src/imagination/vulkan/pvr_nir_lower_ycbcr.c`
- Purpose: NIR pass to adjust sampled YCbCr identity conversion results for TPU CSC clamping behavior.
- Important symbols/configuration: callback-based conversion lookup by descriptor set/binding/index; rewrites tex result by subtracting `{0.5,0,0.5,0}` for identity model.
- Dependencies: NIR builder/texture pass infra, Vulkan YCbCr conversion state.
- Integration role: Shader compile-time fixup for correctness of YCbCr identity semantics on this hardware.
- Risks: Handles only constant array indices for deref arrays; non-constant indexing skips lowering.
- Study notes: Explicitly leaves `txs/query_levels/lod` ops unchanged, applying only sampling-result paths.

### FILE: `sources/graphics/mesa/src/imagination/vulkan/pvr_nir_lower_ycbcr.h`
- Purpose: Declares callback type and pass entrypoint.
- Important symbols/configuration: `nir_pvr_ycbcr_conversion_lookup_cb`; `nir_pvr_lower_ycbcr_tex`.
- Dependencies: forward-declared `nir_shader` and Vulkan conversion state type.
- Integration role: Interface for integrating pass into pipeline compilation flow.
- Risks: Callback contract must match descriptor bookkeeping exactly.
- Study notes: Header is intentionally minimal to avoid broad NIR/Vulkan include dependencies.

### FILE: `sources/graphics/mesa/src/imagination/vulkan/pvr_pass.h`
- Purpose: Logical render-pass/subpass representation (pre-HW scheduling) with attachment metadata and dependencies.
- Important symbols/configuration: `pvr_render_pass_attachment`, `pvr_render_subpass`, `pvr_render_pass` (`hw_setup` pointer, max sample/tilebuffer counts, multiview flag).
- Dependencies: Vulkan attachment/resolve/load enums, `pvr_common`, vk object framework.
- Integration role: Input model for HW pass compilation and command-buffer render execution.
- Risks: Multiple parallel arrays (`color_attachments`, `resolve_attachments`, dep arrays) are index-sensitive.
- Study notes: Stores both original API data and derived fields (`is_pbe_downscalable`, dependency flush constraints).

### FILE: `sources/graphics/mesa/src/imagination/vulkan/pvr_physical_device.c`
- Purpose: Physical-device initialization/destruction, capability tables, memory model, UUID/cache setup, device creation dispatch.
- Important symbols/configuration: massive extension/feature/property population; conformant BVNC gate + opt-out env var; heap sizing policy; per-arch device create/destroy/format-table dispatch.
- Dependencies: winsys creation/device-info init, PCO compiler context, disk cache, WSI init, Vulkan core helper tables.
- Integration role: Core capability authority for the driver; all device-level behavior and advertised limits originate here.
- Risks: Very large static capabilities table can drift from actual hardware/compiler support; needs ongoing conformance sync.
- Study notes: Pipeline-cache UUID derives from both device identity and driver build SHA, stabilizing cache invalidation across builds.

### FILE: `sources/graphics/mesa/src/imagination/vulkan/pvr_physical_device.h`
- Purpose: Declares `pvr_physical_device` state and helper APIs.
- Important symbols/configuration: render/display paths and dev_t IDs, winsys/dev info/runtime info, memory properties, `formats` table, UUID fields.
- Dependencies: Vulkan physical-device base, DRM, WSI macro gating.
- Integration role: Shared struct passed across instance/device/format/query/pipeline subsystems.
- Risks: `PVR_USE_WSI_PLATFORM` compile-time gating affects advertised extensions/features and runtime paths.
- Study notes: `pvr_get_render_area_granularity()` derives from HW tile-size features.

### FILE: `sources/graphics/mesa/src/imagination/vulkan/pvr_pipeline.h`
- Purpose: Pipeline object definitions for compute and graphics, including compiled shader resources and descriptor/PDS metadata.
- Important symbols/configuration: `pvr_pipeline` base; shader-state structs; debug stats/NIR strings; `pvr_private_compute_pipeline`; stage-mask mapping helpers (`pvr_stage_mask_*`).
- Dependencies: Vulkan graphics state framework, PDS/CSB/common types, shader stats.
- Integration role: Persistent compiled pipeline state consumed by command recording/submission and barrier stage resolution.
- Risks: Stage-mask mapping includes legacy stage bits; correctness depends on matching sync logic elsewhere.
- Study notes: Separate descriptor-state objects per stage show explicit prepacked PDS code/data strategy.

### FILE: `sources/graphics/mesa/src/imagination/vulkan/pvr_query.c`
- Purpose: Implements Vulkan query pool for occlusion queries (create/destroy/reset/results).
- Important symbols/configuration: per-core result buffering (`result_stride`), availability buffer polling with timeout (`PVR_WAIT_TIMEOUT=5s`), result formatting for 32/64-bit and availability flag.
- Dependencies: BO suballocation pools, runtime core count, OS time helpers, valgrind hooks.
- Integration role: Host-side query management and result retrieval path for command-buffer query operations.
- Risks: `result_stride` appears treated as element index in some pointer arithmetic despite byte-like naming; worth auditing for unit consistency.
- Study notes: Wait semantics intentionally match Vulkan finite-time requirement on lost-device scenarios.

### FILE: `sources/graphics/mesa/src/imagination/vulkan/pvr_query.h`
- Purpose: Query-pool data structures plus query-related command metadata.
- Important symbols/configuration: `struct pvr_query_pool`; `struct pvr_query_info` union for availability write/reset/copy operations; per-arch compute-query program init/destroy APIs.
- Dependencies: vk object framework, common query type enums.
- Integration role: Shared header for runtime query object and command recording/submission plumbing.
- Risks: Union-based command payloads require strict `type` discipline.
- Study notes: `result_stride` is documented as per-Phantom stride, aligning with multi-core accumulation logic.

### FILE: `sources/graphics/mesa/src/imagination/vulkan/pvr_queue.h`
- Purpose: Queue object tying Vulkan queue to PVR render/compute/transfer contexts and inter-job sync tracking.
- Important symbols/configuration: context pointers (`gfx_ctx`, `compute_ctx`, `query_ctx`, `transfer_ctx`); `last_job_signal_sync[]` and `next_job_wait_sync[]`; per-arch queue create/destroy APIs.
- Dependencies: vk queue base, common job-type enums, sync abstraction.
- Integration role: Runtime submission coordinator for all job classes on a queue.
- Risks: Sync arrays indexed by job type must stay aligned with enum ordering/size (`PVR_JOB_TYPE_MAX`).
- Study notes: Dedicated `query_ctx` suggests query workloads may use separate compute context flow.

### FILE: `sources/graphics/mesa/src/imagination/vulkan/pvr_robustness.c`
- Purpose: Builds/fills a device robustness constant buffer containing typed `[0,0,0,1]` fallback values and exposes format-to-offset mapping.
- Important symbols/configuration: `enum pvr_robustness_buffer_format`; 16-byte aligned packed layout in `robustness_buffer_offsets[]`; `pvr_get_robustness_buffer_format_offset()`.
- Dependencies: BO alloc/free, format enums, alignment math.
- Integration role: Supports robust buffer/image access fallback reads in generated shaders/descriptors.
- Risks: `A8B8G8R8_SINT` initialization appears to call `ROBUSTNESS_BUFFER_ABGR` with `..._UINT` enum (likely typo/bug); verify contents for signed path.
- Study notes: Default fallback for unknown format returns `UINT64` slot, indicating conservative generic behavior.

### FILE: `sources/graphics/mesa/src/imagination/vulkan/pvr_robustness.h`
- Purpose: Robustness buffer lifecycle and lookup API.
- Important symbols/configuration: `pvr_init_robustness_buffer`, `pvr_robustness_buffer_finish`, `pvr_get_robustness_buffer_format_offset`.
- Dependencies: Vulkan core types.
- Integration role: Consumed by device init/teardown and shader/descriptor robustness handling.
- Risks: Offset function assumes init already ran; call ordering matters.
- Study notes: Simple API hides significant format packing logic in `.c`.

### FILE: `sources/graphics/mesa/src/imagination/vulkan/pvr_rt_dataset.c`
- Purpose: Teardown helpers for render-target dataset backing BOs and free-lists.
- Important symbols/configuration: `pvr_rt_*_fini()` functions reset device-address fields and free BOs; `pvr_render_target_dataset_destroy()` orchestrates full cleanup including winsys object and local free-list.
- Dependencies: device BO/free-list APIs, winsys RT dataset destroy op.
- Integration role: Cleanup path for framebuffer/render-target lifecycle.
- Risks: Assumes `ws_rt_dataset` destroy precedes BO teardown; ordering must match winsys expectations.
- Study notes: Separating MTA/MLIST/RGN/TPC/VHEAP cleanup aids partial reallocation flows.

### FILE: `sources/graphics/mesa/src/imagination/vulkan/pvr_rt_dataset.h`
- Purpose: Declares render-target dataset structure and cleanup APIs.
- Important symbols/configuration: geometry (`width/height/samples/layers`), global/local free-lists, BOs and per-RTDATA addresses, `need_frag`, `rt_data_idx`.
- Dependencies: framebuffer type (`pvr_render_target`), firmware constants (`ROGUE_NUM_RTDATAS`), bit utilities.
- Integration role: Central backing-resource object for tile-based render jobs.
- Risks: Inline `pvr_render_targets_datasets_destroy()` manipulates `valid_mask` while iterating bits; correctness depends on macro behavior but pattern is deliberate.
- Study notes: Tracks both winsys dataset object and driver-owned BO surfaces.

### FILE: `sources/graphics/mesa/src/imagination/vulkan/pvr_sampler.h`
- Purpose: Vulkan sampler wrapper with prepacked descriptor data.
- Important symbols/configuration: `struct pvr_sampler { vk_sampler, descriptor, border_color_table_index }`.
- Dependencies: vk sampler base, common descriptor types.
- Integration role: Descriptor update and sampler binding path.
- Risks: Border color index must stay synchronized with device border-color table allocation policy.
- Study notes: Minimal header indicates most sampler logic is elsewhere.

### FILE: `sources/graphics/mesa/src/imagination/vulkan/pvr_spm.c`
- Purpose: Implements Smart Parameter Management shared scratch-buffer store and SPM state cleanup.
- Important symbols/configuration: refcounted `pvr_spm_scratch_buffer`; store with mutex + `head_ref`; allocation aligned to SLC cache line; get/release semantics.
- Dependencies: BO alloc/free, atomic ops, mutex helpers, device/runtime info.
- Integration role: Enables partial-render workflows to share/reuse scratch buffer safely across framebuffers.
- Risks: Correctness depends on firmware guarantee that only one PR executes at a time (documented assumption in code comment).
- Study notes: Store keeps one cached size-specific buffer; size mismatch causes replacement.

### FILE: `sources/graphics/mesa/src/imagination/vulkan/pvr_spm.h`
- Purpose: SPM interface/types and arch hooks for scratch-buffer sizing plus EOT/BGOBJ state init/cleanup.
- Important symbols/configuration: `pvr_spm_scratch_buffer_store`, `pvr_spm_eot_state`, `pvr_spm_bgobj_state`; per-arch `spm_scratch_buffer_calc_required_size`, `spm_init_*`.
- Dependencies: HW defs, limits, mutex utilities, render-pass HW setup types.
- Integration role: Contract between render-state setup and PR/SPM execution machinery.
- Risks: SPM correctness is cross-cutting (render-pass, memory pressure, load/store behavior); subtle regressions likely high-impact.
- Study notes: Header-level comments clearly define PR motivation and scenarios needing scratch buffers.

### FILE: `sources/graphics/mesa/src/imagination/vulkan/pvr_tex_state.h`
- Purpose: Defines texture state packing input structure and arch pack API.
- Important symbols/configuration: texture flags (`INDEX_LOOKUP`, `BORDER`, `BUFFER`); `struct pvr_texture_state_info` with format/layout/type/mip/array/sample/stride/swizzle/address/YCbCr fields.
- Dependencies: Rogue HW defs, common image descriptor types.
- Integration role: Single source of truth for generating hardware texture descriptor state.
- Risks: Many interdependent fields (e.g., `mip_levels` vs `mipmaps_present`, buffer vs texture semantics) can be mispopulated by callers.
- Study notes: Supports YCbCr CSC index and chroma swap directly, aligning with sampler conversion features.

### FILE: `sources/graphics/mesa/src/imagination/vulkan/pvr_transfer_frag_store.c`
- Purpose: Caches/generated transfer fragment shaders and associated PDS kick programs keyed by transfer shader properties.
- Important symbols/configuration: hash key builder `pvr_transfer_frag_shader_key()`, `pvr_transfer_frag_store_entry_data` (USC upload + PDS upload + register layout), lookup/create/destroy flow.
- Dependencies: USC generator (`pvr_uscgen_tq`), PDS setup/codegen, hash table/ralloc infra, BO alloc/suballoc.
- Integration role: Avoids recompiling transfer fragment programs for repeated blit/resolve configurations.
- Risks: Key bit-packing must remain collision-free for represented property space; debug-only shift-width assert may hide release-mode issues if fields expand.
- Study notes: Uses device `max_multisample` to size resolve-op/sample-count encoding in hash, so cache keys are device-capability aware.

### FILE: `sources/graphics/mesa/src/imagination/vulkan/pvr_transfer_frag_store.h`
- Purpose: Public API/state for transfer fragment shader cache.
- Important symbols/configuration: `struct pvr_transfer_frag_store { max_multisample, hash_table }`; init/fini/get_shader_info APIs.
- Dependencies: transfer shader property/reg layout types, hash table API.
- Integration role: Used by transfer context/job preparation to fetch PDS address + register layout for shader properties.
- Risks: Hash-table lifetime tied to owning device/context; misuse after fini would be fatal.
- Study notes: Comment explicitly states key provenance (`pvr_transfer_frag_shader_key`), aiding auditability of cache behavior.

