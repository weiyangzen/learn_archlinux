# Research: sources/graphics/mesa/src/gallium/drivers/radeonsi/si_sdma_copy_image.c

Source group: `group-021119-f1017952689f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/drivers/radeonsi/si_pipe.h`

**Purpose**
- Core internal interface/header for radeonsi. It defines driver-wide constants, feature/debug flags, primary state/resource structs (`si_screen`, `si_context`, `si_texture`, `si_resource`), and many cross-module function declarations.
- Serves as the central contract between most `.c` units in the driver.

**Important symbols/configuration**
- Barrier/event flags: `SI_BARRIER_*`, `SI_BARRIER_EVENT_*`, `si_set_barrier_flags`, `si_emit_barrier_direct`.
- Debug/config flags: `DBG_*`, `DBG(name)`, options block via `si_debug_options.h`.
- Resource flags: `SI_RESOURCE_FLAG_*`, bind masks `SI_BIND_*`.
- Major state holders:
  - `si_screen`: process/screen-global capabilities, shader caches, compilers, aux contexts, perf/query infra.
  - `si_context`: per-context command submission/state tracking, shaders, descriptors, barriers, queries, stats.
  - `si_texture`/`si_resource`: BO layout, metadata (DCC/HTILE/CMASK), coherency/dirtiness tracking.
- Inline policy helpers affecting behavior/perf:
  - Shader selection (`si_get_vs_inline`, `si_get_api_vs_inline`),
  - Metadata/coherency (`si_make_CB_shader_coherent`, `si_make_DB_shader_coherent`, `vi_dcc_enabled`, `si_htile_enabled`),
  - Draw/rasterization state (`si_set_rasterized_prim`, NGG SGPR state helpers),
  - Global invalidation reaction (`si_check_dirty_buffers_textures`).

**Dependencies**
- Heavy dependence on Gallium (`pipe_*`, `threaded_context`), AMD common (`ac_*`), winsys (`radeon_winsys`), and utility layers (`u_*`, trace/log/perf).
- Declares entry points implemented across many modules (`si_query.c`, `si_buffer.c`, `si_texture.c`, etc.).

**Integration role**
- Defines the ABI-like in-tree interface for radeonsi modules.
- Centralizes state atom dirtiness model and command submission conventions, which downstream files rely on for correctness and ordering.

**Risks**
- High coupling: changes here can ripple across most of the driver.
- Many implicit invariants (atom dirty bits, barrier semantics, metadata state bits); small mistakes can cause subtle cache coherency/render corruption bugs.
- Inline helpers encode HW-generation-specific logic; regressions can be generation-specific and hard to detect.

**Study notes**
- Read this together with `si_state.h`, `si_shader.h`, and atom emit code to understand lifetime and emission flow.
- Build a map of `dirty_atoms` transitions and barrier flag producers/consumers first; most correctness issues route through those paths.

---

## `sources/graphics/mesa/src/gallium/drivers/radeonsi/si_pm4.c`

**Purpose**
- Implements PM4 state object lifecycle and emission utilities for command streams.

**Important symbols/configuration**
- `si_pm4_clear_state`: initializes `ac_pm4_state` with SQTT-aware debug mode and queue type.
- `si_pm4_free_state`: frees PM4 state and synchronizes `queued/emitted` arrays plus dirty bit cleanup.
- `si_pm4_emit_state`: emits queued PM4 packet array into `gfx_cs`.
- `si_pm4_emit_shader`: emits shader PM4 + adds shader BO to buffer list + optional atom callback.
- `si_pm4_reset_emitted`: invalidates emitted cache and marks all queued states dirty.
- `si_pm4_create_sized` / `si_pm4_clone`: variable-size allocation and cloning.

**Dependencies**
- `si_pm4.h`, `si_pipe.h`, `si_build_pm4.h`, `ac_pm4` helpers, Radeon CS macros.

**Integration role**
- Bridge between higher-level state tracking (`queued/emitted/dirty`) and raw PM4 packet submission.
- Critical for ensuring changed state is re-emitted and shader binaries are resident in BO lists.

**Risks**
- `idx` synchronization errors can desync dirty tracking vs real emitted state.
- Shader emission path depends on correct cast/layout assumptions (`si_pm4_state` used as shader state).
- Variable-size struct copy/allocation correctness is essential.

**Study notes**
- Trace a state change from `si_mark_atom_dirty` to `si_emit_all_states` to `si_pm4_emit_state`.
- Verify queue separation assumptions (`is_compute_queue`) against compute/gfx command paths.

---

## `sources/graphics/mesa/src/gallium/drivers/radeonsi/si_pm4.h`

**Purpose**
- PM4 interface declarations and minimal type definitions used across radeonsi.

**Important symbols/configuration**
- `struct si_atom`: generic emit callback interface.
- `struct si_pm4_state`: wraps `ac_pm4_state` and optional shader atom callback.
- Public helpers: clear/free/emit/reset/create/clone APIs.

**Dependencies**
- `ac_pm4.h`; forward-declared `si_screen`/`si_context`.

**Integration role**
- Defines the common PM4 state abstraction consumed by state setup code and emission code.
- Keeps PM4 manipulation centralized around `ac_pm4_state`.

**Risks**
- Minimal type safety (generic callbacks, shared state arrays) means misuse can compile but fail at runtime.
- Assumes consistent ownership/lifetime discipline by callers.

**Study notes**
- Pair with `si_pm4.c` and `ac_pm4` internals for packet-building model.
- Identify where non-PM4 atoms vs PM4 atoms diverge in emission.

---

## `sources/graphics/mesa/src/gallium/drivers/radeonsi/si_public.h`

**Purpose**
- External-facing minimal public API for creating/probing radeonsi screen functionality.

**Important symbols/configuration**
- `radeonsi_screen_create(int fd, const struct pipe_screen_config *config)`
- `si_virtgpu_probe_nctx(int fd, const struct virgl_renderer_capset_drm *caps)`

**Dependencies**
- Gallium screen types and virgl DRM capset type (forward declarations only).

**Integration role**
- Entry point boundary between loader/frontends and radeonsi internals.

**Risks**
- Very thin API surface; compatibility expectations are high despite minimal declarations.
- Probe/create behavior depends on unseen internals and kernel/userspace capability matching.

**Study notes**
- Follow implementations in creation/init paths (`si_pipe.c` and related winsys setup) to understand failure modes.

---

## `sources/graphics/mesa/src/gallium/drivers/radeonsi/si_query.c`

**Purpose**
- Implements software and hardware query handling, including begin/end/get result, predication, query buffer management, and driver query metadata exposure.

**Important symbols/configuration**
- SW query path:
  - `si_query_sw_begin/end/get_result`, `winsys_id_from_type`.
  - Tracks counters from context stats, winsys telemetry, thread busy %, GPU load counters.
- HW query path:
  - `si_query_hw_create/begin/end/get_result/get_result_resource`.
  - Emission helpers: `si_query_hw_do_emit_start/stop`, streamout events, pipeline stats sampling.
  - Buffer lifecycle: `si_query_buffer_alloc/reset/destroy`, optional prepare-clear.
- Predication/render condition:
  - `si_emit_query_predication`, `si_render_condition`.
  - Includes GFX8/9 firmware workaround via compute result buffer.
- Pipeline-stat specifics:
  - Dynamic result layout (`si_query_pipestats_num_results`, DW offset helpers).
  - NGG/GS emulation handling with `SI_QUERY_EMULATE_GS_COUNTERS`.
  - Task-shader query companion path (`si_need_emit_task_shader_query`, `si_emit_task_shader_query_state`).
- Driver query enumeration:
  - `si_driver_query_list`, `si_get_driver_query_info/group_info`, perfcounter integration.

**Dependencies**
- `si_query.h`, `si_pipe.h`, `si_build_pm4.h`, CP helpers, upload/suballoc utilities, winsys query interfaces.
- Uses many context/screen counters defined in `si_context`/`si_screen`.

**Integration role**
- Connects Gallium query API to both hardware packet flow and software/winsys telemetry.
- Influences draw control path via conditional rendering (`SET_PREDICATION`).
- Interacts with barriers, shader-based internal compute reductions, and active-query suspend/resume around CS boundaries.

**Risks**
- Query result memory layouts are tightly coupled with packet formats and compute reduction shaders; drift causes silent wrong results.
- Predication workaround paths are generation/firmware dependent; fragile across firmware changes.
- Multi-buffer accumulation and non-blocking map behavior can cause subtle correctness/latency tradeoffs.
- Division-based derived metrics (busy percentages, BO-list average) require valid time/count deltas.

**Study notes**
- Validate each query type’s `(start,end,fence)` offsets end-to-end.
- Study suspend/resume interactions with CS flush paths and `num_cs_dw_queries_suspend`.
- Compare gfx11 shader-based streamout query path (`gfx11_sh_query_*`) with legacy HW query path.

---

## `sources/graphics/mesa/src/gallium/drivers/radeonsi/si_query.h`

**Purpose**
- Query subsystem declarations, enums, core structs, flags, and helper APIs.

**Important symbols/configuration**
- Driver-specific query enum range `SI_QUERY_*` and group enum (`SI_QUERY_GROUP_GPIN`).
- Core polymorphism:
  - `struct si_query_ops`
  - `struct si_query` (base threaded query + ops + active-list hooks)
- HW query structures:
  - `struct si_query_buffer` (linked chain for rollover)
  - `struct si_query_hw` (flags/result size/stream or index/workaround storage)
  - Flags: `SI_QUERY_HW_FLAG_NO_START`, `SI_QUERY_HW_FLAG_BEGIN_RESUMES`, `SI_QUERY_EMULATE_GS_COUNTERS`.
- GFX11 shader-query buffer layout:
  - `gfx11_sh_query_buffer_mem` defines strict memory contract used by shaders and predication.
- Perfcounter linkage structs and query-state save struct (`si_qbo_state`).

**Dependencies**
- Gallium threaded context/query types, `ac_perfcounter`, forward decls for radeonsi types.

**Integration role**
- Shared contract between query implementation (`si_query.c`), gfx11 shader-query implementation, and query-result compute shaders.

**Risks**
- Enum ordering and IDs are externally consumed by tooling paths; changes can break compatibility.
- `gfx11_sh_query_buffer_mem` layout drift can break both shaders and CP predication assumptions.

**Study notes**
- Keep this header synchronized with shader code and any QBO/result-CS logic.
- Track which flags imply begin/reset semantics to avoid double-counting or stale accumulations.

---

## `sources/graphics/mesa/src/gallium/drivers/radeonsi/si_sdma_copy_image.c`

**Purpose**
- Implements SDMA-based image copy fast paths for supported generations and layouts (linear/tiled combinations), mainly for efficient transfer operations (notably DRI_PRIME use-cases).

**Important symbols/configuration**
- Admission checks: `si_prepare_for_sdma_copy` (same BPE, no MSAA, no mip chains).
- Generation-specific copy engines:
  - `cik_sdma_copy_texture` for GFX7/8 legacy surf/tile modes.
  - `si_sdma_v4_v5_copy_texture` for GFX9+ (including GFX12 constraints).
- Handles:
  - Linear->linear copies via `ac_emit_sdma_copy_linear` / subwindow copy.
  - Linear<->tiled sub-window copies via `ac_emit_sdma_copy_tiled_sub_window`.
  - DCC conditions (disabled on dst currently; src decompression pre-GFX10).
  - Secure/TMZ submission toggling and SDMA CS init/flush flow in `si_sdma_copy_image`.

**Dependencies**
- `si_pipe.h`, gfx helpers (`si_gfx.h`), SDMA packet builder (`ac_cmdbuf_sdma.h`), winsys CS APIs.

**Integration role**
- Optional acceleration path invoked when copy constraints match; otherwise caller falls back to graphics/compute copies.
- Integrates with global synchronization by forcing gfx CS flush before SDMA submission and maintaining BO lists/priorities.

**Risks**
- Many hardware bitfield/size/alignment constraints; edge-case rejection is necessary and easy to regress.
- Legacy tiled path includes explicit OOB safety logic; errors here can cause VM faults.
- DCC/metadata handling is generation sensitive; wrong enable/disable decisions risk corruption.
- Secure BO mode mismatches require submission-mode toggle correctness.

**Study notes**
- Map all early `false` returns to fallback behavior to assess coverage/perf impact.
- Verify per-generation constraints against `ac_emit_sdma_*` packet field limits.
- Pay close attention to DCC and secure/TMZ interactions when extending support.

