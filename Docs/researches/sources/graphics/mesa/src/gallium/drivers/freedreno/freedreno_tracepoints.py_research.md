# Research: sources/graphics/mesa/src/gallium/drivers/freedreno/freedreno_tracepoints.py

Source group: `group-021037-a73341493f8a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/freedreno_query_hw.c`
- **Purpose:** Core hardware-query runtime: start/stop sampling, per-batch sample caching, result accumulation across tiled rendering.
- **Important symbols/config:** `fd_hw_sample_period`, `get_sample()`, `resume_query()/pause_query()`, `fd_hw_query_prepare[_tile]()`, `fd_hw_query_update_batch()`, `fd_hw_query_enable()`.
- **Dependencies:** `fd_context`, `fd_batch`, `fd_resource` BO wait/map, provider vtable (`get_sample`, `accumulate_result`, optional `enable`).
- **Integration role:** Implements `fd_query_funcs` for HW queries and coordinates with batch lifecycle, GMEM tile setup, and provider registration from gen-specific backends.
- **Risks:** No-wait query still flushes writer for occlusion semantics; strict assumptions that start/end samples share same resource/tiles; query sampling tied to batch transitions and dirty-query updates.
- **Study notes:** Trace flow `begin -> (resume/pause via update_batch) -> prepare/prepare_tile -> get_query_result`; then inspect gen-specific providers (`a3xx/a4xx/a5xx/a6xx fd*_query.*`).

## `sources/graphics/mesa/src/gallium/drivers/freedreno/freedreno_query_hw.h`
- **Purpose:** Type contracts for HW query infrastructure and provider plugin interface.
- **Important symbols/config:** `struct fd_hw_sample_provider`, `struct fd_hw_sample`, `struct fd_hw_query`, `fd_hw_create_query()`, `fd_hw_query_register_provider()`.
- **Dependencies:** Gallium query types, `fd_context`, `fd_batch`, list/slab pools.
- **Integration role:** Shared ABI between common query core and generation-specific counter implementations.
- **Risks:** `fd_hw_sample_reference()` inline dereferences `*ptr`/`samp` directly; safe use relies on calling conventions and non-null expectations.
- **Study notes:** Read alongside `freedreno_query_hw.c` and gen-specific query providers to understand lifetime/refcount assumptions.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/freedreno_query_sw.c`
- **Purpose:** Software query backend for driver-maintained counters and derived rates.
- **Important symbols/config:** `read_counter()`, `is_time_rate_query()`, `is_draw_rate_query()`, `fd_sw_begin/end/get_query_result()`.
- **Dependencies:** `ctx->stats` fields, `os_time_get()`, Gallium query enums + Freedreno custom query enums.
- **Integration role:** Fallback/complement to HW queries for stats not sourced from GPU counters.
- **Risks:** Rate queries divide by `(end_time - begin_time)` without local zero-guard; correctness depends on begin/end sequencing.
- **Study notes:** Cross-check where `ctx->stats` increments happen (draw, batch, upload paths) to validate query meaning.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/freedreno_query_sw.h`
- **Purpose:** SW query object layout and constructor declaration.
- **Important symbols/config:** `struct fd_sw_query` with begin/end value/time snapshots.
- **Dependencies:** `freedreno_query.h` base query interface.
- **Integration role:** Minimal header bridging generic query framework and SW implementation.
- **Risks:** None beyond value/time semantics inherited from `.c`.
- **Study notes:** Keep as reference for memory layout when debugging query result formatting (`u64` vs `f`).

## `sources/graphics/mesa/src/gallium/drivers/freedreno/freedreno_resource.c`
- **Purpose:** Main resource subsystem: allocation/layout, BO replacement/shadowing, map/unmap sync strategy, sharing/import/export, memobj support.
- **Important symbols/config:** `realloc_bo()`, `fd_replace_buffer_storage()`, `fd_try_shadow_resource()`, `resource_transfer_map*()`, `fd_resource_create_with_modifiers()`, `fd_resource_from_handle()`, `fd_resource_screen_init()`.
- **Dependencies:** Batch cache (`fd_bc_*`), transfer helper, renderonly/KMS, DRM modifiers, layout helpers (`fdl_*`), query buffer resize path.
- **Integration role:** Central binding point for `pipe_screen`/`pipe_context` resource callbacks and synchronization policy.
- **Risks:** Shadow/swap path is complex (track swapping, batch resource set rewrites, query disable/restore); comments note potential cross-context race concerns; implicit-sync-disabled mode pushes correctness burden to callers.
- **Study notes:** Follow map path decision tree: tiled -> staging, discard/write busy -> shadow or staging, else wait/unsync direct map; then inspect `fd_resource_tracking` interactions.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/freedreno_resource.h`
- **Purpose:** Resource data model, tracking structs, and high-frequency inline helpers.
- **Important symbols/config:** `struct fd_resource`, `struct fd_resource_tracking`, `pending()`, `resource_busy()`, `fd_dirty_resource()` / `fd_dirty_shader_resource()`.
- **Dependencies:** Gallium threaded resource/transfer, batch tracking, layout library, mutex/range utilities.
- **Integration role:** Shared header used by draw/state/texture/query paths for synchronization and dirty propagation.
- **Risks:** Many correctness-critical inlines depend on accurate `track->batch_mask/write_batch` maintenance.
- **Study notes:** Understand `dirty` vs `dirty_resource` vs shader-specific dirty bits; this explains many re-emit behaviors after BO swaps.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/freedreno_screen.c`
- **Purpose:** Screen/device bootstrap and teardown, capability advertisement, debug options, handle/fence helpers.
- **Important symbols/config:** `fd_screen_create()`, `fd_init_shader_caps()`, `fd_init_compute_caps()`, `fd_init_screen_caps()`, `fd_screen_query_dmabuf_modifiers()`, `fd_screen_aux_context_get/put()`.
- **Dependencies:** DRM freedreno device/pipe params, IR2/IR3 compiler hooks, gen-specific `fdN_screen_init`, driconf options, perfetto/u_trace integration.
- **Integration role:** Top-level driver entry for Gallium screen; wires resource/query/gmem subsystems and per-gen behavior.
- **Risks:** Capability matrix is heavily generation/firmware dependent; incorrect gating can expose unsupported features or hide valid ones.
- **Study notes:** For feature bugs, first inspect cap gating predicates (`is_a*`, kernel version checks, debug flags).

## `sources/graphics/mesa/src/gallium/drivers/freedreno/freedreno_screen.h`
- **Purpose:** `fd_screen` structure and generation/helper declarations.
- **Important symbols/config:** `struct fd_screen` fields (GMEM config, caches, compiler, priorities, modifiers), `enum fd_layout_type`, `enum fd_gmem_reason`, `is_a*()` helpers.
- **Dependencies:** Freedreno DRM interfaces, perf counters, gmem/batch cache, renderonly.
- **Integration role:** Shared screen contract across common and per-generation modules.
- **Risks:** Large mutable struct with cross-module ownership assumptions; lock discipline (`screen->lock`, `aux_ctx_lock`) is essential.
- **Study notes:** Use as map when tracing who owns initialization of function pointers and feature knobs.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/freedreno_state.c`
- **Purpose:** Common Gallium state setters/binders and dirty-bit propagation.
- **Important symbols/config:** framebuffer switching (`fd_set_framebuffer_state()`), const/SSBO/image setters, streamout target management, viewport/scissor setup, compute/global binding hooks.
- **Dependencies:** `fd_context` dirty APIs, `fd_resource_set_usage()`, transfer/upload helpers, guardband math.
- **Integration role:** Front-door state transition layer that informs batch/resource tracking and backend emit paths.
- **Risks:** State change ordering affects batch flush/query boundaries; `fd_set_global_binding()` indexing/loop usage appears fragile and worth auditing.
- **Study notes:** Pair with backend emit code to see how each `FD_DIRTY_*` bit translates to register emission.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/freedreno_state.h`
- **Purpose:** Lightweight state helpers and exported state function declarations.
- **Important symbols/config:** inline predicates (`fd_depth_enabled`, `fd_blend_enabled`, etc.), prototypes for shader buffers/images/framebuffer/state init.
- **Dependencies:** `freedreno_context.h`, Gallium context API.
- **Integration role:** Shared utility header for draw/gmem/backends needing quick state predicates.
- **Risks:** Minimal; correctness depends on nullable CSO handling assumptions.
- **Study notes:** Useful for quickly decoding conditionals in draw/gmem decision logic.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/freedreno_texture.c`
- **Purpose:** Common sampler/sampler-view binding and border-color packing helper.
- **Important symbols/config:** `fd_sampler_states_bind()`, `fd_set_sampler_views()`, `fd_setup_border_colors()`.
- **Dependencies:** texture state object in `fd_context`, format descriptions/swizzles, resource dirty tracking.
- **Integration role:** Connects Gallium sampler/view updates to backend texture state emission and resource tracking.
- **Risks:** Border-color packing has format-specific special cases (notably stencil-related formats); mistakes cause subtle sampling errors.
- **Study notes:** For texture-state bugs, validate `valid_samplers/valid_textures` masks and border-color layout assumptions per generation.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/freedreno_texture.h`
- **Purpose:** Texture state API declarations and border-color layout documentation.
- **Important symbols/config:** `BORDERCOLOR_SIZE` and detailed per-sampler memory layout comment.
- **Dependencies:** Gallium context/sampler-view types.
- **Integration role:** Contract for shared texture binding helpers used by gen backends.
- **Risks:** Hardcoded layout must match HW expectations exactly on a3xx/a4xx paths.
- **Study notes:** Keep this comment handy when interpreting dumped border-color buffers.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/freedreno_tracepoints.py`
- **Purpose:** Codegen script defining Freedreno GPU tracepoints (`u_trace`) and generating C/H tracepoint sources.
- **Important symbols/config:** `begin_end_tp()`, `singular_tp()`, `fd_default_tps`, tracepoint defs (`flush_batch`, `render_gmem`, `render_pass`, `blit`, `compute`, etc.).
- **Dependencies:** `u_trace` Python module and Meson custom target invocation.
- **Integration role:** Observability backbone for runtime timing/debug tooling (including `trace-parser.py` expectations).
- **Risks:** Renaming tracepoints without updating parsers/tools can silently break profiling workflows.
- **Study notes:** Treat this as the schema source for trace logs.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/freedreno_util.c`
- **Purpose:** Enum/format translation helpers between Gallium and Adreno HW encodings.
- **Important symbols/config:** `fd_pipe2depth`, `fd_pipe2index`, `fd_gmem_restore_format`, `fd_blend_factor`, `fd_polygon_mode`, `fd_stencil_op`.
- **Dependencies:** pipe format/blend/stencil enums and Adreno register enums.
- **Integration role:** Shared conversion layer used by multiple generation backends.
- **Risks:** Default/fallback cases return invalid markers (`~0`/`0`), so caller validation is important.
- **Study notes:** Good first stop when diagnosing “invalid enum” assertions or wrong register programming.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/freedreno_util.h`
- **Purpose:** Core utility header: debug/perf macros, thread-access annotations, cmdstream helpers, misc inline conversions.
- **Important symbols/config:** `FD_DBG` flags, `DBG`/`perf_debug` macros, `in_dt/assert_dt` annotations, `OUT_RINGP`, `__OUT_IB*`, `HW_QUERY_BASE_REG`, `ticks_to_ns()`.
- **Dependencies:** many utility headers, ringbuffer macros, compiler annotations, perf/cpu trace.
- **Integration role:** Cross-cutting infrastructure used throughout driver code paths.
- **Risks:** Macro-heavy API can hide side effects; thread-capability annotations are advisory and depend on disciplined usage.
- **Study notes:** Learn this file early; it explains logging behavior, performance timing hooks, and command emission idioms.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/gmemtool.c`
- **Purpose:** Standalone GMEM binning/debug tool built from driver GMEM logic with synthetic workloads.
- **Important symbols/config:** embedded `keys[]` corpus, `gpu_infos[]`, CLI (`-g`, `-v`), fake `fd_screen` initialization, `gmem_stateobj_init()` validation asserts.
- **Dependencies:** directly includes `freedreno_gmem.c`, device-info helpers, tracepoint headers via build.
- **Integration role:** Developer utility for validating bin sizes/tiling behavior across GPU configs.
- **Risks:** Static test corpus can drift from real workloads; uses hardcoded GPU table and assumptions.
- **Study notes:** Useful for reproducing GMEM decision issues without full app traces.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/meson.build`
- **Purpose:** Build manifest for libfreedreno, tracepoint codegen, and `gmemtool`.
- **Important symbols/config:** `files_libfreedreno`, `freedreno_tracepoints` custom target, `freedreno_c_args/cpp_args`, dependency wiring, optional `with_perfetto`.
- **Dependencies:** Meson targets across Gallium/Mesa libs, Python trace generator, Freedreno sub-libraries.
- **Integration role:** Defines compilation units, compile flags, and linkage relationships for this driver.
- **Risks:** Mismatch between source list and generated artifacts can break incremental builds; warning suppressions may hide issues.
- **Study notes:** When adding/removing files or tracepoints, update here first.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/trace-parser.py`
- **Purpose:** Post-process Freedreno trace logs into per-frame/per-pass timing summaries.
- **Important symbols/config:** `Frame`, `RenderPass`, regex-driven parser for tracepoint lines, aggregation of gmem/sysmem/blit/compute times.
- **Dependencies:** log text format generated by `u_trace` tracepoints, optional gzip input.
- **Integration role:** Offline analysis companion to runtime tracepoints for performance breakdowns.
- **Risks:** Parser is brittle to tracepoint name/format drift; several regex names (`clear_restore`, `resolve`) must stay aligned with emitted events.
- **Study notes:** Keep synchronized with `freedreno_tracepoints.py`; update regexes whenever tracepoint naming changes.

