# Research: sources/graphics/mesa/src/kosmickrisp/vulkan/kk_descriptor_set_layout.c

Source group: `group-021589-637af524910e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/kosmickrisp/vulkan/kk_bo.c`
- **Purpose:** Allocates/frees backend buffer objects (`kk_bo`) backed by Metal heaps and mapped Metal buffers.
- **Important symbols/config:** `kk_alloc_bo`, `kk_destroy_bo`, `KK_MTL_RESOURCE_OPTIONS`, x86_64 workaround bit `8` forcing >=16KB alignment.
- **Dependencies:** `mtl_*` bridge APIs, `kk_device_add/remove_heap_to_residency_set`, Vulkan error helpers, Mesa alloc helpers.
- **Integration role:** Core allocator used by memory, descriptor pools, command-buffer transient uploads, events, heap utilities.
- **Risks:** TODO notes max-256MB handling; alignment/workaround policy is platform-conditional and tied to env-controlled workaround mask.

### `sources/graphics/mesa/src/kosmickrisp/vulkan/kk_bo.h`
- **Purpose:** Defines `kk_bo` structure and BO lifecycle API.
- **Important symbols/config:** `mtl_handle` (heap), `map` (buffer view), `gpu` address, `cpu` pointer, `size_B`.
- **Dependencies:** Metal type definitions (`mtl_types.h`), Vulkan core types.
- **Integration role:** Shared low-level memory object across virtually all Vulkan object implementations.
- **Risks:** Struct exposes raw CPU/GPU pointers; correctness relies on disciplined lifetime management by callers.

### `sources/graphics/mesa/src/kosmickrisp/vulkan/kk_buffer.c`
- **Purpose:** Implements Vulkan buffer object create/destroy/bind/address/memory-requirements paths.
- **Important symbols/config:** `kk_CreateBuffer`, `kk_GetDeviceBufferMemoryRequirements`, `kk_BindBufferMemory2`, external handle support for `VK_EXTERNAL_MEMORY_HANDLE_TYPE_MTLHEAP_BIT_EXT`.
- **Dependencies:** `vk_buffer` helpers, Metal buffer creation, physical-device limits (`max_buffer_size`), memory object (`kk_device_memory`).
- **Integration role:** Connects Vulkan buffer abstraction to Metal-backed memory suballocation/binding.
- **Risks:** Texel-buffer alignment TODO unresolved; `kk_GetBufferOpaqueCaptureDescriptorDataEXT` returns success without writing payload; sparse/external handling is intentionally limited.

### `sources/graphics/mesa/src/kosmickrisp/vulkan/kk_buffer.h`
- **Purpose:** Declares backend `kk_buffer` wrapper and helper conversions/range utilities.
- **Important symbols/config:** `struct kk_buffer { vk_buffer + mtl_handle }`, `kk_buffer_addr_range`, `kk_buffer_to_mtl_resource`.
- **Dependencies:** `kk_private`, `kk_device_memory`, Vulkan `vk_buffer`.
- **Integration role:** Standard bridge object used by descriptor writes, copy, draw, dispatch.
- **Risks:** Null-buffer behavior returns zero-range/null resource; callers must handle safely.

### `sources/graphics/mesa/src/kosmickrisp/vulkan/kk_buffer_view.c`
- **Purpose:** Implements buffer-view format feature reporting and Metal texel-buffer view creation/destruction.
- **Important symbols/config:** `kk_get_buffer_format_features`, `kk_CreateBufferView`, usage flags (`SHADER_READ/WRITE/ATOMIC`), `texel_buffer_gpu_id`.
- **Dependencies:** format translation (`vk_format_to_pipe_format`, `kk_get_va_format`), image layout struct, Metal texture-from-buffer API.
- **Integration role:** Enables uniform/storage texel buffer descriptors via texture-backed views.
- **Risks:** Format-alignment worst-case TODO remains; behavior assumes supported VA format exists once creation proceeds.

### `sources/graphics/mesa/src/kosmickrisp/vulkan/kk_buffer_view.h`
- **Purpose:** Declares buffer-view state and exported format-feature helper.
- **Important symbols/config:** `kk_buffer_view` contains Vulkan object, Metal texture handle, GPU resource ID.
- **Dependencies:** `vk_buffer_view`, Metal types, physical-device forward declaration.
- **Integration role:** Descriptor update path consumes `texel_buffer_gpu_id` for texel-buffer descriptors.
- **Risks:** Resource-ID/handle validity is critical for descriptor correctness.

### `sources/graphics/mesa/src/kosmickrisp/vulkan/kk_cmd_buffer.c`
- **Purpose:** Core command-buffer lifecycle/state management: begin/end/reset, descriptor binding, push descriptors/constants, transient uploads.
- **Important symbols/config:** `kk_cmd_buffer_ops`, `kk_cmd_allocate_buffer`, `kk_upload_descriptor_root`, `kk_CmdPipelineBarrier2`, per-stage descriptor states.
- **Dependencies:** command pool allocators, encoder APIs, descriptor-set layout/state, BO allocator, util dynarray.
- **Integration role:** Central coordinator between Vulkan recording API and backend encoder/data uploads.
- **Risks:** `CmdPipelineBarrier2` is coarse (encoder break/restart, ignores detailed dependency fields); transient BO growth tied to command recording patterns.

### `sources/graphics/mesa/src/kosmickrisp/vulkan/kk_cmd_buffer.h`
- **Purpose:** Defines command-buffer internal state model for graphics/compute/rendering/descriptors and helper APIs.
- **Important symbols/config:** `kk_root_descriptor_table`, `kk_descriptor_state`, `kk_graphics_state`, `kk_cmd_buffer`, dirty bits.
- **Dependencies:** shader, image, descriptor, dynarray, Vulkan command-buffer core.
- **Integration role:** Shared contract across draw/dispatch/copy/meta/encoder modules.
- **Risks:** Large mutable state surface; correctness depends on dirty tracking consistency and explicit release/reset paths.

### `sources/graphics/mesa/src/kosmickrisp/vulkan/kk_cmd_clear.c`
- **Purpose:** Implements clear-color/depth-stencil via dynamic rendering and temporary image views.
- **Important symbols/config:** `clear_image`, `render_view_type`, special R64 clear remap to `R32G32_UINT`.
- **Dependencies:** `vk_meta_create_image_view`, image helpers, rendering entrypoints.
- **Integration role:** Provides Vulkan clear commands by building minimal render passes per subresource range.
- **Risks:** Iterative per-level/per-range view creation can be expensive; correctness relies on precise subresource/aspect handling.

### `sources/graphics/mesa/src/kosmickrisp/vulkan/kk_cmd_copy.c`
- **Purpose:** Implements buffer-buffer, buffer-image, image-buffer, and image-image copy paths.
- **Important symbols/config:** `vk_buffer_image_copy_to_mtl_buffer_image_copy`, `copy_image`, `copy_through_buffer`, `can_do_image_to_image_copy`.
- **Dependencies:** Metal blit APIs, format utilities, image-plane/aspect helpers, transient BO allocator.
- **Integration role:** Chooses direct texture copy when possible, otherwise emulates via temporary buffer staging.
- **Risks:** TODO: incomplete 3D<->2D-array handling in fallback path; complex compressed/depth-stencil conversion logic is error-prone.

### `sources/graphics/mesa/src/kosmickrisp/vulkan/kk_cmd_dispatch.c`
- **Purpose:** Implements direct/base/indirect compute dispatch and compute-state flushing.
- **Important symbols/config:** `kk_flush_compute_state`, `kk_CmdDispatchBase`, root descriptor upload for compute.
- **Dependencies:** encoder compute path, shader state, descriptor root/push flush helpers.
- **Integration role:** Compute-side execution entrypoints for normal and precompiled kernel dispatch.
- **Risks:** Assumes compute pipeline/shader binding is valid; no-op for zero-sized dispatches hides invalid app usage but avoids Metal validation noise.

### `sources/graphics/mesa/src/kosmickrisp/vulkan/kk_cmd_draw.c`
- **Purpose:** Main graphics draw implementation with dynamic-state flush, render-pass setup interactions, indexed/indirect/multidraw handling, geometry unrolling.
- **Important symbols/config:** `kk_flush_gfx_state`, `kk_unroll_geometry`, `kk_needs_index_robustness`, `kk_CmdBeginRendering`/`EndRendering2KHR`, draw variants.
- **Dependencies:** encoder render path, shader metadata, format swizzle data, query pool, libkk helper kernels.
- **Integration role:** Converts Vulkan dynamic rendering + draw APIs into Metal render commands with workaround/emulation paths.
- **Risks:** High complexity around restart/robustness/index promotion; many TODO/workaround paths; behavior depends heavily on correct dirty-bit transitions.

### `sources/graphics/mesa/src/kosmickrisp/vulkan/kk_cmd_meta.c`
- **Purpose:** Wraps Vulkan meta operations (fill/update/blit/resolve/clear) with state save/restore for graphics/compute pipelines.
- **Important symbols/config:** `kk_meta_save`, `kk_meta_begin/end`, `kk_cmd_bind_map_buffer`, `kk_meta_init_render`.
- **Dependencies:** `vk_meta` device ops, command-buffer descriptor/shader state, transient BO allocation.
- **Integration role:** Reuses Mesa meta framework while preserving KK command-buffer state coherence.
- **Risks:** Save/restore scope is selective (not full global state), so future state additions can regress meta interop if not included.

### `sources/graphics/mesa/src/kosmickrisp/vulkan/kk_cmd_pool.c`
- **Purpose:** Command-pool create/destroy/trim plumbing.
- **Important symbols/config:** `kk_CreateCommandPool`, `kk_DestroyCommandPool`, `kk_TrimCommandPool`.
- **Dependencies:** Vulkan command-pool helpers, device allocator.
- **Integration role:** Owns allocation arena for command-buffer objects.
- **Risks:** Minimal logic; legacy free-list fields initialized but not actively used here.

### `sources/graphics/mesa/src/kosmickrisp/vulkan/kk_cmd_pool.h`
- **Purpose:** Declares `kk_cmd_pool` wrapper and helper cast/device accessor.
- **Important symbols/config:** `free_mem`, `free_gart_mem` list heads.
- **Dependencies:** `vk_command_pool`, `kk_private`.
- **Integration role:** Base object used by cmd-buffer creation/reset/destroy paths.
- **Risks:** Naming/comments suggest inherited structure from another driver lineage, increasing maintenance ambiguity.

### `sources/graphics/mesa/src/kosmickrisp/vulkan/kk_debug.c`
- **Purpose:** Parses driver debug env var and stores global debug flags.
- **Important symbols/config:** `MESA_KK_DEBUG`, flags `nir`, `msl`, `force_robustness`, `kk_process_debug_variable`.
- **Dependencies:** Mesa debug option helpers.
- **Integration role:** Central debug switchboard consumed by compiler/runtime paths.
- **Risks:** Global mutable flags; initialization timing affects behavior consistency.

### `sources/graphics/mesa/src/kosmickrisp/vulkan/kk_debug.h`
- **Purpose:** Declares debug flag enum, global variable, and macro accessor.
- **Important symbols/config:** `KK_DEBUG_NIR`, `KK_DEBUG_MSL`, `KK_DEBUG_FORCE_ROBUSTNESS`, `KK_DEBUG(flag)`.
- **Dependencies:** None beyond common headers/macros.
- **Integration role:** Lightweight compile/runtime feature gating interface.
- **Risks:** Macro-driven checks are cheap but can obscure call-site behavior when overused.

### `sources/graphics/mesa/src/kosmickrisp/vulkan/kk_descriptor_set.c`
- **Purpose:** Implements descriptor set update/copy/template paths plus descriptor pool/set allocation and destruction.
- **Important symbols/config:** `write_*_desc` helpers, `kk_CreateDescriptorPool`, `kk_AllocateDescriptorSets`, dynamic buffer side-array handling, immutable sampler initialization.
- **Dependencies:** descriptor layout/type definitions, buffer/image/sampler views, VMA heap allocator, BO allocator.
- **Integration role:** Core descriptor memory model (descriptor buffer-style payload + dynamic-buffer metadata) used by graphics/compute binding.
- **Risks:** Heavy assert-based assumptions; mutable/inline/dynamic descriptors increase complexity; fragmentation semantics depend on VMA heap behavior.

### `sources/graphics/mesa/src/kosmickrisp/vulkan/kk_descriptor_set.h`
- **Purpose:** Defines descriptor pool/set/push-set structures and update helper declarations.
- **Important symbols/config:** `kk_descriptor_pool` with single backing BO + `util_vma_heap`, `kk_descriptor_set.dynamic_buffers[]`, `kk_push_descriptor_set`.
- **Dependencies:** `vk_object`, descriptor type headers, list/VMA helpers.
- **Integration role:** Shared data structures used by update/bind/flush code paths.
- **Risks:** Flexible array for dynamic buffers requires precise allocation sizing discipline.

### `sources/graphics/mesa/src/kosmickrisp/vulkan/kk_descriptor_set_layout.c`
- **Purpose:** Builds descriptor-set layout metadata (offsets, strides, dynamic indices, hashing, support checks).
- **Important symbols/config:** `kk_descriptor_stride_align_for_type`, `kk_CreateDescriptorSetLayout`, `kk_GetDescriptorSetLayoutSupport`, BLAKE3 layout hash.
- **Dependencies:** mutable descriptor extension structs, sampler objects, Vulkan layout helpers.
- **Integration role:** Defines binary layout contract consumed by descriptor writes and command-buffer root table binding.
- **Risks:** Multiple extension interactions (mutable, variable count, embedded immutable samplers) are nuanced; some paths marked TODO/placeholder.

### `sources/graphics/mesa/src/kosmickrisp/vulkan/kk_descriptor_set_layout.h`
- **Purpose:** Declares descriptor-binding/layout structures and helper conversion APIs.
- **Important symbols/config:** per-binding `type/flags/array_size/offset/stride/dynamic_buffer_index/immutable_samplers`.
- **Dependencies:** `vk_descriptor_set_layout`, bitset utilities.
- **Integration role:** Canonical metadata model for descriptor encoding and runtime bind behavior.
- **Risks:** Size fields are compact (`uint8_t stride/index`), requiring careful bounds assertions across future format growth.

### `sources/graphics/mesa/src/kosmickrisp/vulkan/kk_descriptor_types.h`
- **Purpose:** Defines packed wire-format descriptor payload structs consumed by shaders.
- **Important symbols/config:** `kk_sampled_image_descriptor` (64B), `kk_storage_image_descriptor` (8B), `kk_buffer_address` (16B).
- **Dependencies:** none beyond base private header.
- **Integration role:** ABI between CPU descriptor writes and GPU-side descriptor reads.
- **Risks:** Layout/size must remain exact; comments note sampled descriptor size optimization TODO.

### `sources/graphics/mesa/src/kosmickrisp/vulkan/kk_device.c`
- **Purpose:** Device creation/destruction, dispatch-table setup, sampler heap management, residency-set management, env option parsing.
- **Important symbols/config:** `kk_CreateDevice`, `kk_DestroyDevice`, `kk_sampler_heap_add/remove`, `kk_device_make_resources_resident`, env vars `MESA_KK_GPU_CAPTURE`, `MESA_KK_DISABLE_WORKAROUNDS`.
- **Dependencies:** queue/meta/lib init modules, query table, Metal residency/gpu-capture APIs, Vulkan common/wsi entrypoints.
- **Integration role:** Top-level runtime bootstrap; wires subsystems and global resource residency behavior.
- **Risks:** Workaround parser is permissive (`atoi`), capture lifecycle depends on env and teardown ordering.

### `sources/graphics/mesa/src/kosmickrisp/vulkan/kk_device.h`
- **Purpose:** Declares `kk_device` and major subsystem state.
- **Important symbols/config:** sampler heap/query tables, residency set, precompiled cache, queue/meta, geometry heap, workaround/capture flags.
- **Dependencies:** queue/query/meta/Vulkan device headers, Metal types.
- **Integration role:** Central cross-module state anchor.
- **Risks:** Many mutable subsystems in one struct; sequencing requirements are strict during init/fini.

### `sources/graphics/mesa/src/kosmickrisp/vulkan/kk_device_lib.c`
- **Purpose:** Loads precompiled libkk shader sources and builds Metal compute pipelines for helper kernels.
- **Important symbols/config:** `build_precompiled_shaders`, `libkk_AppleSilicon`, hardcoded `"main_entrypoint"`.
- **Dependencies:** Metal library/function/pipeline creation, precompiled shader metadata.
- **Integration role:** Provides kernel programs used by draw/copy/query/emulation helpers.
- **Risks:** Hardcoded entrypoint TODO; failure path returns `vk_error(dev, result)` while `result` is not set on some failures (possible incorrect error propagation).

### `sources/graphics/mesa/src/kosmickrisp/vulkan/kk_device_memory.c`
- **Purpose:** Implements Vulkan device-memory alloc/free/map/unmap/import-export (Metal heap handle).
- **Important symbols/config:** `kk_mtlheap_mem_props`, `kk_AllocateMemory`, `kk_MapMemory2KHR`, `kk_GetMemoryMetalHandleEXT`.
- **Dependencies:** BO allocator, device residency set, Vulkan metal extension types, memory helpers.
- **Integration role:** Bridges Vulkan memory objects to Metal heap-backed BOs with CPU mapping.
- **Risks:** Allocation alignment currently fixed 4KB TODO; map/unmap is simple pointer bookkeeping (no placed mapping yet); flush/invalidate are no-op stubs.

### `sources/graphics/mesa/src/kosmickrisp/vulkan/kk_device_memory.h`
- **Purpose:** Declares `kk_device_memory` object and external-memory properties symbol.
- **Important symbols/config:** contains `vk_device_memory`, `kk_bo *bo`, `void *map`.
- **Dependencies:** `kk_bo`, Vulkan device-memory helpers.
- **Integration role:** Storage type used by buffer/image bind paths.
- **Risks:** Single-map pointer model assumes strict map/unmap lifecycle.

### `sources/graphics/mesa/src/kosmickrisp/vulkan/kk_encoder.c`
- **Purpose:** Manages Metal command encoders/buffers for render/compute/blit plus pre-gfx compute stream, synchronization, submission, and deferred cleanup.
- **Important symbols/config:** `kk_encoder_init/submit/end`, `kk_encoder_signal_fence_and_end`, `kk_render_encoder`, `kk_compute_encoder`, `upload_queue_writes`.
- **Dependencies:** queue handles, Metal events/fences/encoders, command-buffer state, libkk immediate/query kernels.
- **Integration role:** Execution backend translating recorded command-buffer phases into synchronized Metal encoder streams.
- **Risks:** Synchronization/event protocol is intricate; encoder-type transitions and queued-write flushing are correctness-critical and easy to regress.

### `sources/graphics/mesa/src/kosmickrisp/vulkan/kk_encoder.h`
- **Purpose:** Declares encoder state structs and lifecycle/access APIs.
- **Important symbols/config:** `kk_encoder_internal` (cmd buffer, current encoder, fence list), `kk_encoder` (main/pre_gfx/event counters, queued writes/query-copy payloads).
- **Dependencies:** Metal types, Vulkan types, dynarray.
- **Integration role:** Shared contract between command recording modules and queue submission path.
- **Risks:** Event counter fields and fence semantics must stay consistent with `.c` implementation invariants.

### `sources/graphics/mesa/src/kosmickrisp/vulkan/kk_event.c`
- **Purpose:** Vulkan event object implementation and command-buffer event set/reset operations.
- **Important symbols/config:** events backed by 32-bit BO (`KK_EVENT_MEM_SIZE`), `kk_CmdSetEvent2`, `kk_CmdResetEvent2`, no-op `kk_CmdWaitEvents2`.
- **Dependencies:** BO allocator, command-buffer immediate write queue upload.
- **Integration role:** Provides lightweight synchronization primitive state visible to host and command stream.
- **Risks:** `CmdWaitEvents2` intentionally does nothing, so semantics rely on broader execution ordering assumptions.

### `sources/graphics/mesa/src/kosmickrisp/vulkan/kk_event.h`
- **Purpose:** Declares `kk_event` object layout.
- **Important symbols/config:** `bo`, GPU `addr`, mapped `status` pointer.
- **Dependencies:** Vulkan object base and BO forward declaration.
- **Integration role:** Shared state used by host event APIs and command event writes.
- **Risks:** Host-visible status is raw mapped memory, so coherence assumptions are implicit.

### `sources/graphics/mesa/src/kosmickrisp/vulkan/kk_format.c`
- **Purpose:** Defines Vulkan/pipe/Metal format capability table and reports format properties.
- **Important symbols/config:** large `kk_vf_formats[]` table with swizzle/capability/texel-buffer flags; `kk_get_va_format`; `kk_GetPhysicalDeviceFormatProperties2`.
- **Dependencies:** `kk_buffer_view`/`kk_image` feature helpers, Metal format enums, Vulkan format conversion utilities.
- **Integration role:** Central format capability authority for image/buffer view creation, feature queries, and render-clear swizzle behavior.
- **Risks:** Coverage is intentionally partial with TODOs (YUV/extended formats etc.); emulated/non-native swizzles require consistent handling across pipeline stages.

### `sources/graphics/mesa/src/kosmickrisp/vulkan/kk_format.h`
- **Purpose:** Declares format capability struct and format lookup APIs.
- **Important symbols/config:** `kk_va_format` fields (`unswizzle`, format ID, filter/write/color/blend/msaa/resolve/sparse/atomic, texel-buffer capability, `is_native`).
- **Dependencies:** `u_format` and private shared definitions.
- **Integration role:** Type contract used by format table consumers across buffer/image/render paths.
- **Risks:** Capability bits are compact and manually maintained; mismatches with Metal backend capabilities can cause subtle feature-reporting bugs.

