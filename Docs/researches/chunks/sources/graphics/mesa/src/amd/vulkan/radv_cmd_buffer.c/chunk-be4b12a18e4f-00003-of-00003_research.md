## Chunk Notes: `sources/graphics/mesa/src/amd/vulkan/radv_cmd_buffer.c` (bytes `524288-683954`)

### Purpose (this chunk)
This segment is the command-buffer execution core for RADV Vulkan on AMD GPUs: it validates dirty dynamic state, emits graphics/compute/RT PM4 packets, handles draw/dispatch entrypoints (direct/indirect/count/mesh/task), manages barriers/events/predication, and performs metadata/layout transition work (DCC/CMASK/FMASK/HTILE/HiZ). It is where high-level Vulkan commands become queue-specific packet streams.

### Important symbols and configuration paths
- Draw state pipeline:
  - `radv_validate_dynamic_states()`: maps changed Vulkan dynamic state bits to RADV dirty flags.
  - `radv_emit_all_graphics_states()`: ordered emission of dirty blocks (pipeline, shaders, viewport/scissor, depth/stencil, MSAA, etc.) plus GFX9 late-scissor workaround.
  - `radv_before_draw()` / `radv_after_draw()`: pre-draw checks, shader bind, descriptor upload, flush/prefetch scheduling, SQTT markers.
  - Task/mesh variant: `radv_before_taskmesh_draw()` with gang/ACE synchronization and task semaphore handling.
- Shader binding:
  - `radv_bind_graphics_shaders()`: selects stage variants (LS/ES paths, GS merged/NGG handling), computes push constant/descriptors requirements.
  - `radv_bind_compute_shader()` and `radv_CmdBindShadersEXT()`: shader-object path, resets pipeline state, marks descriptors dirty.
- Compute/RT dispatch:
  - `radv_before_dispatch()` / `radv_after_dispatch()`, `radv_emit_dispatch_packets()`.
  - RT-specific: `radv_before_trace_rays()`, `radv_emit_rt_stack_size()`, `radv_trace_rays()`.
  - Dispatch modes include direct, indirect, unaligned threadgroup paths, and hardware bug workarounds.
- DGC (device generated commands):
  - `radv_CmdExecuteGeneratedCommandsEXT()`, `radv_dgc_execute_ib()`: preprocess + chain prebuilt IBs, predication handling, graphics/compute/RT branching.
- Barriers/events/predication:
  - `radv_barrier()`: aggregates dep infos, computes src/dst flush bits/stage masks, performs image transitions and queue-family-sensitive behavior.
  - `radv_emit_cache_flush()`: central cache/partial flush emission.
  - Event ops: `write_event()`, `radv_CmdSetEvent2`, `radv_CmdWaitEvents2`.
  - Conditional rendering: `radv_begin_conditional_rendering()`/`radv_end_conditional_rendering()` with 32-bit predicate emulation on hardware needing 64-bit.
- Image transition/metadata init:
  - Depth: `radv_initialize_htile()`, `radv_initialize_hiz()`, `radv_handle_depth_image_transition()`.
  - Color: `radv_init_*` for CMASK/FMASK/DCC, `radv_handle_color_image_transition()`, DCC retile logic.
- Streamout/transform feedback:
  - Binding, begin/end, counter load/store per generation (`GFX<11`, `GFX11`, `GFX12` split).
  - `radv_emit_strmout_buffer()` supports `CmdDrawIndirectByteCount*`.
- Descriptor buffer/heap extensions:
  - `radv_CmdBindDescriptorBuffersEXT`, `radv_CmdSetDescriptorBufferOffsets2EXT`,
  - `radv_CmdBindSamplerHeapEXT`, `radv_CmdBindResourceHeapEXT`, `radv_CmdPushDataEXT`.

### Dependencies and cross-module coupling
- Heavy reliance on:
  - RADV state structs (`radv_cmd_buffer`, `radv_cmd_state`, descriptor/push-constant substate).
  - Low-level packet helpers (`radeon_*`, `ac_emit_*`, gfx11/gfx12 optimized register emitters).
  - Hardware info gates (`pdev->info.*`) for generation-specific behavior/bugs.
  - Metadata and barrier helpers (`radv_src_access_flush`, `radv_dst_access_flush`, `radv_*_decompress`, `radv_meta_begin/end`).
- Vulkan extension integration spans EXT/KHR/AMD/NV commands with compatibility wrappers (`*2KHR`, `*2EXT` variants).

### Integration role
This chunk is the execution bridge between API recording and GPU submission semantics:
- Ensures ordering/visibility (flush bits, barriers, predication, CP DMA waits).
- Keeps command stream optimal (state batching, prefetch timing, late scissor workaround, conditional packet forms).
- Encodes architecture-specific policy in one place (GFX6–GFX12 behavior, MEC/ACE differences, known hw/firmware bugs).

### Risks and fragility points
- Dirty-bit correctness risk: missing/over-eager invalidation can cause rendering corruption or perf loss.
- Generation-specific branches are dense; regressions likely when adding new gfx levels/features.
- Barrier/image transition logic is subtle (layout + queue-family + metadata state). Easy source of hidden hazards.
- Predication and DGC paths have multiple emulations/workarounds; synchronization bugs can be intermittent.
- Streamout/mesh/task and gang-queue coordination increases race/sync complexity.

### Study notes
- Trace three lifecycles separately:
  1. Graphics draw (`CmdDraw*` -> `before_draw` -> state emit -> packets -> `after_draw`).
  2. Compute/RT dispatch (`before_*dispatch` -> descriptors/constants -> dispatch packet generation).
  3. Barrier/transition (`radv_barrier` -> per-image transition handlers).
- Build a map of `RADV_DYNAMIC_*` to `RADV_CMD_DIRTY_*`; this explains most downstream emissions.
- Keep a per-generation matrix (`GFX<9`, `9-11`, `12`) while reading; many conditions are architecture contracts or bug workarounds.
