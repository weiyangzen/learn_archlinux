# Research: sources/graphics/mesa/src/gallium/drivers/v3d/v3d_query_pipe.c

Source group: `group-021152-41a73f2deca8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [v3d_query_pipe.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/v3d/v3d_query_pipe.c)
- **Purpose:** Implements Gallium query lifecycle for V3D: creation, begin/end, result retrieval, and destruction for occlusion, primitive counters, timestamps, and disjoint timestamp.
- **Important symbols/config:** `struct v3d_query_pipe` (`type`, `bo`, `start/end/result`, `time_result`, `sync[2]`), `pipe_query_funcs`, `v3d_submit_timestamp_query`, `v3d_update_primitive_counters`, `V3D_DIRTY_OQ`.
- **Dependencies:** BO management (`v3d_bo_alloc/map/wait/unreference`), job flushing (`v3d_flush`, `v3d_flush_jobs_using_bo`), DRM syncobj APIs (`drmSyncobjCreate/Destroy/Wait`), Gallium query enums/results.
- **Integration role:** Bridges Gallium query API to V3D job model and command-stream state; toggles occlusion query BO in render state and computes software-side primitive/timing results where hardware behavior needs orchestration.
- **Risks:** Occlusion BO lifetime is per begin/get-result (not per query object) and marked FIXME; multi-core occlusion accumulation is TODO (“sum per-core values”); sync/wait behavior is assertion-heavy and assumes expected completion ordering.
- **Study notes:** Timestamp and time-elapsed differ: timestamp only uses `EndQuery`; time elapsed writes two timestamps and subtracts.

### [v3d_resource.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/v3d/v3d_resource.c)
- **Purpose:** Core resource implementation: allocation/import/export, layout/tiling per mip level, CPU map/unmap, transfer helpers, subdata paths, and resource sharing/modifier handling.
- **Important symbols/config:** `v3d_setup_slices`, `v3d_get_ub_pad`, `v3d_get_dimension_mpad`, `v3d_resource_bo_alloc`, `v3d_map_usage_prep`, `v3d_flush_resource`, tiling modes (`RASTER/LT/UBLINEAR/UIF_*`), modifiers (`LINEAR/UIF/SAND128`).
- **Dependencies:** Gallium transfer helper (`u_transfer_helper_*`), format utilities, renderonly scanout interop, BO manager, blit path (`v3d_blit`), DRM fourcc modifiers.
- **Integration role:** Defines memory layout contract used by texturing/rendering/TFU paths; enforces hazard handling before CPU mappings; exposes handles/modifiers for cross-device sharing.
- **Risks:** Map flags `DONTBLOCK/PERSISTENT/COHERENT` are explicitly unhandled; imported tiled resources require exact expected stride; several paths rely on alignment/padding invariants that are easy to regress.
- **Study notes:** Key correctness detail is flush-before-BO-replacement on discard-whole-resource to avoid late RCL store corruption.

### [v3d_resource.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/v3d/v3d_resource.h)
- **Purpose:** Declares V3D resource/transfer structs and public resource helpers used across driver modules.
- **Important symbols/config:** `struct v3d_resource` fields (`bo`, `slices`, `cube_map_stride`, `tiled`, `writes`, `initialized_buffers`, `serial_id`, `separate_stencil`), `struct v3d_resource_slice`, inline cast helpers.
- **Dependencies:** `v3d_screen.h`, Gallium `pipe_resource`/`u_transfer`, V3D tiling enums.
- **Integration role:** Shared state carrier for sync decisions, layout addressing (`v3d_layer_offset`), and state invalidation/rebinding logic.
- **Risks:** Multiple write-tracking booleans/counters (`compute_written`, `graphics_written`, `writes`) must remain coherent across draw/compute/map paths.

### [v3d_screen.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/v3d/v3d_screen.c)
- **Purpose:** Screen/device bring-up and capability reporting: feature probing, caps/shader options, format support, modifier exposure, and screen teardown.
- **Important symbols/config:** `v3d_screen_create/destroy`, `v3d_init_screen_caps`, `v3d_init_shader_caps`, `v3d_init_compute_caps`, `v3d_screen_is_format_supported`, `v3d_available_modifiers`.
- **Dependencies:** DRM ioctl feature queries (`DRM_IOCTL_V3D_GET_PARAM`), compiler init, perf counters, transfer helper, optional disk cache/simulator.
- **Integration role:** Global policy layer that gates what Gallium/GL sees as supported and wires all per-screen function tables.
- **Risks:** Large manual format whitelist logic is maintenance-heavy; capability toggles depend on multiple kernel feature bits (`has_cpu_queue`, `has_multisync`, `has_cache_flush`) and can silently alter API behavior.
- **Study notes:** Query timestamp/time elapsed support is conditional on both CPU queue and multisync, matching query implementation requirements.

### [v3d_screen.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/v3d/v3d_screen.h)
- **Purpose:** Defines `v3d_screen` structure and hardware constants shared across V3D driver modules.
- **Important symbols/config:** UIF/page-cache constants (`V3D_UIFCFG_*`, `V3D_PAGE_CACHE_SIZE`, `V3D_UIFBLOCK_*`), feature booleans (`has_csd`, `has_cache_flush`, `has_cpu_queue`, `has_multisync`), BO cache bookkeeping.
- **Dependencies:** pipe screen interfaces, renderonly, disk cache, perf counters, threading/slab/list utils.
- **Integration role:** Central state hub for device capabilities, compiler/perf subsystems, BO caches, and fd ownership.
- **Risks:** Feature booleans are widely consumed; inconsistent initialization/interpretation would cascade into caps/state/setup bugs.

### [v3d_uniforms.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/v3d/v3d_uniforms.c)
- **Purpose:** Serializes compiler-requested `QUNIFORM_*` entries into GPU uniform streams, including relocations for TMU/UBO/SSBO/image/state data.
- **Important symbols/config:** `v3d_write_uniforms`, `write_tmu_p0/p1`, `write_image_tmu_p0`, `get_texture_size`, `get_image_size`, `v3d_set_shader_uniform_dirty_flags`.
- **Dependencies:** Compiled shader metadata (`uniforms.contents/data`), CL builder/reloc helpers, uploader for user-backed UBOs, context state objects.
- **Integration role:** Runtime link between compiled shader expectations and current draw/dispatch state; also computes per-shader dirty-bit dependencies used by draw emission.
- **Risks:** Relies on strict compiler/driver agreement for `QUNIFORM_*` encoding; null/missing resource assumptions are assertion-based in some TMU paths.
- **Study notes:** Extra uniform slot allocation is a deliberate MMU safety workaround for hardware prefetch at stream tail.

### [v3dx_context.h](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/v3d/v3dx_context.h)
- **Purpose:** Versioned prototype surface for per-hardware-generation implementations (`v3dX(...)`) used by context/draw/state code.
- **Important symbols/config:** Prototypes for binning/state emit/draw init/TFU/format desc/perfcnt batch query creation.
- **Dependencies:** Macro-based versioning (`v3dX`), shared context/job/format types.
- **Integration role:** Compile-time ABI contract between generic driver code and V3D-version-specific backends.
- **Risks:** Prototype drift across versions can produce subtle runtime mismatch if packet/layout semantics diverge.

### [v3dx_draw.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/v3d/v3dx_draw.c)
- **Purpose:** Main draw/clear/compute submission path: hazard flushing, shader-state emission, primitive submission packets, transform feedback synchronization, and CSD dispatch.
- **Important symbols/config:** `v3d_draw_vbo`, `v3d_launch_grid`, `v3d_start_draw`, `v3d_emit_gl_shader_state`, `v3d_update_job_ez`, `v3d_tlb_clear`, `v3d_predraw_check_stage_inputs/outputs`.
- **Dependencies:** Resource sync helpers, uniform writer, shader compile/update paths, CL packet emitters, DRM CSD submit ioctl, streamout/query bookkeeping.
- **Integration role:** Execution orchestrator linking pipeline state, resource tracking, command list construction, and kernel submission for both graphics and compute.
- **Risks:** High complexity around ordering/hazards (TF waits, syncobj chaining, EZ state transitions); workaround-heavy hardware behavior paths; compute shared-memory sizing can be large (`shared_size * num_wgs`).
- **Study notes:** Good tracing path for correctness bugs is: predraw flush checks -> dirty-state emit -> shader-state record -> draw packet emit -> job load/store decisions.

### [v3dx_emit.c](/home/sansha/Github/learn_archlinux/sources/graphics/mesa/src/gallium/drivers/v3d/v3dx_emit.c)
- **Purpose:** Emits per-draw BCL state packets from dirty flags: clip/scissor, raster/depth/stencil, blend, varying flags, transform feedback specs/buffers, OQ, sample state.
- **Important symbols/config:** `v3dX(emit_state)`, blend factor mapping (`v3d_factor`), color mask translation, varying-flag emit helpers, TF packet setup, `CFG_BITS`.
- **Dependencies:** Context dirty bits, compiled FS metadata (varying flags), job framebuffer/scissor state, packet pack headers.
- **Integration role:** State realization layer between abstract Gallium state and concrete hardware packets consumed by draw path.
- **Risks:** Missing/incorrect dirty-bit propagation can leave stale hardware state; per-version conditionals (4.2 vs 7.1+) and hardware workarounds increase regression surface.
- **Study notes:** OQ integration is lightweight here (`OCCLUSION_QUERY_COUNTER` address emit) and depends on query module toggling `V3D_DIRTY_OQ` at begin/end.

