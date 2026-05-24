# Research: sources/graphics/mesa/src/gallium/drivers/freedreno/freedreno_batch_cache.h

Source group: `group-021036-ec481f4ffc47`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/.clang-format`
- **Purpose:** Local clang-format policy for freedreno driver sources.
- **Important config:** Inherits parent style; `ColumnLimit: 80`; `AlignConsecutiveBitFields: Consecutive`; string literals are not auto-broken.
- **Dependencies:** Consumed by clang-format tooling only.
- **Integration role:** Keeps formatting consistent with Mesa/freedreno conventions.
- **Risks:** Style drift if editors use different settings.
- **Study notes:** Compare with `.editorconfig`/`.dir-locals.el` to avoid conflicting wrap/indent behavior.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/.dir-locals.el`
- **Purpose:** Emacs per-directory coding style.
- **Important config:** Spaces not tabs; `tab-width=3`; `c-basic-offset=3`; `k&r` style; `fill-column=78`; arglist continuation tweak.
- **Dependencies:** Emacs `dir-locals` mechanism.
- **Integration role:** Aligns local editor behavior with project formatting norms.
- **Risks:** Non-Emacs users may not match 3-space style unless editorconfig is respected.
- **Study notes:** `fill-column=78` vs clang `ColumnLimit=80` is a small but intentional-ish mismatch to watch.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/.editorconfig`
- **Purpose:** Cross-editor formatting rules for C headers/sources.
- **Important config:** Space indentation, 3 columns for indent/tab width, max line length 78.
- **Dependencies:** EditorConfig support in IDE/editor.
- **Integration role:** Baseline formatting for contributors outside Emacs.
- **Risks:** Only targets `*.{c,h}`; other file types may diverge.
- **Study notes:** Confirms freedreno’s nonstandard 3-space indentation.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/driinfo_freedreno.h`
- **Purpose:** Declares freedreno-specific driconf runtime options.
- **Important symbols/config:** `DRI_CONF_DISABLE_CONSERVATIVE_LRZ`, `DRI_CONF_DISABLE_EXPLICIT_SYNC_HEURISTIC`, `DRI_CONF_DISABLE_THROTTLING`, `DRI_CONF_DUAL_COLOR_BLEND_BY_LOCATION`.
- **Dependencies:** Mesa DRI config macro framework.
- **Integration role:** Exposes user/debug toggles without recompiling.
- **Risks:** Misuse can mask driver issues or reduce performance.
- **Study notes:** Map each knob to call sites in LRZ/sync/throttling/blend code paths.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/freedreno_autotune.c`
- **Purpose:** Heuristic module deciding GMEM tiling vs bypass(sysmem) using historical sample-passed data.
- **Important symbols/config:** `fd_batch_history`, `MAX_RESULTS=5`, LRU cap (~40 histories), `fallback_use_bypass()`, thresholds `avg_samples < 500`, `total_draw_cost < 3000`.
- **Dependencies:** Batch keys/history (`fd_batch_key_*`), Mesa hash/list, BO mapping for result buffer, batch/context/screen flags.
- **Integration role:** Called from GMEM render decision path; associates per-batch result slots/fences and consumes completed GPU feedback.
- **Risks:** Hard-coded heuristics may under/over-bypass on atypical workloads; index ring reuse relies on fence ordering correctness.
- **Study notes:** Follow producer side writing `fd_autotune_results` in gen-specific emit code to validate fence/slot protocol end-to-end.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/freedreno_autotune.h`
- **Purpose:** Public data structures/API for autotune subsystem.
- **Important symbols/config:** `struct fd_autotune`, `struct fd_autotune_results` (4K-aligned layout, 127 slots), `struct fd_batch_result`, `results_ptr()` macro.
- **Dependencies:** `util/hash_table`, `util/list`, freedreno utility types/BO.
- **Integration role:** Shared contract between generic decision logic and GPU command emission that writes sample counters/fence.
- **Risks:** Layout/alignment assumptions are hardware-critical; any mismatch breaks readback validity.
- **Study notes:** The comments explain rationale/tradeoffs (overdraw proxy vs direct perf counters); useful for tuning future heuristics.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/freedreno_batch.c`
- **Purpose:** Core lifetime and flush machinery for command batches/subpasses/resources/dependencies.
- **Important symbols/config:** `fd_batch_create`, `batch_flush`, `cleanup_submit`, dependency ops (`fd_batch_add_dep`), resource tracking (`fd_batch_resource_write/read_slowpath`), size limits (`num_draws>100000`, stream bit limits).
- **Dependencies:** Ringbuffer/submit APIs, fence APIs, batch cache, resource tracking, query pause/resume, screen lock discipline.
- **Integration role:** Central scheduler unit for all draw/compute/blit work before submit.
- **Risks:** Lock/reference complexity (flush under lock transitions) is fragile; cross-context hazards intentionally degraded to “undefined app behavior” paths.
- **Study notes:** Read with `freedreno_batch.h` inline ref helpers and `freedreno_batch_cache.c` to understand ownership and ordering invariants.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/freedreno_batch.h`
- **Purpose:** Defines `fd_batch`/`fd_batch_subpass` state and inline helpers/macros.
- **Important symbols/config:** flags (`needs_flush`, `flushed`, `needs_wfi`), GMEM reason/cost tracking, patch dynarrays, query state, dependency bitmask, `fd_batch_reference(_locked)`, `fd_batch_needs_flush`.
- **Dependencies:** Gallium pipe types, util list/queue/trace, fence/context/util headers.
- **Integration role:** Shared backbone struct for draw, GMEM, query, fence, cache subsystems.
- **Risks:** Dense struct with mixed ownership makes misuse easy; `_locked` refs may drop lock briefly.
- **Study notes:** Treat comments as behavioral spec; many invariants are documented only here.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/freedreno_batch_cache.c`
- **Purpose:** Maps framebuffer state keys to active batches and manages bounded in-flight batch pool.
- **Important symbols/config:** `fd_batch_key` serialization, hash/equality clone helpers, `alloc_batch_locked` with 32-slot mask and forced flush eviction, invalidate APIs for batch/resource.
- **Dependencies:** Mesa hash/set, XXHash, batch/resource/context modules, screen lock.
- **Integration role:** Ensures work targeting same FB coalesces, while preserving dependency correctness and resource invalidation safety.
- **Risks:** Eviction/forced-flush path manipulates dependency refs; subtle leak or stale-mask bugs are high impact.
- **Study notes:** Key includes context sequence and surface identity/layers/levels; this is critical for correctness under FB reuse patterns.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/freedreno_batch_cache.h`
- **Purpose:** Batch cache API and cache struct definition.
- **Important symbols/config:** `struct fd_batch_cache` (`batches[32]`, `batch_mask`), `foreach_batch` macro semantics.
- **Dependencies:** pipe state, freedreno util/types.
- **Integration role:** Interface used by context flush, resource invalidation, and batch acquisition code.
- **Risks:** Bitmask iteration macro requires care when masks mutate during loop.
- **Study notes:** Read macro comment; it explains stale-bit avoidance pattern.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/freedreno_blitter.c`
- **Purpose:** Generic/fallback blit/clear/copy implementation using Gallium `u_blitter`, with freedreno-specific prep and fast paths.
- **Important symbols/config:** state save/restore wrappers, format validation hook, custom f16 NIR copy FS (`build_f16_copy_fs_shader`), stencil fallback, forced dst writer flush after blit.
- **Dependencies:** `u_blitter`, NIR builder, pipe sampler/surface APIs, batch-cache flush helper.
- **Integration role:** Covers blit/clear/copy paths when per-gen optimized hook is absent or partial.
- **Risks:** Recursive state interactions are carefully avoided; missing save/restore or format validation can corrupt context state.
- **Study notes:** Follow `fd_blit` decision ladder: gen hook -> stencil fallback -> util support -> generic blit.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/freedreno_blitter.h`
- **Purpose:** Public blitter/clear/copy function declarations and debug macro.
- **Important symbols/config:** `fd_blit`, `fd_blitter_blit`, clear helpers, `DBG_BLIT` metadata logging.
- **Dependencies:** pipe state, dump helpers, freedreno context/resource helpers.
- **Integration role:** Shared entry points for draw/resource modules.
- **Risks:** Debug macro touches resource metadata; invalid/null assumptions would be costly in debug paths.
- **Study notes:** `DBG_BLIT` is useful when tracing format/tiling mismatches.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/freedreno_context.c`
- **Purpose:** Pipe-context lifecycle, flush/barrier behavior, batch switching, tracing timestamp glue, common VBO setup.
- **Important symbols/config:** `fd_context_flush` fence reuse/deferred logic, `fd_context_batch_{draw,nondraw}`, `fd_context_switch_from/to`, u_trace callbacks, init/destroy wiring.
- **Dependencies:** almost all core subsystems (batch, fence, draw, state, query, texture, resource, gmem, program, autotune, trace).
- **Integration role:** Top-level orchestrator joining Gallium API entrypoints to freedreno backend.
- **Risks:** Flush and fence semantics under threaded context are subtle; regressions here break synchronization and correctness globally.
- **Study notes:** Start by tracing `pctx->flush` path and last-fence optimization, then read batch acquisition paths.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/freedreno_context.h`
- **Purpose:** Master context/state structure and dirty-state mapping helpers.
- **Important symbols/config:** `fd_context` large state object, dirty enums/maps, inline dirty-marking and “all dirty/clean” helpers, function pointer vtables for per-gen emit paths.
- **Dependencies:** Gallium core, util threading/trace/blitter, freedreno subsystems including autotune/gmem/perfetto.
- **Integration role:** Contract surface between common code and generation-specific implementations.
- **Risks:** High coupling; changing fields/flags can ripple across many translation units.
- **Study notes:** Use as index of subsystem responsibilities and callouts (`dt`, `assert_dt`) for threading expectations.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/freedreno_draw.c`
- **Purpose:** Implements draw/clear/compute entrypoints with resource hazard tracking and batch bookkeeping.
- **Important symbols/config:** `batch_draw_tracking_for_dirty_bits`, `needs_draw_tracking`, `fd_draw_vbo`, `fd_clear`, `fd_launch_grid`, stats update logic.
- **Dependencies:** context/batch/resource/query/blitter/state helpers.
- **Integration role:** Converts Gallium draw/clear/grid calls into tracked batch operations and backend dispatch.
- **Risks:** Dirty-resource tracking is correctness-critical (WAR/WAW/RAW ordering); missing marks can cause data hazards.
- **Study notes:** Compare draw and clear tracking paths to understand how `restore/resolve/invalidated` evolve.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/freedreno_draw.h`
- **Purpose:** Draw packet emission helpers and lightweight tracking helpers.
- **Important symbols/config:** `fd_draw`, `fd_draw_emit`, `size2indextype`, blend tracking helper setting GMEM reasons.
- **Dependencies:** ringbuffer packet macros, batch/context/resource/screen helpers.
- **Integration role:** Shared low-level emission utilities used by gen-specific draw backends.
- **Risks:** Packet programming is hardware-sensitive; wrong fields can hang GPU.
- **Study notes:** A20x/A3xx special cases show legacy quirks and patching points.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/freedreno_fence.c`
- **Purpose:** Fence object lifecycle, flush/wait semantics, sync FD/syncobj interop, threaded-context deferred fence handling.
- **Important symbols/config:** `fence_flush`, `fd_pipe_fence_finish`, `fd_pipe_fence_server_sync/signal`, `fd_pipe_fence_set_batch`, unflushed fence token flow.
- **Dependencies:** batch/context, util queue/threaded_context, libsync/drm syncobj APIs, freedreno DRM fence API.
- **Integration role:** Synchronization bridge between userspace API fences and actual submit fences.
- **Risks:** Multi-mode fence state (`batch`, `last_fence`, `syncobj`, fd) is complex; bugs can deadlock or return early.
- **Study notes:** Model transitions explicitly: created-unflushed -> associated batch -> flushed submit fence -> wait/export.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/freedreno_fence.h`
- **Purpose:** Fence struct/API contract.
- **Important symbols/config:** `struct pipe_fence_handle` fields (`last_fence`, `batch`, `ready`, `use_fence_fd`, `syncobj`), public helper APIs.
- **Dependencies:** queue utilities, freedreno common/drm headers.
- **Integration role:** Shared synchronization ABI across context flush, query waits, external semaphore paths.
- **Risks:** Comments highlight that `ctx` may be invalid post-flush; callers must use `pipe` safely.
- **Study notes:** Header comments are key to understanding deferred/async fence behavior.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/freedreno_gmem.c`
- **Purpose:** GMEM tiling layout/cache and batch render execution (GMEM vs sysmem path).
- **Important symbols/config:** `gmem_key`, `layout_gmem`, `calc_nbins`, LRU-cached `fd_gmem_stateobj` (cap ~20), `fd_gmem_render_tiles`, sysmem bypass conditions.
- **Dependencies:** context/batch/fence/resource/query/trace, Mesa hash/list, screen tiling capabilities.
- **Integration role:** Core tiler backend deciding tile geometry and emitting per-tile render flow.
- **Risks:** Layout math and alignment constraints are hardware-critical; mistakes lead to corruption/hangs.
- **Study notes:** Pair with `fd_autotune_use_bypass()` and per-gen `emit_tile_*` implementations for full decision/execution chain.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/freedreno_gmem.h`
- **Purpose:** GMEM state/tile structs and API declarations.
- **Important symbols/config:** `fd_vsc_pipe`, `fd_tile`, `fd_gmem_stateobj`, cache struct, `fd_gmem_reference`.
- **Dependencies:** pipe/list/freedreno util types.
- **Integration role:** Shared data model for layout computation and gen-specific tile emission.
- **Risks:** Reference helper assumes correct lock/ownership discipline from callers.
- **Study notes:** `fd_gmem_stateobj` fields map directly to hardware tiling setup.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/freedreno_perfetto.cc`
- **Purpose:** Perfetto datasource implementation for freedreno render-stage tracing.
- **Important symbols/config:** custom GPU clock ID, periodic CPU/GPU clock sync, stage begin/end buffering, descriptor emission, submit-id correlation.
- **Dependencies:** Perfetto C++ SDK, Mesa perfetto helpers, freedreno tracepoints/context timestamp conversion.
- **Integration role:** Converts u_trace GPU timestamps into Perfetto GPU render stage events.
- **Risks:** Before clock sync (`sync_gpu_ts`) traces are dropped; synchronization cadence or timestamp conversion issues reduce trace fidelity.
- **Study notes:** Check callbacks against tracepoint definitions to ensure stage pairing remains consistent.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/freedreno_perfetto.h`
- **Purpose:** Perfetto-related enums/state structs under `HAVE_PERFETTO`.
- **Important symbols/config:** `fd_stage_id`, stage/queue descriptor tables, `fd_perfetto_state` payload cache.
- **Dependencies:** pipe format enums (indirectly via state fields), compile-time perfetto flag.
- **Integration role:** Shared schema between tracing callbacks and perfetto emitter.
- **Risks:** Stage IDs and descriptor arrays must stay aligned with callback logic in `.cc`.
- **Study notes:** Useful quick reference for UI-visible stage naming.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/freedreno_program.c`
- **Purpose:** Shader-state binding hooks and creation of small internal shaders (solid clear/blit TGSI).
- **Important symbols/config:** `update_bound_stage`, `fd_set_patch_vertices`, bind callbacks for VS/TCS/TES/GS/FS, TGSI assembly helpers, blit shader generation.
- **Dependencies:** TGSI parser/ureg, util simple shaders, context dirty-state functions.
- **Integration role:** Initializes pipeline shader bind API and internal utility programs used by clear/blit paths.
- **Risks:** Legacy TGSI paths remain for older gens; mismatched binding/dirty propagation can cause stale variants.
- **Study notes:** Observe generation gates (`gen>=5`, `gen>=6`) to understand which internal shaders are still used.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/freedreno_program.h`
- **Purpose:** Program module init/fini declarations.
- **Important symbols/config:** `fd_prog_init`, `fd_prog_fini`.
- **Dependencies:** pipe context + freedreno common macros.
- **Integration role:** Hooked during context bring-up/tear-down.
- **Risks:** Minimal; correctness depends on matching implementation lifecycle.
- **Study notes:** Entry points are intentionally narrow.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/freedreno_query.c`
- **Purpose:** Query frontend dispatch (create/begin/end/result/resource/render condition) and driver/perf counter query enumeration.
- **Important symbols/config:** `sw_query_list`, `FD_QUERY_FIRST_PERFCNTR` boundary, perf counter group/info builders, `fd_set_active_query_state`.
- **Dependencies:** context/query_hw/query_sw/resource/util.
- **Integration role:** Bridges Gallium query API to freedreno SW/HW providers and exposes query metadata to clients.
- **Risks:** Query info indexing and group accounting must stay consistent with screen perfcntr tables.
- **Study notes:** `skip_begin_query()` special-case types are important for timestamp/gpu-finished semantics.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/freedreno_query.h`
- **Purpose:** Base query object/function table and query ID mappings.
- **Important symbols/config:** `fd_query_funcs`, `fd_query`, driver-specific query constants, `pidx()` provider mapping, helper for driver-thread result path.
- **Dependencies:** threaded context query wrappers, freedreno util.
- **Integration role:** Common contract for SW, HW, and accumulated query backends.
- **Risks:** `pidx()` mapping is positional; adding query types requires synchronized provider table updates.
- **Study notes:** Keep `FD_QUERY_FIRST_PERFCNTR` as boundary invariant with `query.c`.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/freedreno_query_acc.c`
- **Purpose:** Accumulated HW query implementation (pause/resume across batches, result retrieval, QBO writes).
- **Important symbols/config:** `fd_acc_query_pause/resume`, per-query result BO reallocation/zeroing, active list management, `PIPE_QUERY_WAIT` flush behavior.
- **Dependencies:** context/batch/resource/query abstractions and provider callbacks.
- **Integration role:** Handles modern query modes where per-tile data can be accumulated by command stream.
- **Risks:** Batch switching and active query transitions are delicate; missed pause/resume yields incorrect counters.
- **Study notes:** Provider interface drives query-specific packet encoding; read alongside gen-specific provider registration.

## `sources/graphics/mesa/src/gallium/drivers/freedreno/freedreno_query_acc.h`
- **Purpose:** Types and provider contract for accumulated query subsystem.
- **Important symbols/config:** `fd_acc_sample_provider`, `fd_acc_query`, aligned sample base struct, `copy_result()` CP_MEM_TO_MEM helper.
- **Dependencies:** list/context/query/resource/ringbuffer helpers.
- **Integration role:** Extension point for generation-specific accumulated query implementations.
- **Risks:** Alignment and size assumptions are hardware-dependent; provider `size`/layout mismatches break results.
- **Study notes:** `always` flag and `result_resource` callback behavior are key for conditional query activity and QBO support.

