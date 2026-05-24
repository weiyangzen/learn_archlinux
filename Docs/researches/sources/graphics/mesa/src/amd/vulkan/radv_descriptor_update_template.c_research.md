# Research: sources/graphics/mesa/src/amd/vulkan/radv_descriptor_update_template.c

Source group: `group-020769-a17c036d1553`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/amd/vulkan/radv_debug_nir.c`
- **Purpose:** Implements shader-side debug helpers: `printf` capture/dump and virtual-address validity tracking for NIR-generated debug instrumentation.
- **Important symbols/config:** `radv_printf_data_init/finish`, `radv_build_printf_args`, `radv_build_printf`, `radv_dump_printf_data`; VA path uses `RADV_VA_VALIDATION_BITS` (40), 4KB granularity, and `radv_build_is_valid_va`. Runtime knobs include `RADV_PRINTF_BUFFER_SIZE`.
- **Dependencies:** Vulkan buffer/memory/device-address APIs through `device->vk.dispatch_table`; NIR builder ops (`nir_*`); Mesa utils (`util_dynarray`, `u_printf`, `BITSET_*`).
- **Integration role:** Feeds `device->debug_nir` state used by compiler/debug passes; `radv_build_printf` emits `nir_printf` metadata while `radv_build_printf_args` serializes wave arguments into a driver-managed buffer; VA checker can emit printf on invalid addresses.
- **Risks:** Host-side parsing depends on format-token counting via `%` and fixed `element_sizes[32]`; malformed/mismatched formats could desync decode. Buffer overflow is guarded by offset+size check, but truncated output is silent. Uses host-visible coherent memory and hardcoded GPU addresses, impacting cacheability assumptions.
- **Study notes:** Track how divergence is encoded (`divergence_mask`, ballot/elect/read_first_invocation) and how header packs `invocation_count` + `format_index` into 32 bits.

## `sources/graphics/mesa/src/amd/vulkan/radv_debug_nir.h`
- **Purpose:** Declares debug-NIR data structures and APIs for printf and VA validation.
- **Important symbols/config:** `radv_printf_data`, `radv_printf_format`, `radv_printf_buffer_header`, `radv_valid_va_data`, top-level `radv_debug_nir`.
- **Dependencies:** Vulkan core types, Mesa `BITSET_WORD`, `util_dynarray`, forward-declared NIR types.
- **Integration role:** Shared contract between device init/teardown, compiler instrumentation, and runtime dump/validation code.
- **Risks:** `element_sizes[32]` caps tracked args; callers must stay within implied limits.
- **Study notes:** Read this first to understand ownership/lifetime of debug buffers inside `radv_device`.

## `sources/graphics/mesa/src/amd/vulkan/radv_descriptor_pool.c`
- **Purpose:** Implements Vulkan descriptor pool create/destroy/reset and backing memory sizing/allocation.
- **Important symbols/config:** `radv_create_descriptor_pool`, `radv_destroy_descriptor_pool_entries`, `radv_ResetDescriptorPool`; uses `VK_DESCRIPTOR_POOL_CREATE_FREE_DESCRIPTOR_SET_BIT` and `HOST_ONLY_BIT_EXT` to select allocation model.
- **Dependencies:** Descriptor set APIs, BO allocation (`radv_bo_create/destroy`), `util_vma_heap` for suballocation, mutable-descriptor sizing helper, RMV logging.
- **Integration role:** Central allocator for descriptor-set storage (GPU BO or host memory), including alignment gaps for mixed descriptor sizes and mutable descriptor worst-case sizing.
- **Risks:** Complex size accounting across descriptor types/extensions (inline uniform blocks, mutable lists, combined sampler sizes) is error-prone; wrong sizing causes pool OOM/fragmentation behavior differences.
- **Study notes:** Understand two models: freeable-set pools (VMA heap) vs non-freeable pools (linear host block with in-place set structs).

## `sources/graphics/mesa/src/amd/vulkan/radv_descriptor_pool.h`
- **Purpose:** Defines descriptor pool object layout and handle casts.
- **Important symbols/config:** `RADV_POOL_HEAP_OFFSET` (reserves VMA zero), `radv_descriptor_pool` fields for BO mapping, host-memory linear allocator state, set list, and VMA heap.
- **Dependencies:** `vk_object`, Mesa list and VMA utilities.
- **Integration role:** Shared state used by pool/set allocation and teardown paths.
- **Risks:** Dual allocation paths (`bo` vs `host_bo`/`host_memory_base`) require consistent branch handling across callers.
- **Study notes:** `entry_count/max_entry_count` is a hard cap independent of byte capacity.

## `sources/graphics/mesa/src/amd/vulkan/radv_descriptor_set.c`
- **Purpose:** Implements descriptor set layout creation/support query, set allocation/free, and descriptor write/copy update logic.
- **Important symbols/config:** `radv_CreateDescriptorSetLayout`, `radv_GetDescriptorSetLayoutSupport`, `radv_AllocateDescriptorSets`, `radv_UpdateDescriptorSets`, internal `radv_update_descriptor_sets_impl`.
- **Dependencies:** Pool allocator, descriptor write helpers (`radv_descriptors.h`), Vulkan sorted binding helper, ycbcr/sampler objects, mutable descriptor sizing, blake3 hashing.
- **Integration role:** Converts Vulkan layout/binding definitions into packed GPU-visible descriptor memory layout with alignment passes (16/32), dynamic-offset bookkeeping, immutable sampler embedding, variable-descriptor handling.
- **Risks:** Layout packing is subtle (two-pass alignment, mutable/ext rules, inline blocks); mismatches can break shader descriptor fetches. Copy between mutable/non-mutable uses `MIN2(size)` and may leave trailing bytes stale by design.
- **Study notes:** Follow `binding[b].offset/size/array_size/dynamic_offset_offset` end-to-end into write/copy loops to reason about correctness.

## `sources/graphics/mesa/src/amd/vulkan/radv_descriptor_set.h`
- **Purpose:** Declares descriptor set/layout structures and helper accessors.
- **Important symbols/config:** `radv_descriptor_set_binding_layout`, `radv_descriptor_set_layout` (hashed tail without pointers), `radv_descriptor_set_header`, `radv_immutable_samplers`, `radv_immutable_ycbcr_samplers`.
- **Dependencies:** Vulkan descriptor-set-layout base types, Blake3 hash, Mesa list.
- **Integration role:** Defines the packed ABI consumed by descriptor update paths and shader binding logic.
- **Risks:** Explicit note that hashed region must not gain pointers; violating this breaks cache/hash stability.
- **Study notes:** `dynamic_shader_stages` and `dynamic_offset_count` are key for pipeline/command-buffer dynamic descriptor handling.

## `sources/graphics/mesa/src/amd/vulkan/radv_descriptor_update_template.c`
- **Purpose:** Implements Vulkan descriptor update template creation/destruction and application to descriptor sets/push descriptors.
- **Important symbols/config:** `radv_CreateDescriptorUpdateTemplate`, `radv_UpdateDescriptorSetWithTemplate`, internal template entry fields (`src_offset/stride`, `dst_offset/stride`, immutable sampler pointer).
- **Dependencies:** Descriptor set layout metadata, descriptor write helpers, cmd buffer context for push-descriptor immutable sampler copying.
- **Integration role:** Precomputes per-entry mapping from host data blob to descriptor memory to reduce per-update overhead.
- **Risks:** Template assumes descriptor types/layout bindings stay compatible; wrong `entry` metadata would cause silent memory corruption in mapped descriptor memory.
- **Study notes:** Compare logic against `radv_update_descriptor_sets_impl`; they intentionally mirror descriptor-type handling.

## `sources/graphics/mesa/src/amd/vulkan/radv_descriptor_update_template.h`
- **Purpose:** Declares update-template object/entry structures and command-buffer helper API.
- **Important symbols/config:** `radv_descriptor_update_template_entry`, `radv_descriptor_update_template`, non-dispatch handle casts.
- **Dependencies:** Vulkan object base, descriptor types.
- **Integration role:** Compact executable plan for template-driven descriptor writes.
- **Risks:** Mixed units (`dst_*` in dwords/array units, `src_*` in bytes) require careful maintenance.
- **Study notes:** `immutable_samplers` pointer is only meaningful for push-descriptor paths.

## `sources/graphics/mesa/src/amd/vulkan/radv_descriptors.c`
- **Purpose:** Provides descriptor-type alignment/sizing helpers and extension entrypoints for descriptor buffer/heap write operations.
- **Important symbols/config:** `radv_descriptor_alignment`, `radv_mutable_descriptor_type_size_alignment`, `radv_GetDescriptorEXT`, `radv_WriteSamplerDescriptorsEXT`, `radv_WriteResourceDescriptorsEXT`.
- **Dependencies:** Sampler/image-view/buffer-view helper code, physical-device descriptor-size queries.
- **Integration role:** Bridge between Vulkan EXT descriptor APIs and RADV’s internal descriptor encoding routines.
- **Risks:** Mutable descriptor support intentionally limited to specific types in size/alignment helper; unsupported types return `false`, so callers must validate robustly.
- **Study notes:** Good entry for understanding external descriptor-buffer pathways independent of descriptor sets.

## `sources/graphics/mesa/src/amd/vulkan/radv_descriptors.h`
- **Purpose:** Inline descriptor encoding primitives used across pool/set/template/device paths.
- **Important symbols/config:** `radv_write_*_descriptor` family, `radv_write_image_descriptor_ycbcr`, `radv_write_combined_image_sampler_descriptor`, acceleration-structure descriptor writer.
- **Dependencies:** Buffer/image/sampler objects, Vulkan helpers (`vk_buffer_address/range`), AMD raw buffer descriptor builder.
- **Integration role:** Canonical low-level encoding layer for all descriptor writes; centralizes null-handling, alignment, and HW workarounds.
- **Risks:** Incorrect descriptor size assumptions or wrong type/size pairing triggers `UNREACHABLE` or bad descriptor data. Robustness behaviors (range alignment, null descriptors) are encoded here, so regressions are high impact.
- **Study notes:** Track GFX-specific workaround in `radv_write_buffer_descriptor` for SMEM null PRT bug.

## `sources/graphics/mesa/src/amd/vulkan/radv_device.c`
- **Purpose:** Core logical-device lifecycle and large swath of runtime setup/teardown (tools, tracing, caches, queues, shader compiler state, MSAA defaults, debug options).
- **Important symbols/config:** `radv_CreateDevice`/`radv_DestroyDevice`; tool init chain includes `radv_init_va_validation` and `radv_printf_data_init`; cache-disable logic in `radv_device_is_cache_disabled`; extensive env/debug flags (`RADV_FORCE_VRS*`, `RADV_DEBUG_*`, `RADV_TRAP_HANDLER`).
- **Dependencies:** Nearly all RADV subsystems (queues, meta, tracing, RMV/RGP, shader parts, memory/cache, debug NIR), Vulkan dispatch table plumbing, winsys contexts/BO APIs.
- **Integration role:** Orchestrates ordering constraints: debug/tool buffers must exist before compiler-info finalization so shader compilation sees `printf_enabled`/`debug_nir` and cache policy.
- **Risks:** Initialization order is critical; partial-failure unwind correctness is complex. Enabling debug-NIR features disables cache use (hardcoded addresses), affecting performance/behavior expectations.
- **Study notes:** Focus on `radv_device_init_tools`, `radv_device_init_compiler_info`, and `radv_device_is_cache_disabled` to connect debug instrumentation with compilation/runtime behavior.

## `sources/graphics/mesa/src/amd/vulkan/radv_device.h`
- **Purpose:** Declares `radv_device` and related enums/aux structs; central state container for RADV logical device.
- **Important symbols/config:** `struct radv_device` fields for queues, tracing, caches, debug NIR (`debug_nir`), compiler info, descriptor-related properties.
- **Dependencies:** Broad include surface (pipeline, queue, shader, rra, vk_device, etc.).
- **Integration role:** Shared state contract used throughout driver implementation.
- **Risks:** Very high coupling; field lifetime/order assumptions from `.c` initializers and destroy paths must remain synchronized.
- **Study notes:** Use alongside `radv_CreateDevice` to map where each major field is initialized and torn down.

## `sources/graphics/mesa/src/amd/vulkan/radv_device_memory.c`
- **Purpose:** Implements Vulkan device memory allocation/free/map/import/export and related reporting/logging.
- **Important symbols/config:** `radv_alloc_memory`, `radv_free_memory`, `radv_MapMemory2`/`UnmapMemory2`; handles imports (fd, AHB, host pointer), export flags, capture-replay address, overallocation guard.
- **Dependencies:** winsys BO APIs, image/buffer metadata helpers, WSI memory hints, RMV/device-memory-report hooks, VA validation updates.
- **Integration role:** Central policy point translating Vulkan memory requests into RADV BO domain/flags, and updating debug VA bitset for allocated/freed ranges.
- **Risks:** Many extension-conditioned paths and flag interactions (DCC/GFX12, implicit sync, replayable, zero-init) increase regression surface. Must maintain consistency between allocation accounting and failure unwind.
- **Study notes:** The VA-validation hooks (`radv_va_validation_update_page`) are key linkage between memory management and debug-NIR VA checks.

## `sources/graphics/mesa/src/amd/vulkan/radv_device_memory.h`
- **Purpose:** Declares device-memory object and public allocation/free helpers.
- **Important symbols/config:** `struct radv_device_memory` fields (`bo`, dedicated `image`/`buffer`, heap/allocation size, import/export handle types, optional AHB handle).
- **Dependencies:** Vulkan object base, Android interop header.
- **Integration role:** Shared memory object representation used by memory, image, buffer, and external-memory entrypoints.
- **Risks:** Mixed ownership sources (driver-created vs imported vs user-pointer) require callers to respect cleanup semantics in `radv_free_memory`.
- **Study notes:** `alloc_size`/`heap_index` are used for over-allocation accounting and should be considered authoritative for heap tracking.

