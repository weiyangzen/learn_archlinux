# Research: sources/graphics/mesa/src/asahi/vulkan/hk_descriptor_set_layout.c

Source group: `group-020808-989db64f9ef0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/asahi/vulkan/hk_cmd_meta.c`
- **Purpose:** Implements meta-path command helpers (blit/resolve/copy/clear/fill/update) and compute shader generation for image/buffer copies.
- **Important symbols/config:** `TILE_WIDTH/HEIGHT` (32x32), `hk_meta_save` (state snapshot), `vk_meta_push_data` (copy push constants), `vk_meta_image_copy_key` (pipeline cache key), `canonical_format*` and `aspect_format`.
- **Dependencies:** Mesa `vk_meta` framework, NIR builder/format-pack APIs, AGX helper kernels (`libagx_copy_*`, `fill_*`), descriptor push (`CmdPushDescriptorSetKHR`), image/buffer/view abstractions.
- **Integration role:** Entry-point backend for `CmdCopy*`, `CmdBlitImage2`, `CmdResolveImage2`, `CmdClearAttachments`; chooses compute fast-path vs graphics meta fallback and preserves/restores caller pipeline state.
- **Risks:** Multiple TODO/partial paths (MSAA block path comments, native-format exclusions); correctness depends on strict save/restore invariants; copy behavior for compressed/per-layer cases is subtle and easy to regress.
- **Study notes:** Trace `hk_meta_begin/end` first, then `build_image_copy_shader` + `hk_meta_dispatch_to_image`; verify descriptor layout/type choices and cache-key usage across IMG2BUF/BUF2IMG/IMG2IMG.

## FILE: `sources/graphics/mesa/src/asahi/vulkan/hk_cmd_pool.c`
- **Purpose:** Vulkan command-pool object lifecycle and recycling of command BOs (main + USC).
- **Important symbols/config:** `hk_cmd_bo_create/destroy`, `hk_cmd_pool_alloc_bo`, `hk_cmd_pool_free_bo_list`, `hk_cmd_pool_free_usc_bo_list`.
- **Dependencies:** `agx_bo_*` allocation/mapping and Vulkan `vk_command_pool_*` helpers.
- **Integration role:** Supplies reusable BO backing for command buffer building and upload streams.
- **Risks:** Cache-size cutoff uses `>` checks, so threshold behavior is easy to misread; counter/list consistency is correctness-critical.
- **Study notes:** Follow BO ownership transitions between pool free lists and command-buffer local lists.

## FILE: `sources/graphics/mesa/src/asahi/vulkan/hk_cmd_pool.h`
- **Purpose:** Declares command-pool and recyclable command-BO structures.
- **Important symbols/config:** `HK_CMD_BO_SIZE` (128 KiB), `HK_CMD_POOL_BO_MAX` (32), `hk_cmd_bo`, `hk_cmd_pool`.
- **Dependencies:** `vk_command_pool`, AGX BO type, Mesa list utilities.
- **Integration role:** Shared contract used by command-buffer code and pool implementation.
- **Risks:** Fixed BO sizing can become a performance tuning bottleneck for large workloads.
- **Study notes:** Keep in mind there are two BO pools: regular and USC-low-VA.

## FILE: `sources/graphics/mesa/src/asahi/vulkan/hk_descriptor_set.c`
- **Purpose:** Encodes Vulkan descriptor updates/copies/templates into AGX-packed descriptor buffer contents.
- **Important symbols/config:** `write_sampled_image_view_desc`, `write_storage_image_view_desc`, `write_buffer_desc`, `write_dynamic_buffer_desc`, `hk_UpdateDescriptorSets`, template update helpers.
- **Dependencies:** Image view/buffer view/sampler/buffer objects, descriptor layout metadata, AGX descriptor pack formats.
- **Integration role:** Core data path from API descriptor writes to shader-visible descriptor memory and dynamic-buffer side arrays.
- **Risks:** Heavy reliance on asserts for bounds/invariants; duplicated write logic across normal/push/template paths can drift; border-color multi-plane/sampler-plane rules are delicate.
- **Study notes:** Distinguish static descriptor-buffer bytes vs `dynamic_buffers[]` side storage; immutable sampler initialization happens during set creation.

## FILE: `sources/graphics/mesa/src/asahi/vulkan/hk_descriptor_set.h`
- **Purpose:** Defines descriptor pool/set objects and packed descriptor payload structs.
- **Important symbols/config:** `hk_sampled_image_descriptor` (64B), `hk_storage_image_descriptor` (48B), `hk_buffer_address` (matches bounded-global address format), `hk_push_descriptor_set`.
- **Dependencies:** AGX packed descriptor structs, Vulkan object base types.
- **Integration role:** ABI between descriptor writers and shader/command binding code.
- **Risks:** Struct layout correctness is strict; static asserts guard hole-free packing.
- **Study notes:** `hk_buffer_address.zero` must remain zero for NIR address-format compatibility.

## FILE: `sources/graphics/mesa/src/asahi/vulkan/hk_descriptor_set_layout.c`
- **Purpose:** Builds internal descriptor-set layout metadata (offsets/strides/flags/immutable samplers) and support queries.
- **Important symbols/config:** `hk_descriptor_stride_align_for_type`, `hk_CreateDescriptorSetLayout`, `hk_GetDescriptorSetLayoutSupport`, blake3 layout hashing.
- **Dependencies:** Physical-device limits, sampler/ycbcr metadata, Vulkan descriptor-layout core helpers.
- **Integration role:** Produces canonical layout data used by pool allocation, update encoding, and pipeline layout compatibility.
- **Risks:** Uses temporary pointer tagging to sort bindings by binding index (fragile pattern); mutable-descriptor stride/alignment accumulation is complex.
- **Study notes:** Variable descriptor count is only valid on last binding; dynamic descriptors contribute count but no descriptor-buffer stride.

## FILE: `sources/graphics/mesa/src/asahi/vulkan/hk_descriptor_set_layout.h`
- **Purpose:** Declares internal per-binding and per-layout metadata structures.
- **Important symbols/config:** `hk_descriptor_set_binding_layout` fields (`type`, `flags`, `offset`, `stride`, `dynamic_buffer_index`, immutable samplers).
- **Dependencies:** Vulkan descriptor layout base object types.
- **Integration role:** Shared schema for layout creation, descriptor update, and allocation sizing.
- **Risks:** `stride`/`dynamic_buffer_index` are `uint8_t`; overflow assumptions rely on global limits.
- **Study notes:** `non_variable_descriptor_buffer_size` excludes variable-count tail.

## FILE: `sources/graphics/mesa/src/asahi/vulkan/hk_descriptor_table.c`
- **Purpose:** Thread-safe indexed descriptor table allocator backed by one BO plus free-index stack.
- **Important symbols/config:** `hk_descriptor_table_grow_locked`, `hk_descriptor_table_alloc_locked`, `hk_descriptor_table_add/remove`.
- **Dependencies:** AGX BO allocation/mapping, Mesa mutex + allocator.
- **Integration role:** Used for globally indexed descriptor heaps (samplers, occlusion query slots).
- **Risks:** Sparse/rebind growth is explicitly unimplemented (`table->bo == NULL` assert path); init currently forces `min=max`, so capacity is fixed upfront.
- **Study notes:** Remove path zeroes descriptor memory and performs O(n) double-free sanity scan.

## FILE: `sources/graphics/mesa/src/asahi/vulkan/hk_descriptor_table.h`
- **Purpose:** Declares descriptor table state and API.
- **Important symbols/config:** `desc_size`, `alloc/max_alloc`, `next_desc`, `free_table`, `mutex`.
- **Dependencies:** AGX BO and Mesa `simple_mtx`.
- **Integration role:** Reusable allocator utility for small fixed-format descriptor heaps.
- **Risks:** Free-table memory growth and max capacity must be provisioned correctly at init.
- **Study notes:** Allocation policy is stack-like reuse via `free_table`.

## FILE: `sources/graphics/mesa/src/asahi/vulkan/hk_device.c`
- **Purpose:** Logical-device bring-up/teardown and ownership of major subsystems.
- **Important symbols/config:** perf flags (`HK_PERF_*`), `hk_upload_rodata`, internal shader caches (`hk_internal_shaders`), sampler heap refcounting, `null_fs` precompile.
- **Dependencies:** DRM discovery/open, AGX device libs, Vulkan device/wsi dispatch tables, queue init, meta subsystem.
- **Integration role:** Central integration node connecting dispatch, resource managers, queues, meta pipelines, scratch, and external BO tracking.
- **Risks:** Complex failure-unwind chain; debug perf flags can disable robustness features; several assumptions are assert-only (timestamp scaling equality).
- **Study notes:** Read init order and matching destroy order together; sampler heap dedup is hash on packed sampler bytes.

## FILE: `sources/graphics/mesa/src/asahi/vulkan/hk_device.h`
- **Purpose:** Declares `hk_device` and related internal cache/heap structs.
- **Important symbols/config:** `hk_internal_key`, `hk_internal_shaders`, `hk_sampler_heap`, `hk_rc_sampler`, scratch alloc helpers.
- **Dependencies:** AGX device/scratch/bg_eot, Vulkan device/meta/queue types.
- **Integration role:** Shared internal state contract across most Vulkan driver modules.
- **Risks:** Many subsystems rely on lock discipline (`samplers.lock`, `scratch.lock`, rwlock for external BOs).
- **Study notes:** `hk_device_alloc_scratch` is the public helper enforcing locked scratch growth.

## FILE: `sources/graphics/mesa/src/asahi/vulkan/hk_device_memory.c`
- **Purpose:** Implements Vulkan device-memory allocate/import/export/map/unmap and host coherence API stubs.
- **Important symbols/config:** external memory props (`hk_opaque_fd_mem_props`, `hk_dma_buf_mem_props`), external BO refcount tracking arrays, map/unmap `*_KHR`/placed-map support.
- **Dependencies:** AGX BO import/export/bind/map, physical memory-type tables, atomic heap accounting.
- **Integration role:** Bridge between Vulkan memory objects and AGX BOs, including virtio external-resource bookkeeping.
- **Risks:** `agx_bo_bind` failure path returns directly (`VK_ERROR_UNKNOWN`) without local cleanup; flush/invalidate are no-op by design; mapping enforces single active mapping only.
- **Study notes:** Import path transfers FD ownership only after successful import; heap usage tracks BO size, not requested allocation size.

## FILE: `sources/graphics/mesa/src/asahi/vulkan/hk_device_memory.h`
- **Purpose:** Declares device-memory wrapper object and exported external-memory property constants.
- **Important symbols/config:** `hk_device_memory { vk, bo, map }`.
- **Dependencies:** Vulkan `vk_device_memory` base and AGX BO type.
- **Integration role:** Handle cast/structure consumed by buffers/images bind paths and map/unmap APIs.
- **Risks:** None beyond BO lifetime correctness in callers.
- **Study notes:** Mapping pointer is tracked separately from `bo->_map`.

## FILE: `sources/graphics/mesa/src/asahi/vulkan/hk_event.c`
- **Purpose:** Vulkan event object implementation plus command-buffer event set/reset/wait entrypoints.
- **Important symbols/config:** event status stored as `VkResult` in a BO (`HK_EVENT_MEM_SIZE`), GPU writes via `hk_queue_write`.
- **Dependencies:** command-buffer flush/end helpers, AGX BO alloc/map.
- **Integration role:** Synchronization primitive wiring for API compatibility.
- **Risks:** Per-event dedicated BO is noted as wasteful; `CmdWaitEvents2` currently acts as coarse pipeline drain instead of fine-grained event waits.
- **Study notes:** CPU `Set/Reset/Get` directly read/write mapped status memory.

## FILE: `sources/graphics/mesa/src/asahi/vulkan/hk_event.h`
- **Purpose:** Declares event object data model.
- **Important symbols/config:** `hk_event { bo, addr, status }`.
- **Dependencies:** Vulkan object base + AGX BO.
- **Integration role:** Shared event representation for API and command submission code.
- **Risks:** None beyond BO allocation overhead.
- **Study notes:** `addr` mirrors BO VA for GPU-side queue writes.

## FILE: `sources/graphics/mesa/src/asahi/vulkan/hk_format.c`
- **Purpose:** Reports format properties and DRM modifier capabilities for physical device queries.
- **Important symbols/config:** `agx_best_modifiers[]`, `hk_modifier_features`, list emitters for `*_PROPERTIES_LIST_EXT` variants.
- **Dependencies:** format feature helpers (`hk_get_image_format_features`, `hk_get_buffer_format_features`), Vulkan outarray utilities.
- **Integration role:** Capability surface used by WSI/modifier negotiation and app format selection.
- **Risks:** Intentionally suppresses modifier exposure for specific formats and unsupported compression combinations.
- **Study notes:** Modifier tiling feature bits are derived from linear vs optimal format properties.

## FILE: `sources/graphics/mesa/src/asahi/vulkan/hk_image.c`
- **Purpose:** Implements image feature queries, image creation/layout selection, memory requirements/binding, sparse metadata behavior, and host-image-copy paths.
- **Important symbols/config:** `HK_PLANE_ALIGN_B`/`HK_SPARSE_ALIGN_B`, compression predicates (`hk_can_compress*`), tiling/modifier selection, sparse tail offset handling (`HK_MIP_TAIL_START_OFFSET`), host copy helpers.
- **Dependencies:** AIL layout/tile APIs, format utilities, AGX VA/BO APIs, Vulkan image framework and external-memory rules.
- **Integration role:** Core translation layer from Vulkan image model to AGX memory layout + feature exposure; feeds image-view descriptor packing and meta copy paths.
- **Risks:** Several TODO/`UNREACHABLE` branches in sparse and certain copy conversions; compressed/complex host-copy paths are incomplete in places; many constraints enforced by spec-driven branching complexity.
- **Study notes:** Key mental model is per-plane `ail_layout` + disjoint binding rules; D32S8 is split into separate depth/stencil planes internally.

## FILE: `sources/graphics/mesa/src/asahi/vulkan/hk_image.h`
- **Purpose:** Declares internal image/image-plane structures and common helpers.
- **Important symbols/config:** `hk_image_plane` (layout/VA/map/sparse_map), `hk_image` (disjoint + planes), `hk_format_to_pipe_format` special cases, `hk_image_aspects_to_plane`.
- **Dependencies:** Vulkan image core, AIL layout, pipe format helpers.
- **Integration role:** Shared image ABI used by view creation, copy/clear/meta, and memory bind code.
- **Risks:** Aspect-to-plane mapping correctness is critical for D/S and multiplane formats.
- **Study notes:** Sparse-tail constant comment explains virtual offset indirection strategy mandated by Vulkan sparse metadata semantics.

## FILE: `sources/graphics/mesa/src/asahi/vulkan/hk_image_view.c`
- **Purpose:** Creates packed AGX texture/PBE descriptors for each image-view plane across sampled/storage/input/EOT/EMRT usages.
- **Important symbols/config:** `translate_image_view_type`, swizzle composition, `pack_texture`, `pack_pbe`, per-plane descriptor bundle in `hk_image_view`.
- **Dependencies:** image layout metadata, AGX descriptor pack structs, format description/swizzle utilities.
- **Integration role:** Converts Vulkan image-view semantics into hardware descriptors consumed by shaders and render backend paths.
- **Risks:** High branching complexity around cubes/MSAA/compression/sparse; some assumptions are assert-heavy and usage-specific.
- **Study notes:** Compare texture vs PBE packing paths when debugging mismatched read/write behavior; sparse descriptors pivot to secondary page table addresses.

## FILE: `sources/graphics/mesa/src/asahi/vulkan/hk_image_view.h`
- **Purpose:** Declares image-view object and packed descriptor storage.
- **Important symbols/config:** `HK_MAX_PLANES` (3), `HK_MAX_IMAGE_DESCS`, per-plane texture/PBE descriptor fields.
- **Dependencies:** AGX pack types and Vulkan image-view base.
- **Integration role:** Storage container for all prepacked descriptors emitted at `CreateImageView`.
- **Risks:** Descriptor count/layout assumptions are fixed by struct schema.
- **Study notes:** Each plane carries multiple descriptor variants to avoid per-draw repacking.

## FILE: `sources/graphics/mesa/src/asahi/vulkan/hk_instance.c`
- **Purpose:** Implements Vulkan instance lifecycle, instance extension enumeration, DRI option parsing, and proc address plumbing.
- **Important symbols/config:** `instance_extensions`, `hk_dri_options`, `hk_init_dri_options`, build-id extraction into `driver_build_sha`.
- **Dependencies:** Vulkan instance/wsi helpers, driconf/xmlconfig, build-id utilities.
- **Integration role:** Establishes global driver config and physical-device discovery hooks before device creation.
- **Risks:** Build-id lookup failure aborts instance init; extension set depends on compile-time platform macros.
- **Study notes:** DRI booleans (`no_border`, `fake_minmax`, `image_view_min_lod`, `vertex_stores`) directly influence later device/runtime behavior.

## FILE: `sources/graphics/mesa/src/asahi/vulkan/hk_instance.h`
- **Purpose:** Declares instance object state and runtime config flags.
- **Important symbols/config:** `driver_build_sha`, `force_vk_vendor`, and boolean runtime toggles.
- **Dependencies:** `vk_instance`, xmlconfig option caches.
- **Integration role:** Shared state carrier from instance setup into physical-device/device creation policy.
- **Risks:** Low; mostly configuration plumbing.
- **Study notes:** Good anchor for tracing config values from drirc into behavior changes.

