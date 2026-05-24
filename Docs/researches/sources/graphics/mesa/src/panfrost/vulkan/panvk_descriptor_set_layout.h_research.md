# Research: sources/graphics/mesa/src/panfrost/vulkan/panvk_descriptor_set_layout.h

Source group: `group-021748-7824b76db713`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/panfrost/vulkan/meson.build`
- **Purpose:** Defines how `vulkan_panfrost` (PanVK ICD) is generated, split per GPU architecture/backend, linked, tested, and packaged with ICD JSONs.
- **Important symbols/configuration:** `panvk_entrypoints`/`panvk_tracepoints` codegen targets; per-arch static libs `panvk_v6/v7/v10/v12/v13/v14`; backend splits (`jm_*` vs `csf_*`); optional flags `with_perfetto`, `with_platform_wayland`, `with_platform_android`, `with_symbols_check`.
- **Dependencies:** Vulkan generator scripts/XML, Mesa internal deps (`idep_nir`, `idep_pan_packers`, runtime/wsi utils), `libdrm`, `valgrind`, platform deps, panfrost shared libs.
- **Integration role:** Build-time dispatcher that composes common Vulkan code + arch-specialized code into one shared ICD and emits runtime/devenv manifest files.
- **Risks:** Arch lists include `9` in some arrays but the build loop excludes `9`; easy place for drift between declared support and compiled variants.
- **Study notes:** Trace how `panvk_vX_*` templates map to generated `-DPAN_ARCH=<arch>` objects and then `link_whole` into `libvulkan_panfrost`.

## FILE: `sources/graphics/mesa/src/panfrost/vulkan/panvk_android.c`
- **Purpose:** Android external-memory/image path for gralloc/ANB/AHB image creation and AHB-backed memory allocation/import.
- **Important symbols/configuration:** `panvk_android_is_gralloc_image`, `panvk_android_create_gralloc_image`, `panvk_android_get_wsi_memory`, `panvk_android_is_ahb_memory`, `panvk_android_allocate_ahb_memory`; fd compatibility checks via `GetMemoryFdPropertiesKHR`.
- **Dependencies:** Vulkan Android helpers (`vk_android_*`), `AHardwareBuffer`, dma-buf fd import/export semantics, device dispatch table.
- **Integration role:** Hooks into generic image/memory entrypoints to route Android-specific pNext chains and handle dedicated import constraints.
- **Risks:** pNext chain surgery is delicate; mem-type intersection failures return `VK_ERROR_INVALID_EXTERNAL_HANDLE`; dedicated-buffer special case strips dedicated binding for oversized AHB allocations.
- **Study notes:** Follow ANB deferred image path vs direct AHB memory import path separately; both converge on dma-buf-backed allocation.

## FILE: `sources/graphics/mesa/src/panfrost/vulkan/panvk_android.h`
- **Purpose:** Declares Android integration APIs and provides non-Android stubs.
- **Important symbols/configuration:** `#ifdef VK_USE_PLATFORM_ANDROID_KHR` real prototypes; fallback inline functions return `VK_ERROR_FEATURE_NOT_PRESENT`/`false`.
- **Dependencies:** Vulkan core types, `util/detect_os.h`, forward `struct panvk_device`.
- **Integration role:** Compile-time portability boundary so core code can call Android helpers unconditionally.
- **Risks:** Callers must handle feature-not-present returns on non-Android builds.
- **Study notes:** Good reference for which Android hooks are expected by image/memory codepaths.

## FILE: `sources/graphics/mesa/src/panfrost/vulkan/panvk_blend.h`
- **Purpose:** Declares blend state metadata and descriptor emission entrypoint.
- **Important symbols/configuration:** `struct panvk_blend_info` (`any_dest_read`, `needs_shader`, `shader_loads_blend_const`); `panvk_per_arch(blend_emit_descs)`.
- **Dependencies:** `pan_blend.h`, mempool/macros, Vulkan graphics state headers.
- **Integration role:** Shared contract between draw pipeline state tracking and arch-specific blend descriptor emission.
- **Risks:** Header declares behavior-critical booleans; stale interpretation between callsites and per-arch implementations can miscompile blending.
- **Study notes:** Pair with `panvk_cmd_draw.h` where blend info is embedded in graphics state.

## FILE: `sources/graphics/mesa/src/panfrost/vulkan/panvk_buffer.c`
- **Purpose:** Implements Vulkan buffer lifecycle, memory requirements, sparse VA setup, and binding.
- **Important symbols/configuration:** `panvk_CreateBuffer`, `panvk_DestroyBuffer`, `panvk_BindBufferMemory2`, `panvk_GetDeviceBufferMemoryRequirements`, sparse helper `panvk_buffer_get_sparse_size`.
- **Dependencies:** device/device-memory structs, sparse utilities, kernel VM ops, Vulkan helper APIs.
- **Integration role:** Owns device-address assignment and sparse virtual-address reservation/unmap for buffers.
- **Risks:** Sparse path depends on correct VA alloc/unmap ordering and blackhole mapping fallback; binding assumes non-sparse and non-null memory.
- **Study notes:** Requirements path uses alignment `64` for regular and GPU page size for sparse, with full memoryTypeBits mask.

## FILE: `sources/graphics/mesa/src/panfrost/vulkan/panvk_buffer.h`
- **Purpose:** Buffer object wrapper and address/range helpers.
- **Important symbols/configuration:** `struct panvk_buffer` wrapping `vk_buffer`; `panvk_buffer_gpu_ptr`, `panvk_buffer_range`.
- **Dependencies:** `vk_buffer.h`.
- **Integration role:** Central cast/type adapter from Vulkan handles to PanVK buffer internals.
- **Risks:** Helpers return `0` when unbound, so callers must treat zero as invalid GPU pointer.
- **Study notes:** Minimal data structure; most logic stays in `.c`.

## FILE: `sources/graphics/mesa/src/panfrost/vulkan/panvk_buffer_view.h`
- **Purpose:** Defines arch-specific packed descriptor storage for buffer views.
- **Important symbols/configuration:** `#error` without `PAN_ARCH`; `struct panvk_buffer_view.descs` differs for `PAN_ARCH >= 9` vs older.
- **Dependencies:** `vk_buffer_view.h`, genxml packed structs, mempool.
- **Integration role:** Keeps pre-packed hardware descriptors beside Vulkan view object for fast binding.
- **Risks:** Arch-conditional layout means wrong compile-time arch define breaks ABI/descriptor emission.
- **Study notes:** Check per-arch users for how `descs` members are consumed.

## FILE: `sources/graphics/mesa/src/panfrost/vulkan/panvk_cmd_alloc.h`
- **Purpose:** Command-buffer-local allocation helpers on top of pool allocator.
- **Important symbols/configuration:** `panvk_cmd_alloc_from_pool` + macros for device memory and descriptor aggregates.
- **Dependencies:** command buffer/pool/mempool types.
- **Integration role:** Standardized allocation path that translates pool OOM into command-buffer error state.
- **Risks:** Silent allocation failure patterns rely on later error checks via command-buffer status.
- **Study notes:** Useful for tracing allocation origin when command recording fails.

## FILE: `sources/graphics/mesa/src/panfrost/vulkan/panvk_cmd_desc_state.h`
- **Purpose:** Descriptor-related command state definitions and preparation function contracts.
- **Important symbols/configuration:** `panvk_shader_desc_state`, `panvk_descriptor_state`, push-set object model, arch-split APIs (`cmd_prepare_dyn_ssbos`/`cmd_prepare_shader_res_table` etc.).
- **Dependencies:** descriptor set/layout, shader types, command pool, bitsets.
- **Integration role:** Shared state model between draw/dispatch recording and per-arch descriptor emission.
- **Risks:** Limits (`MAX_SETS`, `MAX_DYNAMIC_BUFFERS`) and arch-specific tables must match shader lowering assumptions.
- **Study notes:** For Valhall+, resource table count encoded in low bits of `res_table`.

## FILE: `sources/graphics/mesa/src/panfrost/vulkan/panvk_cmd_dispatch.h`
- **Purpose:** Compute dispatch state tracking, dirty-bit macros, sysval update helpers, and dispatch prep API.
- **Important symbols/configuration:** `panvk_cmd_compute_state`, dirty enum/macros, `set_compute_sysval`, `panvk_dispatch_info`.
- **Dependencies:** `pan_desc.h`, descriptor/shader state types via included headers.
- **Integration role:** Central state machine for compute command encoding.
- **Risks:** Dirty-bit correctness is critical; missed dirty propagation yields stale descriptors/sysvals.
- **Study notes:** `clear_dirty_after_dispatch` currently clears all compute dirty bits.

## FILE: `sources/graphics/mesa/src/panfrost/vulkan/panvk_cmd_draw.h`
- **Purpose:** Large graphics draw-state definition layer (rendering attachments, shader state, dirty tracking, helper predicates).
- **Important symbols/configuration:** `panvk_rendering_state`, `panvk_cmd_graphics_state`, FS-required logic (`fs_required`, `get_fs`), dirty macros, sysval helpers, draw info structs.
- **Dependencies:** blend/descriptor/query/image/shader subsystems, `pan_fb`, physical-device props.
- **Integration role:** Core contract for per-arch draw command emission and render-pass/dynamic-rendering behavior.
- **Risks:** Complex conditional FS usage can desync with dirty tracking; many arch guards (`<9`, `>=10`) increase divergence risk.
- **Study notes:** `clear_dirty_after_draw` preserves FS dirtiness when draw skipped FS execution.

## FILE: `sources/graphics/mesa/src/panfrost/vulkan/panvk_cmd_frame_shaders.h`
- **Purpose:** Declares per-arch framebuffer preload/resolve shader acquisition.
- **Important symbols/configuration:** `panvk_per_arch(cmd_get_frame_shaders)`.
- **Dependencies:** cmd buffer, `pan_desc.h`, `pan_fb.h`.
- **Integration role:** Bridge between render state and generated frame shader programs.
- **Risks:** Mismatch between `pan_fb_layout/load/resolve` and returned shaders affects load/store correctness.
- **Study notes:** Header name guard (`PANVK_FB_PRELOAD_H`) emphasizes preload/resolve specialization.

## FILE: `sources/graphics/mesa/src/panfrost/vulkan/panvk_cmd_meta.h`
- **Purpose:** Save/restore context structs for meta compute/graphics operations and attachment resolve entrypoint.
- **Important symbols/configuration:** `panvk_cmd_meta_compute_save_ctx`, `panvk_cmd_meta_graphics_save_ctx`, `cmd_meta_resolve_attachments`.
- **Dependencies:** cmd buffer/descriptor/push-constant/graphics pipeline-related types.
- **Integration role:** Enables temporary pipeline/state override for meta passes while restoring user state.
- **Risks:** Incomplete save/restore fields can leak meta state into user commands.
- **Study notes:** Save structs intentionally capture descriptor set0 + push descriptors and dynamic state snapshots.

## FILE: `sources/graphics/mesa/src/panfrost/vulkan/panvk_cmd_pool.c`
- **Purpose:** Vulkan command pool create/destroy/reset implementation with PanVK BO pool management.
- **Important symbols/configuration:** `panvk_CreateCommandPool`, `panvk_DestroyCommandPool`, `panvk_ResetCommandPool`; BO pools for cs/desc/varying/tls/tls_big.
- **Dependencies:** `vk_command_pool` core, allocator helpers, panvk mempool utilities.
- **Integration role:** Owns command-pool-scoped backing-memory lifecycle.
- **Risks:** Reset with `RELEASE_RESOURCES` only explicitly cleans `tls_big_bo_pool`; relies on common reset for rest.
- **Study notes:** Push-set allocations are tracked in list and freed on destroy.

## FILE: `sources/graphics/mesa/src/panfrost/vulkan/panvk_cmd_pool.h`
- **Purpose:** Defines command-pool structure and base object for pool-owned objects.
- **Important symbols/configuration:** `struct panvk_cmd_pool`, `struct panvk_cmd_pool_obj`.
- **Dependencies:** `vk_command_pool.h`, mempool declarations.
- **Integration role:** Shared storage for command buffers and associated transient BO pools.
- **Risks:** Any new pool-owned object type must be linked into `push_sets` or other cleanup path.
- **Study notes:** Handle-cast macro standardizes Vulkan object conversion.

## FILE: `sources/graphics/mesa/src/panfrost/vulkan/panvk_cmd_precomp.h`
- **Purpose:** Interface for precompiled compute helper dispatch integration (`libpan_shaders`/DGC).
- **Important symbols/configuration:** `panvk_precomp_ctx`, `panvk_per_arch(dispatch_precomp)`, `MESA_DISPATCH_PRECOMP`.
- **Dependencies:** `libpan_dgc.h`, `libpan_shaders.h`, mutex/genxml/macros.
- **Integration role:** Hooks Mesa precomp shader dispatch framework into PanVK command buffers.
- **Risks:** ABI mismatch with libpan precomp interfaces would break utility dispatches.
- **Study notes:** Context currently only carries `cmdbuf`, so side state is expected via command buffer internals.

## FILE: `sources/graphics/mesa/src/panfrost/vulkan/panvk_cmd_push_constant.h`
- **Purpose:** Push-constant state container and push-uniform preparation API.
- **Important symbols/configuration:** `MAX_PUSH_CONSTANTS_SIZE` (256 bytes), `struct panvk_push_constant_state`, `cmd_prepare_push_uniforms`.
- **Dependencies:** shader variant + command buffer forward decls, genxml macros.
- **Integration role:** Common push-constant payload storage for draw/dispatch paths.
- **Risks:** Fixed-size storage must align with advertised Vulkan limits.
- **Study notes:** Storage is `uint64_t[]`, implying alignment-friendly copying/comparison paths.

## FILE: `sources/graphics/mesa/src/panfrost/vulkan/panvk_cmd_query.h`
- **Purpose:** Query-state structs used during command recording/execution.
- **Important symbols/configuration:** `panvk_occlusion_query_state`, `panvk_prims_generated_query_state` (`PAN_ARCH >= 10`).
- **Dependencies:** genxml for `mali_occlusion_mode`.
- **Integration role:** Lightweight state carrier embedded in graphics state.
- **Risks:** Arch-conditional fields (`syncobj`) require consistent handling in per-arch code.
- **Study notes:** Only declarations; behavior lives in cmd backend files.

## FILE: `sources/graphics/mesa/src/panfrost/vulkan/panvk_cmd_ts.h`
- **Purpose:** Timestamp query metadata encoding helpers for PanVK subqueue processing.
- **Important symbols/configuration:** `PANVK_QUERY_TS_INFO_SUBQUEUE` (compute), `panvk_query_ts_op` min/max, encode/decode helpers.
- **Dependencies:** PanVK subqueue enum (from broader cmd infrastructure), `PAN_ARCH >= 10`.
- **Integration role:** Encodes op + subqueue mask in a single 64-bit info field.
- **Risks:** Bit packing assumptions (op in low 32, mask high 32) must stay consistent across producer/consumer.
- **Study notes:** Comment explains performance rationale for compute subqueue choice.

## FILE: `sources/graphics/mesa/src/panfrost/vulkan/panvk_descriptor_set.h`
- **Purpose:** Descriptor set/pool object models and write/flush API declarations.
- **Important symbols/configuration:** `panvk_opaque_desc` fixed 32-byte descriptor slot, `panvk_descriptor_set`, `panvk_descriptor_pool`, per-arch write/flush functions.
- **Dependencies:** Vulkan descriptor templates/object APIs, VMA heap, bitsets, layout definitions.
- **Integration role:** Runtime descriptor memory ownership and update tracking (`dirty_min/max`).
- **Risks:** Host-only pool path and variable descriptor sizing need strict consistency with layout metadata.
- **Study notes:** Dynamic buffers stored separately (`dyn_bufs`) from packed descriptors.

## FILE: `sources/graphics/mesa/src/panfrost/vulkan/panvk_descriptor_set_layout.h`
- **Purpose:** Descriptor layout limits, binding metadata structures, and descriptor indexing helpers.
- **Important symbols/configuration:** Core limits (`MAX_SETS`, `MAX_DYNAMIC_*`, `PANVK_DESCRIPTOR_SIZE=32`), binding layout fields, combined image-sampler subdescriptor indexing helpers.
- **Dependencies:** Vulkan descriptor layout utils, BLAKE3 include, genxml macros.
- **Integration role:** Canonical source of descriptor capacity/packing policy, arch-dependent.
- **Risks:** Architecture-specific limits (Bifrost vs Valhall) are easy to violate in pipeline/layout creation logic.
- **Study notes:** Combined image sampler expands into multiple internal descriptors per plane.

## FILE: `sources/graphics/mesa/src/panfrost/vulkan/panvk_device.h`
- **Purpose:** Main logical-device structure and common helpers for VA alloc/free, BO flags, status checks.
- **Important symbols/configuration:** `struct panvk_device` (kmod VM/dev, pools, queues, utrace, debug, printf, draw_ctx), `panvk_device_adjust_bo_flags`, `panvk_get_gpu_page_size`, `panvk_as_*`.
- **Dependencies:** Vulkan device/meta/trace infra, pan-kmod, util VMA, per-arch interfaces.
- **Integration role:** Cross-subsystem anchor object for memory, queueing, tracing, and debug behaviors.
- **Risks:** BO flag adjustment toggles caching/mmap based on debug flags; incorrect combinations can cause coherence/perf regressions.
- **Study notes:** Address-space heaps include normal and fixed (capture-replay) regions with lock-protected allocators.

## FILE: `sources/graphics/mesa/src/panfrost/vulkan/panvk_device_memory.c`
- **Purpose:** Implements Vulkan device memory allocation/import/export, mapping/unmapping, sync, and memory report events.
- **Important symbols/configuration:** `panvk_AllocateMemory`, `panvk_FreeMemory`, `panvk_MapMemory2KHR`, `panvk_UnmapMemory2KHR`, `panvk_GetMemoryFdKHR`, `panvk_GetMemoryFdPropertiesKHR`.
- **Dependencies:** Android AHB path hooks, pan-kmod BO/VM APIs, Vulkan memory/report helpers, debug decode integration.
- **Integration role:** Core memory backend for all buffers/images, including dma-buf interop and capture-replay address handling.
- **Risks:** VA heap selection on free for capture-replay relies on alloc flags; fd ownership rules are subtle; host mapping state must stay single-map per object.
- **Study notes:** Imported BO compatibility filters host-visible/coherent/cached memoryTypeBits based on BO flags.

## FILE: `sources/graphics/mesa/src/panfrost/vulkan/panvk_device_memory.h`
- **Purpose:** Declares PanVK device-memory wrapper.
- **Important symbols/configuration:** `struct panvk_device_memory` with `vk_device_memory`, `bo`, `addr.dev/host`, debug host mapping.
- **Dependencies:** `vk_device_memory.h`.
- **Integration role:** Shared representation used by image/buffer binding and map/unmap paths.
- **Risks:** `debug.host_mapping` intentionally separate from regular map path; misuse could confuse lifetime.
- **Study notes:** Handle-cast macro standard for Vulkan conversion.

## FILE: `sources/graphics/mesa/src/panfrost/vulkan/panvk_host_copy.c`
- **Purpose:** CPU-side implementation of host image copy commands (`CopyMemoryToImage`, `CopyImageToMemory`, `CopyImageToImage`, layout transition no-op).
- **Important symbols/configuration:** Tiled/linear copy helpers, depth/stencil interleave handling, plane mmap/munmap dedup, BO map sync enqueue/flush.
- **Dependencies:** image/layout utilities, format descriptions, pan tiling helpers, kmod map-sync APIs.
- **Integration role:** Executes host transfer extension operations without GPU jobs, including AFBC/U-interleaved restrictions.
- **Risks:** Complex format/plane/aspect logic; notable suspicious assignments in image-to-image path (`src_plane_layout`/`dst_plane_layout` swapped) merit close review.
- **Study notes:** Copies queue cache syncs per subresource then flush once before readback-heavy phases.

## FILE: `sources/graphics/mesa/src/panfrost/vulkan/panvk_image.c`
- **Purpose:** Implements image creation/init/modifier selection/layout, sparse behavior, memory requirements, binding, and subresource layout queries.
- **Important symbols/configuration:** AFBC eligibility (`panvk_image_can_use_afbc`), modifier selection pipeline, meta usage flag adjustments, sparse block descriptors, MSRTSS helper image creation, `panvk_BindImageMemory2`.
- **Dependencies:** pan image/mod handlers, Vulkan format/util/wsi helpers, android hooks, sparse helpers, kmod VM.
- **Integration role:** Central image policy engine connecting format/modifier capabilities, memory model, and Vulkan API contracts.
- **Risks:** High complexity around modifier decisions + meta flag mutation + sparse/MSAA special cases; bugs here affect correctness/perf broadly.
- **Study notes:** Pre/post modifier meta adjustments are key to understanding why usage flags differ from app-provided values internally.

## FILE: `sources/graphics/mesa/src/panfrost/vulkan/panvk_image.h`
- **Purpose:** Image object declaration plus helper utilities for plane/aspect handling and sparse descriptor APIs.
- **Important symbols/configuration:** `PANVK_MAX_PLANES=3`, `struct panvk_image_plane`, `struct panvk_image`, plane index helpers, depth/stencil planar/interleaved predicates.
- **Dependencies:** `vk_image.h`, `pan_image.h`, format utilities.
- **Integration role:** Defines data layout used by image/view/memory code.
- **Risks:** Plane-index helper defaults to plane 0 for many aspects; callers must provide correct aspect masks.
- **Study notes:** `ms_imgs[4]` encodes optional 2x/4x/8x/16x companion images for MSRTSS.

## FILE: `sources/graphics/mesa/src/panfrost/vulkan/panvk_image_view.h`
- **Purpose:** Image view wrapper with prebuilt texture/storage descriptors and optional MSAA companion views.
- **Important symbols/configuration:** `panvk_image_view_plane_index`, descriptor unions (`tex`, `zs`, `storage_tex`/`img_attrib_buf` by arch), `ms_views[4]`.
- **Dependencies:** `vk_image.h`, `pan_texture.h`, genxml, `panvk_image.h`.
- **Integration role:** Encapsulates both Vulkan view semantics and hardware descriptor payloads.
- **Risks:** Special-case color views of depth/stencil for meta copies rely on blocksize heuristics.
- **Study notes:** Static assert enforces aliasing layout between ZS and color texture descriptor storage.

## FILE: `sources/graphics/mesa/src/panfrost/vulkan/panvk_instance.c`
- **Purpose:** Vulkan instance lifecycle, extension enumeration, debug option parsing, DRM physical-device discovery hooks.
- **Important symbols/configuration:** `panvk_debug_options`, `panvk_CreateInstance`, `panvk_physical_device_try_create`, DRI options init, ICD `vk_icdGetInstanceProcAddr`.
- **Dependencies:** Vulkan instance/wsi plumbing, build-id utilities, DRI config, pan-kmod allocator adapters.
- **Integration role:** Entry point layer wiring loader-facing APIs to PanVK physical-device backend.
- **Risks:** Strict build-id requirement can fail initialization; device filtering currently expects platform DRM render node + bus type checks.
- **Study notes:** Debug flags parse once globally, but startup logging occurs per-instance.

## FILE: `sources/graphics/mesa/src/panfrost/vulkan/panvk_instance.h`
- **Purpose:** Instance struct definition, debug flag enum, WSI platform macro logic.
- **Important symbols/configuration:** `PANVK_DEBUG(...)`, `enum panvk_debug_flags`, `struct panvk_instance` fields (`dri_options`, `driver_build_sha`, vendor override, atomic feature toggles).
- **Dependencies:** Vulkan instance core, xmlconfig, pan_kmod allocator type.
- **Integration role:** Shared configuration state consumed during physical-device/device setup.
- **Risks:** Debug flag bit growth must stay in sync with parser table and docs.
- **Study notes:** `PANVK_USE_WSI_PLATFORM` is derived at compile time from enabled platform macros.

## FILE: `sources/graphics/mesa/src/panfrost/vulkan/panvk_macros.h`
- **Purpose:** Common macros for error wrapping, arch-dispatch, and per-arch symbol naming.
- **Important symbols/configuration:** `panvk_catch_indirect_alloc_failure`, `panvk_error/panvk_errorf`, `panvk_arch_dispatch(_ret)`, `panvk_per_arch`.
- **Dependencies:** errno semantics, `vk_log.h`, optional valgrind macros.
- **Integration role:** Cross-file utility header that normalizes host OOM propagation and compile/runtime arch dispatch.
- **Risks:** Arch switch lists must be updated when adding new architectures; missing case leads to `UNREACHABLE`.
- **Study notes:** Error wrappers convert indirect allocator `errno==-ENOMEM` into Vulkan host OOM consistently.

## FILE: `sources/graphics/mesa/src/panfrost/vulkan/panvk_mempool.c`
- **Purpose:** Grow-only pool allocator for private BO-backed CPU/GPU memory with owned/unowned modes.
- **Important symbols/configuration:** `panvk_pool_alloc_mem`, `panvk_pool_alloc_backing`, `panvk_pool_reset/cleanup`, map flush/invalidate helpers, BO pool reuse.
- **Dependencies:** device/physical-device info, private BO API, kmod BO sizing/mapping, list/mutex utilities.
- **Integration role:** Fundamental allocator used by command buffers and other transient/persistent GPU data paths.
- **Risks:** Complex ownership/refcount behavior between transient BO and pool ownership; incorrect flags can leak or double-unref.
- **Study notes:** On host-cached shared pools, allocations are cacheline-aligned to `nonCoherentAtomSize`.

## FILE: `sources/graphics/mesa/src/panfrost/vulkan/panvk_mempool.h`
- **Purpose:** Public mempool/BO-pool interfaces, private-memory wrapper operations, convenience macros.
- **Important symbols/configuration:** `panvk_pool_properties`, `panvk_pool`, `panvk_priv_mem` bit-packed BO pointer+flags, flush/invalidate/readback/write helper macros.
- **Dependencies:** private BO, pan_pool, kmod sync API, util list/mutex.
- **Integration role:** Shared API surface for all subsystems allocating upload/descriptor/CS data.
- **Risks:** Bit-packing in `panvk_priv_mem.bo` assumes low bits free; helper misuse can break pointer recovery.
- **Study notes:** Readback helpers force invalidate + flush syncs for WB-mapped BOs.

## FILE: `sources/graphics/mesa/src/panfrost/vulkan/panvk_meta.h`
- **Purpose:** Meta-operation definitions: object-key IDs, helper format selection for copies/blends, layout transition hooks, and (older arch) copy job helper.
- **Important symbols/configuration:** `enum panvk_meta_object_key_type`, `panvk_meta_copy_get_image_properties`, block-size-to-format mapping helpers.
- **Dependencies:** image/mempool/meta Vulkan utilities, format/YCbCr info, DRM modifier checks.
- **Integration role:** Drives meta copy/blit/resolve path decisions (view formats, tile sizes, pipeline strategy).
- **Risks:** Format reinterpretation logic is arch/modifier-sensitive; wrong mapping can corrupt copy results, especially depth/stencil and AFBC cases.
- **Study notes:** Tile size policy: 16x16 for AFBC/U-interleaved, pseudo-1D (64x1) for linear to shape workgroups.

