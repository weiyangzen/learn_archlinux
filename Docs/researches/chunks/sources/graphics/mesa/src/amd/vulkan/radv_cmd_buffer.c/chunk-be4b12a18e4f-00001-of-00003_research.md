## `sources/graphics/mesa/src/amd/vulkan/radv_cmd_buffer.c` (chunk 1/3, bytes 0–262144)

### Purpose
Core command-buffer implementation for RADV (AMD Vulkan), covering:
- Command buffer lifecycle (`create/reset/destroy`)
- Dynamic graphics state tracking and dirty-bit propagation
- PM4/CP packet emission for shaders, raster/depth/stencil/viewport/scissor/framebuffer state
- Descriptor/push constant upload and binding plumbing
- Metadata updates for fast clear/DCC/HTILE/HiZ/VRS
- Gang submission synchronization (leader/follower CS paths, semaphores, cache flushes)

### Important symbols / configuration
- Prefetch flags: `RADV_PREFETCH_*`, grouped as graphics/compute/RT prefetch masks.
- Dynamic state setters: many `radv_cmd_set_*` helpers update `cmd_buffer->state.dynamic` plus `dirty_dynamic` and sometimes coarse `dirty` flags (for guardband, raster, RB+).
- State copy-in: `radv_bind_dynamic_state()` conditionally copies pipeline-provided dynamic state using memcmp and per-field setters.
- Queue/IP selection:
  - `radv_get_pm4_cs()` chooses primary CS for GFX/COMPUTE, gang CS for SDMA-origin contexts.
  - `radv_cmd_buffer_uses_mec()` checks compute queue + gfx level.
- Lifecycle ops table: `radv_cmd_buffer_ops` (`create/reset/destroy`).
- Upload allocator path: `radv_cmd_buffer_resize_upload_buf()`, `radv_cmd_buffer_upload_alloc*_data()`.
- Gang sync:
  - init/finalize: `radv_gang_init()`, `radv_gang_finalize()`
  - semaphores: `radv_flush_gang_*`, `radv_wait_gang_*`, `radv_gang_barrier()`
- Shader emit paths:
  - stage-specific emitters (`radv_emit_vertex_shader`, `radv_emit_fragment_shader`, `radv_emit_hw_ngg`, mesh/task handling, etc.)
  - architecture split paths (GFX6/9/10/11/12)
- Binning/VRS/sample-location controls:
  - bin size calculators (`radv_gfx9_compute_bin_size`, `radv_gfx10_compute_bin_size`)
  - VRS state and draw payload control (`gfx103_emit_vrs_state`, `gfx103_emit_vgt_draw_payload_cntl`)
  - sample locations conversion/emission (`radv_emit_sample_locations_state`)
- Framebuffer/depth-stencil programming:
  - per-generation color/DS emitters (`radv_gfx6/11/12_emit_fb_*`)
  - null DS state emitters
- Metadata update/load helpers:
  - `radv_update_*_metadata` for DCC/FCE/HiZ/TC-compat Z range and clear values.
- Prolog/epilog shader-part cache:
  - VS prolog lookup/emit (`lookup_vs_prolog`, `radv_emit_vs_prolog_state`)
  - PS epilog key generation (`lookup_ps_epilog`)

### Dependencies
- Internal RADV modules: cmd stream/cs, CP DMA, descriptors, shader parts, pipeline layout, RMV/RRA tracing, meta, SDMA.
- AMD common (`ac_*`): packet builders, descriptors, guardband math, shader arg mappings.
- Vulkan common (`vk_*`): command pool/cmd buffer helpers, render pass/format/sync utilities.
- Mesa/util: dynarray, hash sets, bit utilities, fast integer division helpers.

### Integration role
This file is the central “state marshaling + packet emission” layer between Vulkan API state and AMD hardware command streams. It integrates:
- pipeline/shader objects
- descriptors and push constants
- render attachment layout/compression metadata
- synchronization (flush bits, gang semaphores)
into executable PM4 streams for different queue families and GPU generations.

### Risks / complexity hotspots
- Heavy generation-specific branching (`GFX6`…`GFX12`) increases regression risk.
- Dirty-bit correctness is critical; missing or extra dirties can cause stale state or performance loss.
- Compression metadata coherence (DCC/HTILE/HiZ/TC-compat) is fragile and guarded by workarounds/conditional packets.
- Gang sync logic (leader/follower semaphores + stage masks) is subtle; stage-mask mistakes can deadlock or race.
- Sample location and VRS interactions have many edge conditions (sample shading, per-primitive/per-vertex rates, attachment presence).
- Upload-buffer growth and lifetime management must stay error-safe across reset/destroy paths.

### Study notes
- Read this file as layered flows:
  1. dynamic state setters + `radv_bind_dynamic_state`
  2. cmd buffer lifecycle/upload allocator
  3. gang synchronization
  4. shader/pipeline emission
  5. raster/depth/framebuffer emission
  6. descriptor/push constant flush
- Track `cmd_buffer->state.dirty` vs `dirty_dynamic` consumers in later chunks.
- Keep a side map of per-generation register paths (especially framebuffer + shader stage regs).
- This chunk ends mid-function (`radv_upload_push_constants`), so push-constant flush completion and later draw/dispatch paths are in subsequent chunks.
