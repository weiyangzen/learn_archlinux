# Research: sources/graphics/mesa/src/gallium/auxiliary/util/u_threaded_context_calls.h

Source group: `group-021004-35b69a303c40`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/auxiliary/util/u_threaded_context.c`
- **Purpose:** Core implementation of Gallium’s threaded `pipe_context` wrapper; records frontend calls into fixed-size batch slots and executes them on a driver thread, while preserving correctness for queries, resources, maps/unmaps, and flush/fence semantics.
- **Important symbols/configuration:** `tc_add_sized_call`, `tc_batch_flush`, `tc_batch_execute`, `tc_sync`; renderpass tracking (`tc_renderpass_info`, `tc_batch_rp_info`, `tc_batch_increment_renderpass_info`); map/upload paths (`tc_improve_map_buffer_flags`, `tc_buffer_map`, `tc_texture_map`, `tc_buffer_subdata`, `tc_texture_subdata`); buffer invalidation/rebind (`tc_invalidate_buffer`, `tc_replace_buffer_storage` call); draw dispatch/merge (`tc_draw_vbo`, `tc_call_draw_single`, `tc_call_draw_vstate_single`).
- **Dependencies:** Gallium `pipe_context`/`pipe_screen`; Mesa util queue/fence, dynarray, bitset, uploader, ranges, slab allocators, format helpers, thread scheduling; generated call IDs from `u_threaded_context_calls.h`.
- **Integration role:** This file is the behavior engine behind `threaded_context_create`; it patches the wrapped context’s vtable to queue/sync wrappers and enforces driver contract details (special map flags, async flush token flow, query flushing, optional renderpass metadata delivery).
- **Risks:** Concurrency edge cases (unsynchronized map vs queued ops), renderpass-info deadlock avoidance logic, partial state carry-over across batch rollover, buffer ID hash collisions in busy-list tracking, and correctness dependence on drivers honoring TC-specific map/flush semantics.
- **Study notes:** Read in this order: batching primitives (`tc_add_*`, `tc_batch_flush/execute`) → sync/flush/fence paths → transfer/map/subdata logic → draw/dispatch variants → `threaded_context_create` vtable wiring and option gates.

### `sources/graphics/mesa/src/gallium/auxiliary/util/u_threaded_context.h`
- **Purpose:** Public contract and data model for threaded context wrapping, including adopter rules, thread-safety constraints, and required driver callbacks/struct subclassing.
- **Important symbols/configuration:** Macros/limits (`TC_MAX_BATCHES`, `TC_SLOTS_PER_BATCH`, `TC_MAX_BUFFER_LISTS`, `TC_MAX_SUBDATA_BYTES`, `TC_TRANSFER_MAP_*`, `TC_FLUSH_ASYNC`); core structs (`threaded_context`, `threaded_resource`, `threaded_transfer`, `threaded_query`, `tc_batch`, `tc_renderpass_info`); option hooks (`threaded_context_options`).
- **Dependencies:** `pipe/p_context.h`, `pipe/p_state.h`, util queue/range/slab/dynarray/thread headers.
- **Integration role:** Defines ABI-like expectations between Gallium frontends/state trackers and drivers using threaded context; also provides inline helpers (`threaded_context_unwrap_sync`, `tc_buffer_disable_cpu_storage`, binding trackers).
- **Risks:** Driver non-compliance with documented rules (no driver-side invalidation inference, proper `replace_buffer_storage`, correct handling of unsync paths) can silently break correctness.
- **Study notes:** Treat the top comment blocks as normative behavior requirements; they explain many “why” decisions seen in `u_threaded_context.c`.

### `sources/graphics/mesa/src/gallium/auxiliary/util/u_threaded_context_calls.h`
- **Purpose:** Single source list of queued call names used to generate call IDs, dispatch switch cases, and optional debug/trace call-name tables.
- **Important symbols/configuration:** `CALL(...)` ordered list, deliberately frequency-sorted for switch locality in `batch_execute`.
- **Dependencies:** Included multiple times with different `CALL` macro definitions by `u_threaded_context.c`.
- **Integration role:** Keeps enqueue-side IDs and execute-side dispatch in lockstep without manual duplicated enums/switch tables.
- **Risks:** Reordering/edits affect enum values and dispatch layout globally; mismatches would be catastrophic if inclusion patterns diverge.
- **Study notes:** Small file but critical for codegen-style consistency and instruction-cache tuning claims.

### `sources/graphics/mesa/src/gallium/auxiliary/util/u_tile.c`
- **Purpose:** Utility helpers for moving tiles between transfer memory and generic RGBA-float representation, with explicit depth/stencil format handling.
- **Important symbols/configuration:** `pipe_get_tile_raw`, `pipe_put_tile_raw`, `pipe_get_tile_rgba`, `pipe_put_tile_rgba`; specialized converters (`z16_get_tile_rgba`, `s8z24_get_tile_rgba`, `z32f_x24s8_get_tile_rgba`, etc.).
- **Dependencies:** util format read/write/copy helpers, clipping from `u_tile.h`, memory alloc/free.
- **Integration role:** Shared pixel conversion path for drivers/frontends (notably software paths) where a normalized RGBA tile abstraction is needed.
- **Risks:** Extra temporary allocation in `pipe_get_tile_rgba`, and format-specific assumptions (e.g., YUV alignment assert) can be hotspots for perf/correctness if misused.
- **Study notes:** Focus on the switch in `pipe_get_tile_rgba`; it documents which DS formats bypass generic `util_format_read_4`.

### `sources/graphics/mesa/src/gallium/auxiliary/util/u_tile.h`
- **Purpose:** Declarations and lightweight helpers for tile clipping and tile get/put APIs.
- **Important symbols/configuration:** `u_clip_tile` inline helper (clips only width/height, not full 3D box semantics), plus function prototypes for raw and RGBA tile transfers.
- **Dependencies:** `pipe_box` and format enums via Gallium headers.
- **Integration role:** Shared interface boundary used by code consuming tile transfer helpers.
- **Risks:** The “only clips width/height” behavior is easy to over-assume; callers needing deeper clipping semantics must handle that themselves.
- **Study notes:** Keep the `u_clip_tile` limitation in mind when auditing call sites.

### `sources/graphics/mesa/src/gallium/auxiliary/util/u_trace_gallium.c`
- **Purpose:** Gallium-specific glue for generic `u_trace` infrastructure, including timestamp-buffer allocation and composite framebuffer trace emission.
- **Important symbols/configuration:** `u_trace_pipe_context_init`, internal `u_trace_pipe_create_buffer`/`u_trace_pipe_delete_buffer`, `trace_framebuffer_state`.
- **Dependencies:** `u_trace` core APIs, generated tracepoint functions (`u_tracepoints.h`), Gallium context/resource APIs.
- **Integration role:** Lets Gallium drivers initialize tracing with context-specific resource creation and emit richer trace packets for framebuffer/surface state.
- **Risks:** Assumes trace buffer resource creation path is valid for the screen; tracing must stay low overhead and safe when disabled (`u_trace_enabled` fast-path).
- **Study notes:** `trace_framebuffer_state` is a composite helper layering multiple generated tracepoints.

### `sources/graphics/mesa/src/gallium/auxiliary/util/u_trace_gallium.h`
- **Purpose:** Public header for Gallium trace helper entry points.
- **Important symbols/configuration:** `u_trace_pipe_context_init` and `trace_framebuffer_state` declarations.
- **Dependencies:** `util/perf/u_trace.h`, forward declarations for `pipe_context` and `pipe_framebuffer_state`.
- **Integration role:** Small API bridge consumed by Gallium components wanting standardized trace context setup and framebuffer trace emission.
- **Risks:** Minimal; mostly interface drift risk if signatures change without regenerating/aligning users.
- **Study notes:** Pair with generated `u_tracepoints.*` to understand available trace primitives.

### `sources/graphics/mesa/src/gallium/auxiliary/util/u_tracepoints.py`
- **Purpose:** Code-generation spec for Gallium tracepoints; defines structured arguments, payload fields, and print formats, then emits C/H outputs.
- **Important symbols/configuration:** CLI args (`--import-path`, `--src`, `--hdr`); tracepoint defs for `surface`, `framebuffer`, `grid_info`; `utrace_generate(..., ctx_param='struct pipe_context *pctx')`.
- **Dependencies:** Python `u_trace` generator module (`Header`, `Tracepoint`, `Arg`, `ArgStruct`).
- **Integration role:** Source-of-truth for generated tracepoint code consumed by `u_trace_gallium.c`.
- **Risks:** Generator/runtime mismatch or stale generated files if build rules don’t regenerate after edits.
- **Study notes:** Best viewed as declarative schema, not runtime logic.

### `sources/graphics/mesa/src/gallium/auxiliary/util/u_transfer.c`
- **Purpose:** Default fallback implementations for common transfer operations (`buffer_subdata`, `clear_buffer`, `texture_subdata`, `transfer_flush_region`) using map/copy/unmap flows.
- **Important symbols/configuration:** `u_default_buffer_subdata`, `u_default_clear_buffer`, `u_default_texture_subdata`, `u_default_transfer_flush_region`.
- **Dependencies:** `pipe_context` mapping APIs, `u_box_1d`, `util_copy_box`, inlines for unmap helpers.
- **Integration role:** Generic implementation path for drivers that do not provide specialized fast paths.
- **Risks:** Potentially suboptimal perf due to map/unmap and CPU memcpy loops; correctness relies on driver honoring discard/map flags.
- **Study notes:** Good baseline for understanding expected semantics that threaded-context wrappers preserve/augment.

### `sources/graphics/mesa/src/gallium/auxiliary/util/u_transfer.h`
- **Purpose:** Header declarations for default transfer helper implementations.
- **Important symbols/configuration:** Prototypes for default buffer/texture subdata, clear, and transfer-flush-region.
- **Dependencies:** `pipe/p_state.h` and forward declarations.
- **Integration role:** Lightweight utility API used by Gallium drivers/components.
- **Risks:** Low; mostly consistency risk if implementation signatures diverge.
- **Study notes:** Simple interface layer; primary behavior is in `u_transfer.c`.

