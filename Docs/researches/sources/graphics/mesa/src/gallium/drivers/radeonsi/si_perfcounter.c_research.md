# Research: sources/graphics/mesa/src/gallium/drivers/radeonsi/si_perfcounter.c

Source group: `group-021118-98b7fd1d7e0b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/drivers/radeonsi/si_descriptors.c`
- **Purpose:** Central descriptor manager for radeonsi: CPU-side descriptor arrays, GPU uploads, shader user-data pointer emission, and rebinding after buffer invalidation.
- **Important symbols/config:** `si_descriptors`, `si_samplers`, `si_images`; dirty flags (`descriptors_dirty`, `shader_pointers_dirty`, bindless dirty flags); active-slot controls (`first_active_slot`, `num_active_slots`, `slot_index_to_bind_directly`); heavy `gfx_level` branching (GFX6..GFX12 behavior changes).
- **Dependencies:** `ac_descriptors.h` and `ac_*` descriptor builders, winsys BO list APIs, uploader (`u_upload_mgr`), Gallium resource/view APIs, PM4 emit helpers from `si_build_pm4.h`.
- **Integration role:** Binds all sampler/image/const/shader/internal resources; installs many `pipe_context` callbacks (`set_sampler_views`, `set_shader_images`, `set_constant_buffer`, shader buffers, bindless handle ops); drives `gfx_shader_pointers` atom emissions.
- **Risks:** Ordering-sensitive dirty-mask updates, descriptor upload vs pointer emission races, decompression/DCC state transitions, bindless in-place updates requiring barriers, many gfx-generation special cases.
- **Study notes:** Trace one path end-to-end: bind call -> descriptor list mutation -> `descriptors_dirty` -> upload (`si_upload_descriptors`) -> pointer packet emission; then compare with rebind path (`si_rebind_buffer`) and bindless resident path.

### `sources/graphics/mesa/src/gallium/drivers/radeonsi/si_fence.c`
- **Purpose:** Fence/semaphore lifecycle, flush orchestration, wait/signal/import/export, and fine-grained fence writes.
- **Important symbols/config:** `si_fence`, `si_fine_fence`; `si_cp_release_mem`, `si_fence_finish`, `si_flush_all_queues`; deferred-fence tracking via `gfx_unflushed`; flush flags (`PIPE_FLUSH_DEFERRED`, TOP/BOTTOM-of-pipe).
- **Dependencies:** winsys fence/syncobj/sync_file APIs, threaded-context batch token (`tc_unflushed_batch_token`), `util_queue_fence`, `libsync`.
- **Integration role:** Hooks screen/context fence functions (`fence_finish/reference/get_fd`, server sync/signal, flush callback).
- **Risks:** Subtle timeout/deferred semantics, same-context auto-flush rules, fine-fence map/read reliability under hangs, mixed async/sync flag combinations.
- **Study notes:** Follow fence states: created -> possibly deferred -> `ready` signaled -> GPU fence wait/fine-fence fallback -> optional FD export.

### `sources/graphics/mesa/src/gallium/drivers/radeonsi/si_get.c`
- **Purpose:** Implements screen “get”/identity/capability/memory/timestamp reporting.
- **Important symbols/config:** renderer string builder (`si_init_renderer_string`), UUID getters, `si_query_memory_info`, `si_init_screen_caps`.
- **Dependencies:** `radeon_winsys::query_value/get_fd/va_range`, `ac_*_uuid`, `u_init_pipe_screen_caps`, uname/DRM headers.
- **Integration role:** Populates `pipe_screen` callbacks and caps consumed by GL/VK frontends and tooling.
- **Risks:** Reported memory is process-centric (intentional) not global TTM truth; capability branches depend on correct kernel/winsys feature flags.
- **Study notes:** Cross-check which caps are raw hw facts vs policy adjustments (`virtio dmabuf fixup`, timeline semaphore difference).

### `sources/graphics/mesa/src/gallium/drivers/radeonsi/si_gfx_cs.c`
- **Purpose:** Graphics command-stream lifecycle: begin-new-CS state bootstrap, flush submission path, debug/trace plumbing, TMZ secure-transition preamble.
- **Important symbols/config:** `si_flush_gfx_cs`, `si_begin_new_gfx_cs`, `si_trace_emit`, draw wrapper install (`si_install_draw_wrapper`), shader-debug log helpers.
- **Dependencies:** barrier/PM4 helpers, query suspend/resume, winsys `cs_flush`, u_trace/perfetto hooks, descriptor BO-list refresh (`si_add_all_descriptors_to_bo_list`).
- **Integration role:** Core submission boundary for all gfx work; reinitializes dirty atoms and descriptor pointer emission after each flush.
- **Risks:** Flush no-op detection vs required waits, secure/non-secure queue transitions, state re-dirty completeness, debug-path side effects.
- **Study notes:** Read alongside `si_descriptors.c` and `si_fence.c` to map when descriptor uploads happen relative to IB boundaries.

### `sources/graphics/mesa/src/gallium/drivers/radeonsi/si_gpu_load.c`
- **Purpose:** Software GPU-load sampler using periodic MMIO polling and busy/idle counters.
- **Important symbols/config:** `SAMPLES_PER_SEC=10000`; register decoders for `GRBM_STATUS`, `SRBM_STATUS2`, `CP_STAT`; `si_begin_counter`/`si_end_counter`.
- **Dependencies:** winsys register read API, atomics, thread/time utilities.
- **Integration role:** Backend for driver query types like `SI_QUERY_GPU_LOAD` and per-block busy percentages.
- **Risks:** Sampling quantization at very high FPS, polling overhead, counter freshness when queried faster than sample period.
- **Study notes:** Understand `busy_index_from_type` mapping and fallback path when delta samples are zero.

### `sources/graphics/mesa/src/gallium/drivers/radeonsi/si_perfcounter.c`
- **Purpose:** Hardware performance-counter query engine (batch queries) plus SPM setup helpers.
- **Important symbols/config:** `si_query_pc`, `si_query_group`, `si_query_counter`; emit sequence (`select/start/stop/read`); env toggles `RADEON_PC_SEPARATE_SE`, `RADEON_PC_SEPARATE_INSTANCE`.
- **Dependencies:** `ac_perfcounter`, `ac_cmdbuf_cp`, query-buffer infrastructure (`si_query_buffer_*`), PM4 emit helpers.
- **Integration role:** Implements `pipe_query` ops for perf counters; provides screen-level perfcounter/group enumeration; initializes perfcounter metadata.
- **Risks:** Group/shader compatibility constraints, large suspend CS dword accounting complexity, allocation failures, correctness depends on strict start/stop/read ordering.
- **Study notes:** Start from `si_create_batch_query` (query type -> block/group/selector mapping), then inspect resume/suspend emission and result accumulation.

### `sources/graphics/mesa/src/gallium/drivers/radeonsi/si_perfetto.cpp`
- **Purpose:** Perfetto data-source implementation for GPU render-stage and submit tracing.
- **Important symbols/config:** `SIRenderpassDataSource`, `si_ds_begin_*`/`si_ds_end_*` callbacks, `sync_timestamp`, `send_descriptors`, `si_ds_end_submit`; stage model `QUEUE/COMPUTE/DRAW`.
- **Dependencies:** Perfetto C++ APIs, Mesa u_trace/perfetto bridge, tracepoint payload helpers.
- **Integration role:** Converts GPU timestamped u_trace events into Perfetto packets with context/queue/stage IDs and submission IDs.
- **Risks:** Events are dropped until clock sync exists; nesting depth capped by `start_ns[5]`; IID generator is global mutable state.
- **Study notes:** Focus on incremental-state reset path (`was_cleared`) and how stage IID differs for app debug markers vs driver events.

### `sources/graphics/mesa/src/gallium/drivers/radeonsi/si_perfetto.h`
- **Purpose:** Public interface/types for radeonsi Perfetto tracing integration.
- **Important symbols/config:** `amd_ds_api`, `si_ds_queue_stage`, `si_ds_device`, `si_ds_queue`, `si_ds_flush_data`; `HAVE_PERFETTO` stubbed vs real submit APIs.
- **Dependencies:** `u_trace` context, AMD GPU info structure, C/C++ linkage guards.
- **Integration role:** Shared contract used by command submission and tracepoint callback code.
- **Risks:** Callers must initialize/finalize trace contexts correctly; queue/stage bookkeeping consistency is required for valid traces.
- **Study notes:** Treat this as the schema; implementation behavior lives mainly in `si_perfetto.cpp`.

### `sources/graphics/mesa/src/gallium/drivers/radeonsi/si_pipe.c`
- **Purpose:** Driver entry/bootstrap: screen creation/destruction, context creation policy, debug option plumbing, winsys selection.
- **Important symbols/config:** `radeonsi_debug_options`, `si_pipe_create_context`, `radeonsi_screen_create_impl`, `radeonsi_screen_create`; env/config options (`R600_DEBUG`, `AMD_DEBUG`, DRI `radeonsi_*` options).
- **Dependencies:** winsys backends (`radeon_drm`, `amdgpu`, virtio path), threaded-context, LLVM init ordering, screen init modules (`si_init_screen_*`, `si_init_gfx_screen`).
- **Integration role:** Top-level glue that wires all subsystems (caps, fence, textures, MM, tracing, tests) into `pipe_screen` and contexts.
- **Risks:** Backend/version-path branching complexity, feature gating (TMZ/support checks), threaded-context enable/disable changing behavior/perf.
- **Study notes:** Follow init order carefully; many later subsystems assume screen callbacks/caps/debug flags are already set.

