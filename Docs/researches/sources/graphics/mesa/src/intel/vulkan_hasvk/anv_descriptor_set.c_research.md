# Research: sources/graphics/mesa/src/intel/vulkan_hasvk/anv_descriptor_set.c

Source group: `group-021574-461e2c9b40b0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/intel/vulkan_hasvk/anv_blorp.c`

- **Purpose:** BLORP-backed implementation of many transfer/clear/resolve Vulkan commands for `anv` (copy/blit/fill/update/clear/MSAA resolve/aux ops), plus BLORP device/batch setup.
- **Important symbols/configuration:**
  - `anv_device_init_blorp` / `anv_device_finish_blorp`: initializes BLORP callbacks and selects gen-specific exec (`gfx7/gfx75/gfx8`).
  - Shader cache hooks: `lookup_blorp_shader`, `upload_blorp_shader` use `device->internal_cache`.
  - Batch helpers: `anv_blorp_batch_init` adds `BLORP_BATCH_USE_COMPUTE` when queue is compute-only.
  - Surface conversion: `get_blorp_surf_for_anv_image`, `get_blorp_surf_for_anv_buffer`, `get_blorp_surf_for_anv_shadow_image`.
  - Special layout sentinel: `ANV_IMAGE_LAYOUT_EXPLICIT_AUX` bypasses layout-derived aux selection.
  - Major entrypoints: `anv_CmdCopyImage2`, `anv_CmdCopyBufferToImage2`, `anv_CmdCopyImageToBuffer2`, `anv_CmdBlitImage2`, `anv_CmdCopyBuffer2`, `anv_CmdUpdateBuffer`, `anv_CmdFillBuffer`, clear commands, resolve commands, and internal aux ops (`anv_image_ccs_op`, `anv_image_mcs_op`, `anv_image_hiz_*`).
- **Dependencies:** BLORP (`blorp_copy/blit/clear/...`), ISL surface/format/mocs helpers, Vulkan util sanitize/range helpers, image layout→aux mapping, cmd-buffer pipe-bit tracking, shadow-surface support.
- **Integration role:** Central bridge between Vulkan transfer/clear semantics and Intel BLORP GPU operations; also updates ANV tracking (`anv_cmd_buffer_mark_image_written`, pending pipe bits).
- **Risks/edge cases:**
  - Heavy reliance on explicit cache/pipe flush bits; missing/incorrect bits can cause stale reads or hazards.
  - Aux usage/layout correctness is critical; wrong aux mode can corrupt resolves/fast-clears.
  - Shadow stencil/image paths duplicate writes and must stay coherent with main surface.
  - Gen switch in BLORP init is strict (`UNREACHABLE` for unknown `verx10`).
- **Study notes:** Good file for understanding ANV transfer pipeline, aux-surface lifecycle (MCS/CCS/HiZ), and where Vulkan copy/clear calls become BLORP ops.

---

### `sources/graphics/mesa/src/intel/vulkan_hasvk/anv_cmd_buffer.c`

- **Purpose:** Command buffer state/lifecycle and core binding/update commands (pipeline bind, descriptor bind, push constants, vertex/xfb binds, push descriptors) for hasvk.
- **Important symbols/configuration:**
  - Lifecycle: `anv_create_cmd_buffer`, `anv_cmd_buffer_reset`, `anv_cmd_buffer_destroy`.
  - State init/reset helpers: `anv_cmd_state_init/finish/reset`, `anv_cmd_pipeline_state_finish`.
  - Gen-dispatch wrappers: `anv_cmd_buffer_emit_state_base_address`, `anv_cmd_buffer_mark_image_written`, `anv_cmd_emit_conditional_render_predicate`.
  - Dirty tracking: `set_dirty_for_bind_map` updates descriptor/push-constant dirty masks via bind-map BLAKE3 digests.
  - Binding entrypoints: `anv_CmdBindPipeline`, `anv_CmdBindDescriptorSets2KHR`, `anv_CmdBindVertexBuffers2`, `anv_CmdBindTransformFeedbackBuffersEXT`.
  - Push data: `anv_CmdPushConstants2KHR`, `anv_cmd_buffer_gfx_push_constants`, `anv_cmd_buffer_cs_push_constants`.
  - Push descriptors: `anv_cmd_buffer_push_descriptor_set`, `anv_CmdPushDescriptorSet2KHR`, `anv_CmdPushDescriptorSetWithTemplate2KHR`.
- **Dependencies:** Vulkan common command-buffer framework (`vk_command_buffer_*`), ANV state streams/pools, pipeline bind maps and shader prog-data, descriptor set/layout code, per-gen backend hooks.
- **Integration role:** Owns command recording-side state transitions and dirty-bit propagation that downstream draw/dispatch emission depends on.
- **Risks/edge cases:**
  - Push descriptor memory lifetime and `set_used_on_gpu` reallocation path are correctness-sensitive.
  - Dynamic offset consumption must match layout counts exactly.
  - Descriptor/push dirty-bit correctness directly affects whether updated bindings reach hardware.
- **Study notes:** Pair with later command emission files to see how these dirty flags trigger actual packet emission.

---

### `sources/graphics/mesa/src/intel/vulkan_hasvk/anv_descriptor_set.c`

- **Purpose:** Descriptor set/layout/pool implementation, descriptor writes/copies/templates, and pipeline layout hashing/reference management.
- **Important symbols/configuration:**
  - Descriptor data model: `anv_descriptor_data_for_type`, `anv_descriptor_data_for_mutable_type`, size helpers, bindless capability/requirement checks.
  - Layout APIs: `anv_GetDescriptorSetLayoutSupport`, `anv_CreateDescriptorSetLayout`, `anv_DestroyDescriptorSetLayout`.
  - Pipeline layout: `anv_CreatePipelineLayout`, `anv_DestroyPipelineLayout`, with BLAKE3 hashing of effective layout content.
  - Pool management: `anv_CreateDescriptorPool`, `anv_ResetDescriptorPool`, `anv_DestroyDescriptorPool`, free-list and VMA-backed descriptor BO management.
  - Set allocation/free: `anv_AllocateDescriptorSets`, `anv_FreeDescriptorSets`, internal `anv_descriptor_set_create/destroy`.
  - Descriptor writes: `anv_descriptor_set_write_image_view`, `..._buffer_view`, `..._buffer`, `..._inline_uniform_data`, `anv_UpdateDescriptorSets`, template path.
- **Dependencies:** Vulkan descriptor structs/extensions (mutable, inline uniform, variable counts, host-only pools), ISL surface state encoding, util VMA heap allocator, BLAKE3, ANV sampler/image/buffer view abstractions.
- **Integration role:** Defines the memory/layout contract consumed by command-buffer binding code and shader binding maps; emits descriptor-buffer payloads and surface-state handles used at draw/dispatch time.
- **Risks/edge cases:**
  - Mutable descriptor type sizing/data-union logic must match all allowed types.
  - Host-only descriptor pools skip GPU state allocations; callers must respect that path.
  - Variable descriptor count affects set size, buffer-view count, and descriptor-buffer size; mismatch can cause out-of-bounds writes.
  - Multi-planar combined image sampler handling inflates descriptor footprint and is easy to regress.
- **Study notes:** This file is the canonical place for ANV descriptor memory layout rules; essential when debugging binding-table pressure, bindless behavior, or descriptor update correctness.

