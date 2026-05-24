# Research: sources/graphics/mesa/src/gallium/drivers/crocus/crocus_performance_query.c

Source group: `group-021011-45792790a409`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/drivers/crocus/crocus_disk_cache.c`
- **Purpose:** Implements Crocus shader disk-cache keying, store, retrieve, and cache initialization.
- **Important symbols/config:**
  - `crocus_disk_cache_compute_key()`: hashes `{nir_blake3 + program key(with program_string_id=0)}`.
  - `crocus_disk_cache_store()`: serializes prog_data, assembly, sysvals, params, binding table.
  - `crocus_disk_cache_retrieve()`: deserializes blob and re-uploads via `crocus_upload_shader`.
  - `crocus_disk_cache_init()`: build-id based timestamp + compiler config flags; disabled by `INTEL_DEBUG(DEBUG_DISK_CACHE_DISABLE_MASK)`.
  - `#ifdef ENABLE_SHADER_CACHE` gates feature.
- **Dependencies:** Mesa disk-cache/blob/build-id utilities, NIR stage metadata, Elk prog-data sizing/layout, Crocus upload path.
- **Integration role:** Bridges compile path in `crocus_program.c` with persistent cache to avoid recompilation.
- **Risks:** Blob layout/version drift vs struct changes; key misses if relevant key fields omitted; asserts on build-id assumptions.
- **Study notes:** Retrieval reconstructs `num_cbufs` from NIR uniforms/UBOs/system values; SO decl list rebuilt for VUE stages on newer gens.

### `sources/graphics/mesa/src/gallium/drivers/crocus/crocus_draw.c`
- **Purpose:** Main draw/dispatch hooks (`draw_vbo`, indirect draws, compute `launch_grid`), plus draw-state dirty tracking.
- **Important symbols/config:**
  - `crocus_update_draw_info()` updates primitive/restart/patch state and dirty bits.
  - `crocus_update_draw_parameters()` uploads draw-param and derived draw-param buffers when VS needs them.
  - `crocus_draw_vbo()` handles fallback paths (unsupported prim-restart, SO count, pre-gen6 quad trimming), resolves/flushes, render-state upload.
  - `crocus_launch_grid()` handles compute resolves, block/grid sysvals, predicate emission, compute-state upload.
- **Dependencies:** Gallium draw structs/util helpers, Crocus batch/state machine, generation-specific vtbl methods.
- **Integration role:** Runtime execution entrypoint coordinating state tracking, shader variant updates, barriers/resolves, and packet emission.
- **Risks:** Gen-specific condition matrix is complex; incorrect dirty-bit transitions can produce stale state or over-flushing.
- **Study notes:** Indirect multi-draw loop saves/restores dirty state around per-draw state upload; predicate register juggling on Gen7.5+ is explicit.

### `sources/graphics/mesa/src/gallium/drivers/crocus/crocus_fence.c`
- **Purpose:** Fence/syncobj lifecycle, flush fencing, wait/await/signal semantics, and fd import/export.
- **Important symbols/config:**
  - `crocus_syncobj` wraps DRM syncobj handle + refcount.
  - `crocus_fence_flush()` creates `pipe_fence_handle` with per-batch `crocus_fine_fence`.
  - `crocus_fence_finish()` handles deferred flush semantics and multi-handle wait.
  - `crocus_fence_await()` adds `I915_EXEC_FENCE_WAIT` deps to future batches.
  - `crocus_fence_get_fd()` merges sync_file fds; exports signaled dummy when needed.
  - `crocus_fence_create_fd()` imports native sync/syncobj fd.
- **Dependencies:** DRM ioctls (`SYNCOBJ_*`, i915 exec fences), Crocus batch/fine-fence infrastructure, Gallium fence hooks.
- **Integration role:** Synchronization between Crocus batches/contexts and external APIs (fd-based interop).
- **Risks:** Deferred-flush cross-thread safety is delicate; stale syncobj reference retention handled but easy to regress.
- **Study notes:** `clear_stale_syncobjs()` aggressively prunes wait dependencies on mostly-idle batches (notably compute).

### `sources/graphics/mesa/src/gallium/drivers/crocus/crocus_fence.h`
- **Purpose:** Public fence/syncobj declarations and inline syncobj ref helper.
- **Important symbols/config:** `struct crocus_syncobj`, `crocus_batch_add_syncobj`, `crocus_wait_syncobj`, `crocus_syncobj_reference()`.
- **Dependencies:** `pipe_reference` helpers and Crocus screen/batch types.
- **Integration role:** Shared contract between batch submit logic and fence implementation.
- **Risks:** Inline ref helper assumes valid `*dst`; misuse could crash if uninitialized.
- **Study notes:** Very small header; semantics mostly defined in `.c`.

### `sources/graphics/mesa/src/gallium/drivers/crocus/crocus_fine_fence.c`
- **Purpose:** Implements lightweight intra-batch sequence fences backed by PIPE_CONTROL writes and optional syncobj fallback.
- **Important symbols/config:**
  - `crocus_fine_fence_reset/init/next()`: seqno buffer allocation and wrap handling.
  - `crocus_fine_fence_new()`: captures seqno + signal syncobj; emits pipe-control immediate write for TOP/BOTTOM variants.
  - `crocus_fine_fence_destroy()`: releases syncobj/resource refs.
- **Dependencies:** uploader alloc API, Crocus batch pipe-control emit, batch signal syncobj.
- **Integration role:** Provides fine-grained fence points used by `crocus_fence.c` and batch sync logic.
- **Risks:** seqno wrap/reset correctness; map coherency assumptions (`WRITE_ONCE`/`READ_ONCE`) are critical.
- **Study notes:** If batch lacks fine-fence capability, seqno uses `UINT32_MAX` and syncobj-only signaling path.

### `sources/graphics/mesa/src/gallium/drivers/crocus/crocus_fine_fence.h`
- **Purpose:** Defines `crocus_fine_fence` structure, flags, ref helper, and signaled predicate.
- **Important symbols/config:** `CROCUS_FENCE_TOP_OF_PIPE`, `..._BOTTOM_OF_PIPE`, `..._END`; `crocus_fine_fence_signaled()`.
- **Dependencies:** Crocus resource/screen/batch types.
- **Integration role:** Shared fence abstraction between batch submission and high-level fence APIs.
- **Risks:** `signaled()` treats `NULL` as signaled (intentional but easy to misinterpret).
- **Study notes:** `map == NULL` means cannot CPU-poll; must rely on syncobj path.

### `sources/graphics/mesa/src/gallium/drivers/crocus/crocus_formats.c`
- **Purpose:** Central Gallium `PIPE_FORMAT_*` to Intel `ISL_FORMAT_*` mapping + capability checks.
- **Important symbols/config:**
  - `crocus_isl_format_for_pipe_format()`: large static translation table.
  - `crocus_format_for_usage()`: adjusts format/swizzle by usage/gen quirks (RGBX->RGBA render workaround, legacy depth/stencil quirks).
  - `crocus_is_format_supported()`: validates multisample limits, bind-usage constraints, gen-specific exceptions.
- **Dependencies:** ISL format layout/capability helpers, Gallium format utilities, device info.
- **Integration role:** Governs resource/view creation feasibility and correct hardware format programming.
- **Risks:** Any mapping/capability mismatch causes rendering corruption or false feature exposure.
- **Study notes:** Non-buffer RGB (24/48/96 bpp) intentionally hidden for sampler views to keep API-level renderability behavior sane.

### `sources/graphics/mesa/src/gallium/drivers/crocus/crocus_genx_macros.h`
- **Purpose:** Per-generation genxml plumbing/macros for command packing and reloc/address handling.
- **Important symbols/config:**
  - `__gen_combine_address()` chooses state vs command reloc path (gen<6 state-buffer special case).
  - `crocus_emit_cmd`, `crocus_pack_command/state`, `crocus_emit_reg` convenience macros.
  - `MI_BUILDER_NUM_ALLOC_GPRS 15` reserves GPR15 for predicate combination.
  - address constructors `ro_bo/rw_bo/ggtt_bo`.
- **Dependencies:** Crocus batch buffer APIs, genxml pack headers, MI builder.
- **Integration role:** Low-level foundation used by genX code to emit valid packet streams.
- **Risks:** Wrong relocation domain/path can hard-hang GPU; macro misuse can hide subtle bugs.
- **Study notes:** Comment warns CSO-time vs draw-time BO validation pitfalls when constructing addresses.

### `sources/graphics/mesa/src/gallium/drivers/crocus/crocus_genx_protos.h`
- **Purpose:** Declares genX-specialized function entry points (included multiple times with `genX()` macro expansion).
- **Important symbols/config:** init/state/query/blorp/blt prototypes such as `genX(crocus_init_state)`, `genX(crocus_upload_urb)`.
- **Dependencies:** Macro-driven per-generation compilation model.
- **Integration role:** Cross-file interface contract for generation-specific implementations.
- **Risks:** Prototype drift vs implementation signatures can silently break multi-gen builds.
- **Study notes:** Not standalone; intended inclusion through `crocus_context.h`.

### `sources/graphics/mesa/src/gallium/drivers/crocus/crocus_monitor.c`
- **Purpose:** Implements Gallium monitor query API (GenPerfMonitorsAMD-style counters/groups/results) using `intel_perf`.
- **Important symbols/config:**
  - `crocus_get_monitor_info/group_info()` enumerate counters/groups and metadata.
  - `crocus_monitor_init_metrics()` lazy-initializes `intel_perf_config`.
  - `crocus_create_monitor_object()` validates same-group counters, creates query object and result buffer.
  - `crocus_begin_monitor/end_monitor/get_monitor_result()` query lifecycle and typed extraction.
- **Dependencies:** `intel_perf` config/context/query APIs, Crocus perf vtbl wiring, render batch for readiness/waits.
- **Integration role:** Driver-specific performance-monitor exposure to Gallium/GL layers.
- **Risks:** Strong reliance on counter/group index validity; mixed-type result packing must match offsets exactly.
- **Study notes:** `PIPE_DRIVER_QUERY_FLAG_BATCH` marks OA batch-style queries vs pipeline-stat queries.

### `sources/graphics/mesa/src/gallium/drivers/crocus/crocus_monitor.h`
- **Purpose:** Declares monitor-query public interface and opaque monitor object usage.
- **Important symbols/config:** create/destroy/begin/end/result APIs + group/info query functions.
- **Dependencies:** Gallium screen/context query types.
- **Integration role:** Header bridge used by context/screen setup code to wire monitor hooks.
- **Risks:** Minimal; mostly API surface.
- **Study notes:** Monitor object remains opaque to callers.

### `sources/graphics/mesa/src/gallium/drivers/crocus/crocus_perf.c`
- **Purpose:** Adapts Crocus buffer/batch/register operations into `intel_perf_config->vtbl`.
- **Important symbols/config:**
  - Wrappers: OA BO alloc/map/unmap/unref, `emit_mi_report_perf_count`, scoreboard stall, batch flush, register store.
  - `crocus_perf_init_vtbl()` fills function table used by `intel_perf`.
- **Dependencies:** Crocus BO and batch APIs, generation vtbl register-store/report methods.
- **Integration role:** Critical glue enabling shared `intel_perf` core to operate on Crocus backend.
- **Risks:** Vtbl signature casting errors would be catastrophic; relies on render batch usage assumptions.
- **Study notes:** `_crocus_batch_flush` called with source location for diagnostics.

### `sources/graphics/mesa/src/gallium/drivers/crocus/crocus_perf.h`
- **Purpose:** Small declaration header for perf vtbl initialization.
- **Important symbols/config:** `crocus_perf_init_vtbl(struct intel_perf_config*)`.
- **Dependencies:** `intel_perf` headers.
- **Integration role:** Shared include for monitor/perf-query modules.
- **Risks:** None beyond interface drift.
- **Study notes:** Purely declarative.

### `sources/graphics/mesa/src/gallium/drivers/crocus/crocus_performance_query.c`
- **Purpose:** Implements Intel performance query Gallium hooks (`pipe_context` intel_perf query interface).
- **Important symbols/config:**
  - `struct crocus_perf_query` wraps `gl_perf_query_object` + `intel_perf_query_object`.
  - `crocus_init_perf_query_info()` sets up perf context/config and asserts enum ABI alignment.
  - query lifecycle: new/begin/end/delete/wait/is_ready/get_data.
  - metadata fetch: `crocus_get_perf_query_info`, `...counter_info`.
- **Dependencies:** `intel_perf` context/query APIs, Crocus render batch, Gallium perf-query hook set.
- **Integration role:** Programmatic perf query path distinct from monitor API, used by Gallium/intel_perf consumers.
- **Risks:** Begin-failure path (`begin_succeeded`) must be honored everywhere; raw max conversion for float/double uses integer destination in signature (`raw_max`), potential precision semantics caveat.
- **Study notes:** Explicit `STATIC_ASSERT`s protect cross-layer enum compatibility.

### `sources/graphics/mesa/src/gallium/drivers/crocus/crocus_pipe.h`
- **Purpose:** Small stage/swizzle conversion helpers.
- **Important symbols/config:** `stage_from_pipe`, `stage_to_pipe`, `pipe_swizzle_to_isl_channel` ((swizzle+4)&7 mapping).
- **Dependencies:** shader enum types and `isl_channel_select`.
- **Integration role:** Utility header used in state/resource setup paths.
- **Risks:** Minimal; mapping correctness is fundamental.
- **Study notes:** Includes rationale comment for swizzle arithmetic mapping.

### `sources/graphics/mesa/src/gallium/drivers/crocus/crocus_pipe_control.c`
- **Purpose:** Central PIPE_CONTROL/flush/barrier helpers with generation-sensitive sequencing/workarounds.
- **Important symbols/config:**
  - `crocus_emit_pipe_control_flush/write/end_of_pipe_sync/depth_stall_flushes/post_sync_nonzero_flush`.
  - `crocus_emit_mi_flush`, `crocus_flush_all_caches`.
  - API hooks: `crocus_texture_barrier`, `crocus_memory_barrier`, wired by `crocus_init_flush_functions`.
- **Dependencies:** Crocus batch + generation vtbl raw-pipe-control emitters, device info, Gallium barrier flags.
- **Integration role:** Synchronization correctness layer for cache visibility and hazard control across draw/compute.
- **Risks:** Incorrect flag combos/order can cause data races or GPU hangs; many PRM workaround constraints encoded here.
- **Study notes:** Gen6+ flush+invalidate split into separate commands to avoid coherence race; compute and render batches handled separately in barriers.

### `sources/graphics/mesa/src/gallium/drivers/crocus/crocus_program.c`
- **Purpose:** Core shader pipeline: uncompiled shader creation, NIR lowering/key construction, variant compilation/caching, bind/update logic for all stages (VS/TCS/TES/GS/FS/CS + legacy clip/sf/ff_gs).
- **Important symbols/config:**
  - Keying/macros: `KEY_INIT`, `KEY_INIT_NO_ID`, program-id behavior.
  - NIR prep/lowering: texture swizzle lowering, storage image deref lowering, edge-flag fixups, system-value-to-UBO lowering (`crocus_setup_uniforms`), binding-table compaction/rewrites (`crocus_setup_binding_table`).
  - Per-stage compile/update functions (`crocus_compile_*`, `crocus_update_compiled_*`) with in-memory cache + disk-cache retrieve/store.
  - Interface/state management: `update_last_vue_map`, `crocus_update_compiled_shaders`, `crocus_update_compiled_compute_shader`, pull-constant descriptor updates, scratch allocation.
  - Gallium hooks: create/delete/bind shader state functions and `crocus_init_program_functions`.
- **Dependencies:** NIR passes/serialization, Elk compiler/prog_data/key structs, Crocus program cache/upload paths, disk cache, device vtbl hooks, Gallium CSO lifecycle.
- **Integration role:** Central coordinator tying high-level Gallium shader CSOs to hardware binaries and render/compute dirty-state transitions.
- **Risks:**
  - Very high complexity and generation-conditional behavior; subtle key omissions can cause wrong-variant reuse.
  - Binding-table compaction and BTI rewriting are correctness-critical for textures/UBOs/SSBO/images.
  - System-value remap and constant-buffer index shifts are fragile when NIR assumptions change.
- **Study notes:**
  - `nos` bitmask tracks which non-shader state affects a shader key, enabling targeted recompiles.
  - Disk-cache key intentionally ignores `program_string_id`, relying on NIR hash + structural key fields.
  - Legacy (<Gen6) paths still compile internal clip/sf/ff_gs programs and require additional dirty wiring.

