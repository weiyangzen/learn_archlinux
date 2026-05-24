# Research: sources/graphics/mesa/src/nouveau/vulkan/nvk_descriptor_set_layout.c

Source group: `group-021705-3e701e081aab`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/nouveau/vulkan/nvk_cmd_indirect.c`
- **Purpose:** Implements Vulkan generated/indirect command preprocessing and execution for NVK, including `VK_EXT_device_generated_commands` and `VK_KHR_copy_memory_indirect`.
- **Important symbols/config:** `nvk_indirect_commands_layout` caches compiled preprocess shaders (`init`, `process`), `cmd_seq_stride_B`, `qmd_size_per_seq_B`; NIR builders (`build_process_shader`, `build_init_shader`) synthesize GPU-side command streams; token handlers for graphics/compute paths.
- **Dependencies:** Heavy on NIR (`nir_builder`), pushbuffer packet macros (`NV9097/NVA0C0/NVC6C0/NVC7C0`), physical-device class checks, QMD layout helpers (`nak_*`), command-buffer dispatch helpers.
- **Integration role:** Bridges high-level Vulkan token layouts to low-level HW push commands/QMD scheduling; used by `CmdPreprocessGeneratedCommandsEXT`, `CmdExecuteGeneratedCommandsEXT`, and indirect copy command path.
- **Risks:** Many `assert`/`UNREACHABLE` assumptions (token order/types, stage constraints, alignment, local-size bitfields); subtle arch-conditional signaling paths; stride/padding correctness is critical to avoid malformed push streams.
- **Study notes:** Follow flow: layout creation -> shader compilation -> preprocess dispatch -> cache invalidation -> indirect push replay. Compute path additionally allocates/paches per-sequence QMD + root table.

### `sources/graphics/mesa/src/nouveau/vulkan/nvk_cmd_meta.c`
- **Purpose:** Meta-operation wrapper for image blit/resolve/rendering-resolve while preserving/restoring command-buffer graphics state.
- **Important symbols/config:** `nvk_meta_save` snapshot struct; `nvk_meta_begin`/`nvk_meta_end`; `nvk_cmd_bind_map_buffer` for meta buffer mapping; `dev->meta` policy flags (`use_gs_for_layer`, `use_rect_list_pipeline`).
- **Dependencies:** `vk_meta_*` helpers, descriptor-state root accessors, shader rebind APIs, NV9097 shadow-RAM/statistics methods.
- **Integration role:** Ensures temporary meta pipelines/descriptors do not corrupt user pipeline state in command buffers.
- **Risks:** State restoration breadth is large (dynamic state, shaders, VB0, descriptor roots); missing any field causes latent rendering bugs.
- **Study notes:** Restoration includes replaying shadow RAM and forcing cbuf dirtiness; descriptor set 0 handling differs by set type (set/push/buffer).

### `sources/graphics/mesa/src/nouveau/vulkan/nvk_cmd_pool.c`
- **Purpose:** Vulkan command pool implementation plus recyclable memory/QMD object management.
- **Important symbols/config:** `nvk_cmd_mem_create/destroy`, `nvk_cmd_qmd_create/destroy`, free lists (`free_mem`, `free_gart_mem`, `free_qmd`), `NVK_DEBUG_TRASH_MEMORY` poisoning.
- **Dependencies:** `nvkmd` mapped alloc APIs, `nvk_heap` for QMD on older hardware, Vulkan command-pool core helpers.
- **Integration role:** Supplies backing BOs and per-command QMD resources to command buffers; supports trim/reset reuse.
- **Risks:** Wrong free-list routing (GART vs local) or stale contents can break submission determinism; debug poisoning changes behavior and may expose uninitialized usage.
- **Study notes:** Reuse-first policy before allocation; `TrimCommandPool` and destroy both purge cached free objects.

### `sources/graphics/mesa/src/nouveau/vulkan/nvk_cmd_pool.h`
- **Purpose:** Declares command-pool data structures and allocation/free APIs.
- **Important symbols/config:** `NVK_CMD_MEM_SIZE` (64 KiB), `NVK_CMD_QMD_SIZE` (256), `nvk_cmd_mem`, `nvk_cmd_qmd`, `nvk_cmd_pool`.
- **Dependencies:** `vk_command_pool`, `nvk_private`, linked-list utility.
- **Integration role:** Shared contract used by command-buffer code for transient push/upload memory and QMD ownership transfer.
- **Risks:** Size constants are ABI-like assumptions in multiple modules (e.g., indirect copy batching).
- **Study notes:** Separate free lists for local vs GART memory hint different placement/visibility requirements.

### `sources/graphics/mesa/src/nouveau/vulkan/nvk_debug.h`
- **Purpose:** Central debug flag bitmask enum for NVK runtime behavior overrides.
- **Important symbols/config:** `NVK_DEBUG_*` flags for push dump/sync, memory init patterns, VM logging, cbuf disable, force GART/coherent.
- **Dependencies:** Referenced broadly via `pdev->debug_flags`.
- **Integration role:** Runtime toggles used in memory allocation, command pool poisoning, and submission diagnostics.
- **Risks:** Some flags materially alter memory placement/coherency and can mask or introduce bugs.
- **Study notes:** `FORCE_GART` and `FORCE_COHERENT` are policy overrides; useful when triaging memory-domain issues.

### `sources/graphics/mesa/src/nouveau/vulkan/nvk_descriptor_set.c`
- **Purpose:** Implements descriptor write/copy/update-template paths, descriptor pool/set lifecycle, and `vkGetDescriptorEXT`.
- **Important symbols/config:** `nvk_descriptor_writer` tracks dirty byte ranges and performs aligned `nvkmd_mem_sync_map_to_gpu`; per-type encoders (`write_*_desc`), pool allocator via `util_vma_heap`, `HEAP_START` sentinel base.
- **Dependencies:** Descriptor layout metadata, image/buffer/sampler/view objects, edb buffer-view cache, memory sync primitives.
- **Integration role:** Converts Vulkan descriptor APIs into packed NVK descriptor payloads + dynamic buffer side arrays.
- **Risks:** Alignment/stride correctness is critical; dynamic descriptor paths bypass descriptor buffer bytes and must stay consistent with pipeline binding logic; mutable descriptors require careful stride/alignment maxing.
- **Study notes:** Immutable samplers are pre-seeded at set creation; host-only descriptor pools use CPU memory (no GPU sync calls).

### `sources/graphics/mesa/src/nouveau/vulkan/nvk_descriptor_set.h`
- **Purpose:** Declares descriptor pool/set objects and push-descriptor update APIs.
- **Important symbols/config:** `nvk_descriptor_pool` (GPU mem or host_mem + VMA heap), `nvk_descriptor_set` (layout/map/offset/size + `dynamic_buffers[]`), `nvk_descriptor_set_addr`.
- **Dependencies:** `nvk_descriptor_types`, `util_vma`, `vk_descriptor_update_template`.
- **Integration role:** Structural backbone for descriptor allocation and command-state descriptor binding.
- **Risks:** `nvk_descriptor_set_addr` assumes `pool->mem` exists; callers must not use for host-only pools.
- **Study notes:** Flexible array for dynamic buffers ties directly to layout dynamic descriptor count.

### `sources/graphics/mesa/src/nouveau/vulkan/nvk_descriptor_set_layout.c`
- **Purpose:** Builds descriptor set layout metadata: binding ordering, offsets/strides, dynamic-buffer indices, immutable sampler storage, support queries.
- **Important symbols/config:** `nvk_descriptor_stride_align_for_type`, `nvk_max_descriptor_size`, `non_variable_descriptor_buffer_size`, `max_buffer_size`, `dynamic_ubos` bitset, embedded immutable sampler upload.
- **Dependencies:** Physical-device capabilities, descriptor type structs, sampler metadata, pipeline-layout utilities, Blake3 hashing.
- **Integration role:** Produces canonical layout consumed by descriptor writers and pipeline layout compatibility logic.
- **Risks:** Variable descriptor binding must be last (enforced by asserts); mutable descriptor type lists can inflate stride/alignment; embedded immutable sampler path assumes strict binding shape.
- **Study notes:** Hash includes ycbcr conversion state from immutable samplers to preserve pipeline-layout identity correctness.

### `sources/graphics/mesa/src/nouveau/vulkan/nvk_descriptor_set_layout.h`
- **Purpose:** Public internal definitions for descriptor set layout/binding metadata.
- **Important symbols/config:** `nvk_descriptor_set_binding_layout` fields (`type`, `flags`, `array_size`, `offset`, `stride`, `dynamic_buffer_index`, `immutable_samplers`); `embedded_samplers_addr`.
- **Dependencies:** Vulkan descriptor layout base type and bitset utility.
- **Integration role:** Common schema shared by layout creation, descriptor writes, and descriptor-state consumption.
- **Risks:** `stride`/`dynamic_buffer_index` are `uint8_t`; relies on global limits keeping values in range.
- **Study notes:** `flags` stored as `VkDescriptorSetLayoutCreateFlagBits` in struct, though API uses bitmask type.

### `sources/graphics/mesa/src/nouveau/vulkan/nvk_descriptor_table.c`
- **Purpose:** Thread-safe descriptor index allocator/table over a growable contiguous memory arena.
- **Important symbols/config:** `in_use` bitset is source of truth; `free_table` + `next_desc` are hints; grow path doubles alloc; add/insert/remove operations.
- **Dependencies:** `nvk_mem_arena`, `util/bitset`, hash-less index management, mutex in arena.
- **Integration role:** Used by global descriptor spaces (notably image/sampler tables and EDB cache descriptor backing).
- **Risks:** Duplicate free-table entries are tolerated but require periodic compaction to avoid overflow; incorrect lock discipline would corrupt allocator state.
- **Study notes:** `remove` clears descriptor contents before recycling, reducing stale descriptor exposure.

### `sources/graphics/mesa/src/nouveau/vulkan/nvk_descriptor_table.h`
- **Purpose:** Declares descriptor-table struct/API and small helpers.
- **Important symbols/config:** `desc_size`, `alloc/max_alloc`, `next_desc`, `free_count`, `in_use`, `free_table`.
- **Dependencies:** `nvk_mem_arena`, bitset, mutex helpers.
- **Integration role:** Shared allocator abstraction for global descriptor objects.
- **Risks:** Comment notes free-table may contain non-free duplicates; consumers must trust `in_use`, not free-table alone.
- **Study notes:** `nvk_descriptor_table_alloc_count()` locks around `alloc` read, exposing capacity (not active count).

### `sources/graphics/mesa/src/nouveau/vulkan/nvk_descriptor_types.h`
- **Purpose:** Defines packed descriptor payload structs/unions and architecture-dependent UBO descriptor interpretation helpers.
- **Important symbols/config:** bitfield descriptors (`sampled_image`, `storage_image`, `buffer_view`), EDB descriptor struct, `nvk_bindless_cbuf`/`_2`, `nvk_buffer_address`, `union nvk_buffer_descriptor`.
- **Dependencies:** device class info and NIL types.
- **Integration role:** Binary contract between descriptor writers and shader-side lowering/consumption.
- **Risks:** Bitfield packing is compiler-sensitive (guarded by static asserts); any mismatch breaks GPU reads.
- **Study notes:** `nvk_ubo_descriptor_addr()` decodes union differently for Turing+ and Hopper+.

### `sources/graphics/mesa/src/nouveau/vulkan/nvk_device.c`
- **Purpose:** Core logical-device bring-up/teardown, subsystem initialization, dispatch-table composition, and SLM/printf support.
- **Important symbols/config:** `nvk_CreateDevice` init chain (nvkmd dev, upload queue, zero page, descriptor tables, EDB cache, heaps, queues, meta, printf), `nvk_slm_area_ensure`, layered dispatch workaround table.
- **Dependencies:** nvkmd backend, upload queue, heaps, descriptor tables, meta subsystem, queue management, Vulkan common entrypoints.
- **Integration role:** Central orchestrator wiring all resource managers used by command/descriptor/memory paths.
- **Risks:** Long failure-unwind ladder; ordering bugs can leak resources or use uninitialized subsystems; queue_count==0 path intentionally skips many components.
- **Study notes:** Reserves global null image descriptor (index 0) and pre-Maxwell TXF sampler descriptor (index 0) during device init.

### `sources/graphics/mesa/src/nouveau/vulkan/nvk_device.h`
- **Purpose:** Declares `nvk_device` object and key embedded subsystems.
- **Important symbols/config:** members for nvkmd handle, upload queue, descriptor tables, heaps (`shader/event/qmd`), SLM area, meta device, cached meta shaders (`copy_queries`, `copy_indirect`).
- **Dependencies:** many internal subsystem headers.
- **Integration role:** Shared state root accessed across nearly all NVK modules.
- **Risks:** Cross-module direct field access increases coupling; lifetime assumptions must match create/destroy ordering.
- **Study notes:** `nvk_device_physical*` helpers expose typed access to parent physical device.

### `sources/graphics/mesa/src/nouveau/vulkan/nvk_device_memory.c`
- **Purpose:** Implements Vulkan device-memory allocation/import/export/map/flush/invalidate semantics plus debug/zero init behavior.
- **Important symbols/config:** `nvk_memory_type_flags`, external memory property constants, dedicated-image alignment/compression rules, import paths (`opaque fd`/`dma-buf`), `VK_MEMORY_MAP_PLACED_BIT_EXT`.
- **Dependencies:** nvkmd memory APIs, upload queue for non-mappable init fills, physical-device memory type/heaps.
- **Integration role:** Backend for all buffer/image memory objects and host mapping synchronization.
- **Risks:** Complex allocation policy matrix (shared/import/dedicated/compression) is easy to regress; alignment/page-size decisions affect correctness/perf; client-map lifecycle strictly enforced.
- **Study notes:** Debug/init patterns use `0xF1` (host visible) or `0xCAFEF00D` fill (device-side upload queue); imported FDs transfer ownership on success.

### `sources/graphics/mesa/src/nouveau/vulkan/nvk_device_memory.h`
- **Purpose:** Declares NVK device-memory wrapper and external-memory property exports.
- **Important symbols/config:** `nvk_device_memory` (`vk_device_memory`, optional `dedicated_image`, backing `nvkmd_mem*`).
- **Dependencies:** Vulkan device-memory base.
- **Integration role:** Typed handle layer used by allocation/map/free and image/buffer binding paths.
- **Risks:** `dedicated_image` metadata must stay coherent with allocation-time conditions.
- **Study notes:** External memory props exposed as globals for capability queries.

### `sources/graphics/mesa/src/nouveau/vulkan/nvk_edb_bview_cache.c`
- **Purpose:** Precomputes and serves descriptor-buffer typed-buffer view descriptors covering VA space.
- **Important symbols/config:** `bvdesc_key` (`format/chunk/rgb_offset`), chunked 4GiB/2GiB view scheme, RGB special-case (3GiB + channel offset), descriptor index lookup via hash table.
- **Dependencies:** descriptor table `dev->images`, NIL descriptor construction, format utilities.
- **Integration role:** Enables `VK_EXT_descriptor_buffer` typed buffer descriptors without per-`VkBufferView` object lifetime tracking.
- **Risks:** Large descriptor footprint; relies on VA range assumptions and size constraints (`size_B <= view_stride_B` assert).
- **Study notes:** Returned descriptor includes OOB alpha behavior encoding to match format semantics for software-bounds-checked accesses.

### `sources/graphics/mesa/src/nouveau/vulkan/nvk_edb_bview_cache.h`
- **Purpose:** Declares EDB buffer-view cache API and design rationale.
- **Important symbols/config:** `nvk_edb_bview_cache` with hash table, init/finish/get_descriptor APIs.
- **Dependencies:** descriptor type structs and pipe format types.
- **Integration role:** Interface consumed by descriptor encoding paths (`GetDescriptorEXT`, texel-buffer descriptors).
- **Risks:** Documentation notes shader lowering must pair with this cache correctly for bounds/offset correctness.
- **Study notes:** Header comment explains why NV hardware requires this indirection for descriptor-buffer typed views.

### `sources/graphics/mesa/src/nouveau/vulkan/nvk_event.c`
- **Purpose:** Implements Vulkan events and AMD buffer markers via GPU semaphore write/acquire commands.
- **Important symbols/config:** `nvk_event_report_semaphore`, `vk_stage_flags_to_nv9097_pipeline_location`, event memory size `sizeof(VkResult)`.
- **Dependencies:** event heap allocations, command-buffer push infrastructure, class-specific semaphore methods (`NV9097`, `NV90C0`, `NV90B5`), synchronization helpers.
- **Integration role:** Provides `Set/Reset/WaitEvent2` and `CmdWriteBufferMarker2AMD` behavior integrated with pipeline-stage semantics.
- **Risks:** Stage-to-pipeline mapping is heuristic/order-dependent; unknown flags assert to zero; subchannel-dependent programming differences are fragile.
- **Study notes:** Event status also host-visible pointer (`event->status`) for `GetEventStatus`; GPU writes update same backing memory.

### `sources/graphics/mesa/src/nouveau/vulkan/nvk_event.h`
- **Purpose:** Declares NVK event object and stage-mapping helper.
- **Important symbols/config:** `nvk_event` stores GPU address + mapped `VkResult*`.
- **Dependencies:** Vulkan object base.
- **Integration role:** Shared event type for API entrypoints and command-buffer ops.
- **Risks:** Status pointer validity depends on event heap mapping lifetime.
- **Study notes:** Cast helpers provide non-dispatch handle conversions.

### `sources/graphics/mesa/src/nouveau/vulkan/nvk_format.c`
- **Purpose:** Format capability helpers and vertex-attribute format translation table for NV hardware.
- **Important symbols/config:** `nvk_format_supports_atomics/storage`, massive `nvk_vf_formats[]` mapping `VkFormat -> nvk_va_format`, `nvk_GetPhysicalDeviceFormatProperties2`.
- **Dependencies:** NIL format support checks, Vulkan format feature helpers, pipe format metadata.
- **Integration role:** Central format-policy source used by pipeline setup, descriptor paths, and physical-device queries.
- **Risks:** Table completeness/correctness is critical; wrong swap/type/bit-width encodings break vertex fetch.
- **Study notes:** 64-bit storage format exposure is gated by Vulkan `shaderImageInt64Atomics` feature due to SPIR-V capability coupling.

### `sources/graphics/mesa/src/nouveau/vulkan/nvk_format.h`
- **Purpose:** Declares format helper APIs and vertex-attribute format struct.
- **Important symbols/config:** `nvk_va_format`, `nvk_format_to_pipe_format` special-cases `R10X6/R12X4` variants to 16-bit pipe formats.
- **Dependencies:** Vulkan and Gallium format headers.
- **Integration role:** Shared format conversion and capability interface across NVK modules.
- **Risks:** Special-case mappings may hide precision semantics; must stay aligned with shader/image handling.
- **Study notes:** `NVK_VA_BIT_WIDTH_NONE` used for high-word field in packed VA descriptions.

### `sources/graphics/mesa/src/nouveau/vulkan/nvk_heap.c`
- **Purpose:** General GPU heap allocator built on growable memory arena + VMA suballocation.
- **Important symbols/config:** `nvk_heap_init/alloc/free/upload`, `overalloc` behavior, contiguous grow handling, upload-queue fallback when direct map-write unavailable.
- **Dependencies:** `nvk_mem_arena`, `util_vma_heap`, upload queue, device mutexing.
- **Integration role:** Used for shader/event/QMD heaps and other persistent GPU allocations.
- **Risks:** Async upload semantics require strict ordering assumptions; fast alloc/free reuse relies on upload queue ordering correctness.
- **Study notes:** For mapped arenas, allocation alignment may be increased to satisfy map restrictions.

### `sources/graphics/mesa/src/nouveau/vulkan/nvk_heap.h`
- **Purpose:** Declares heap abstraction and helper inline APIs.
- **Important symbols/config:** `nvk_heap` = memory arena + VMA heap + overalloc.
- **Dependencies:** `nvk_mem_arena`, `util_vma`.
- **Integration role:** Common allocator interface used by multiple subsystems.
- **Risks:** Callers must pair allocated `size` exactly when freeing.
- **Study notes:** Provides flush helper and contiguous base-address query wrapper.

### `sources/graphics/mesa/src/nouveau/vulkan/nvk_host_copy.c`
- **Purpose:** CPU/host-side implementations of `VK_EXT_host_image_copy` operations (memory<->image, image->image, transition checks).
- **Important symbols/config:** conversion helpers (`vk_to_nil_*`), `memcpy2d`, per-plane map/unmap with coarse sync, tiled/linear conversion via NIL copy helpers, `VK_HOST_IMAGE_COPY_MEMCPY_EXT` fast path.
- **Dependencies:** image plane metadata (`nil` layouts/tiling), device memory mapping/sync, Vulkan image layout helpers.
- **Integration role:** Enables host-driven image transfer path without GPU queue submission.
- **Risks:** Uses broad sync ranges (“TODO: more granular”); tiled paths involve complex offset/extent conversions; temporary allocations for tiled->tiled copies can be large.
- **Study notes:** `TransitionImageLayoutEXT` currently only asserts host-transfer images have no zcull metadata, then returns success.

