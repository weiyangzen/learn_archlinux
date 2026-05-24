# Research: sources/graphics/mesa/src/intel/vulkan/anv_buffer_view.c

Source group: `group-021552-2055f4516c57`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/intel/vulkan/anv_blorp.c`

- **Purpose:** Vulkan ANV-to-BLORP bridge for transfer/clear/resolve paths. It wires BLORP context init/teardown, shader cache upload/lookup, surface construction, queue-engine selection, and many `vkCmd*` implementations (`Copy*`, `Blit*`, `Clear*`, `Resolve*`, memory update/fill).
- **Important symbols/config:**
  - BLORP context hooks: `lookup_blorp_shader`, `upload_blorp_shader`, `upload_dynamic_state`, `get_fp64_nir`, `blorp_get_surface_address`.
  - Device lifecycle: `anv_device_init_blorp`, `anv_device_finish_blorp`.
  - Batch policy: `anv_blorp_batch_init` sets `BLORP_BATCH_USE_COMPUTE`/`BLORP_BATCH_USE_BLITTER`, forces `BLORP_BATCH_EMIT_3DSTATE_VF`, optionally disables VF distribution.
  - Queue/engine usage mapping: `get_usage_flag_for_cmd_buffer`.
  - Companion-RCS routing policy: `anv_blorp_execute_on_companion`, `anv_blorp_blitter_execute_on_companion2`.
  - Aux ops wrappers: `exec_ccs_op`, `exec_mcs_op`, `anv_image_hiz_op`, `anv_image_hiz_clear`, plus fast-clear decision paths.
  - Special layout sentinel: `ANV_IMAGE_LAYOUT_EXPLICIT_AUX`.
- **Dependencies:**
  - Core ANV internals (`anv_private.h`) for image layout/aux tracking, cache flush bits, address/mocs helpers, queue-family state.
  - BLORP/ISL stack (`blorp_*`, `isl_*`) for blit/copy/clear/resolve operations and surface metadata.
  - Gen-specific dispatch via `anv_genX(...)`.
  - Vulkan helper utilities (`vk_image_*`, `vk_find_struct_const`).
- **Integration role:**
  - This is the central execution layer for non-draw image/buffer operations in ANV, including fallback routing between render/compute/blitter engines.
  - It updates ANV hazard tracking (`anv_cmd_buffer_mark_image_written`, pending pipe bits, query pending bits).
  - It handles compression-aware behavior (CCS/MCS/HiZ/STC_CCS) and ASTC emulation post-processing.
- **Risks / sharp edges:**
  - Heavy synchronization/workaround surface: multiple architecture-specific WAs and cache flush hacks (e.g., texture cache flush between format reinterpretations, depth/tile/data cache sequences).
  - Engine-selection logic is correctness-critical and hardware-version dependent; regressions likely when adding new formats/aux modes.
  - Aux state and clear-color replication rules are subtle (`ISL_FORMAT_RAW` override paths, cross-aspect cases).
  - Some behavior relies on strict assertions (layer counts, plane compatibility, queue assumptions), so malformed call chains can fail hard in debug.
- **Study notes:**
  - Follow call chains from public entrypoints (`anv_CmdCopyImage2`, `anv_CmdClearColorImage`, `anv_CmdResolveImage2`) into `get_blorp_surf_for_anv_image` and aux selection.
  - Map each fast path to its fallback path (fast clear vs slow clear; native blitter vs companion RCS).
  - Cross-check where `anv_add_pending_pipe_bits` is emitted before/after BLORP ops; this file is a primary synchronization policy source.

## FILE: `sources/graphics/mesa/src/intel/vulkan/anv_buffer.c`

- **Purpose:** Buffer object lifecycle and memory binding logic for ANV Vulkan buffers, including sparse-buffer setup and device/capture address APIs.
- **Important symbols/config:**
  - Binding: `anv_bind_buffer_memory`, `anv_BindBufferMemory2`.
  - Memory requirements: `anv_get_buffer_memory_requirements`, `anv_GetDeviceBufferMemoryRequirements`.
  - Creation/destruction: `anv_CreateBuffer`, `anv_DestroyBuffer`.
  - Address queries: `anv_GetBufferDeviceAddress`, `anv_GetBufferOpaqueCaptureAddress`, descriptor capture data, device-memory capture address.
  - Surface state helper: `anv_fill_buffer_surface_state`.
  - Config knobs: protected buffers, descriptor-buffer usages, preprocess usage handling on older gens, sparse modes (`ANV_SPARSE_TYPE_*`), optional buffer compression mem types.
- **Dependencies:**
  - ANV memory model (`anv_device_memory`, BO alloc flags/pools, sparse binding helpers).
  - Vulkan common object helpers (`vk_buffer_create/destroy`, pNext struct scanning).
  - ISL for buffer surface-state encoding.
- **Integration role:**
  - Defines which memory heaps/types are legal for each buffer usage.
  - Supplies the base address/state used later by descriptor/buffer view and command emission code.
  - Emits tooling/telemetry hooks (`ANV_RMV`, address binding report).
- **Risks / sharp edges:**
  - Memory-type selection correctness is feature and generation sensitive (descriptor buffers, preprocess buffers, protected/compressed memory).
  - Sparse + capture-replay combinations have extra constraints; unsupported mixes fail early.
  - Alignment/size rules are easy to regress (64B default, sparse block size, robust-buffer-access 4-byte size alignment).
- **Study notes:**
  - Track `usage` source precedence (`VkBufferUsageFlags2CreateInfo` vs legacy usage).
  - Verify how `device->physical->memory.*_mem_types` are populated elsewhere; this file assumes those masks are authoritative.

## FILE: `sources/graphics/mesa/src/intel/vulkan/anv_buffer_view.c`

- **Purpose:** Creates/destroys `VkBufferView` and materializes corresponding surface states for texel buffer access.
- **Important symbols/config:**
  - State write helper: `anv_fill_buffer_view_surface_state`.
  - Entry points: `anv_CreateBufferView`, `anv_DestroyBufferView`.
  - Usage source: optional `VkBufferUsageFlags2CreateInfo` override.
  - Separate states for uniform texel (`general`, `ISL_SURF_USAGE_TEXTURE_BIT`) and storage texel (`storage`, `ISL_SURF_USAGE_STORAGE_BIT`).
- **Dependencies:**
  - Buffer surface-state builder from `anv_buffer.c` (`anv_fill_buffer_surface_state`).
  - Format-plane resolution (`anv_get_format_plane`, ISL layout for bytes-per-element).
  - Surface-state pool allocation/free (`bindless_surface_state_pool`).
- **Integration role:**
  - Connects buffer objects to shader-visible texel buffer descriptors by preparing the exact hardware surface state blobs.
- **Risks / sharp edges:**
  - Range alignment is rounded down to format element size; callers must tolerate truncated effective range.
  - Correct usage flag source matters (view usage override vs buffer usage) for deciding which states to allocate.
- **Study notes:**
  - Compare `view->general` vs `view->storage` consumers in descriptor emission paths to confirm when each state is expected.

## FILE: `sources/graphics/mesa/src/intel/vulkan/anv_cmd_buffer.c`

- **Purpose:** Core command-buffer state/emission management scaffold: command buffer object lifecycle, state reset/init, descriptor binding modes, push constants/descriptors, shader binding dirty tracking, RT helper state, and companion-RCS command buffer plumbing.
- **Important symbols/config:**
  - Lifecycle: `anv_create_cmd_buffer`, `anv_cmd_buffer_reset`, `anv_cmd_buffer_destroy`, `anv_cmd_buffer_ops`.
  - State init/reset/finish: `anv_cmd_state_init/reset/finish`.
  - Companion support: `anv_cmd_buffer_ensure_rcs_companion`, `anv_begin_companion_cmd_buffer_helper`, `anv_end_companion_cmd_buffer_helper`.
  - Descriptor model switching: `anv_cmd_buffer_maybe_dirty_descriptor_mode`, DB/heap bind and offset entrypoints.
  - Descriptor/push binding: `anv_cmd_buffer_bind_descriptor_set`, `anv_CmdBindDescriptorSets2`, push descriptor entrypoints.
  - Push constants: `anv_CmdPushConstants2`, `anv_CmdPushDataEXT`, gfx/cs push constant upload helpers.
  - Shader binding and dirty propagation: `anv_cmd_buffer_bind_shaders`, `bind_compute_shader`, `bind_graphics_shaders`, `set_dirty_for_bind_map`.
  - Query/pipeline flush tracking: `anv_cmd_buffer_update_pending_query_bits`.
- **Dependencies:**
  - Vulkan runtime common layer (`vk_command_buffer_*`, pipeline layout/template objects).
  - ANV state streams/pools, relocation lists, BO pools.
  - Gen-specific backends via `anv_genX(...)` for hardware packet emission.
  - BRW/RT helpers for ray-query scratch/global allocations.
- **Integration role:**
  - Central state coordinator used by nearly all command recording paths.
  - Bridges logical Vulkan API binds to internal dirty bits and eventual hardware state packets.
  - Owns auxiliary companion-command-buffer synchronization for unsupported engine operations.
- **Risks / sharp edges:**
  - Very high mutation surface: descriptor mode transitions, per-stage dirty masks, dynamic offsets, and push data replication across graphics/compute/RT.
  - Companion-RCS path introduces dual-buffer synchronization complexity and potential ordering hazards.
  - RT scratch/ray-query buffer pooling uses atomic shared buckets; size-class logic must stay consistent.
  - Query flush-bit bookkeeping is subtle; worth auditing (`clear_pending_query_bits`) when changing pipe-bit semantics.
- **Study notes:**
  - Read this with a “state machine” lens: what marks dirty, what clears dirty, and what emits later.
  - Trace one bind flow end-to-end: `CmdBindDescriptorSets2` -> `anv_cmd_buffer_bind_descriptor_set` -> dirty flags/push constants/relocs.
  - Cross-reference with gen-specific emit files to see where these dirty bits are consumed.

