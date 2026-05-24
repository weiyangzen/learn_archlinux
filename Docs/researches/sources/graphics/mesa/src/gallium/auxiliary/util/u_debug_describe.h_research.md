# Research: sources/graphics/mesa/src/gallium/auxiliary/util/u_debug_describe.h

Source group: `group-021001-6509cde33531`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/util/u_async_debug.c`
- **Purpose:** Implements an async `util_debug_callback` sink that queues debug messages from worker/non-app threads and replays them later on a destination callback.
- **Important symbols/config:** `u_async_debug_message`, `u_async_debug_init`, `u_async_debug_cleanup`, `_u_async_debug_drain`; dynamic queue growth via `realloc`, guarded by `simple_mtx_t lock`.
- **Dependencies:** `util/u_debug.h` (`_util_debug_message`, callback types), `util/simple_mtx`, `vasprintf`.
- **Integration role:** Driver/context installs `adbg->base` as debug callback, then periodically calls `u_async_debug_drain` from app thread.
- **Risks/study notes:** Stores `unsigned *id` pointer (caller lifetime must outlive drain); queue is unbounded except memory; lock held while replaying messages (destination callback should be fast/non-blocking).

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/util/u_async_debug.h`
- **Purpose:** Public wrapper type/API for async debug buffering.
- **Important symbols/config:** `struct util_debug_message`, `struct util_async_debug_callback`, `u_async_debug_drain` inline fast-path (`if (adbg->count)` without lock).
- **Dependencies:** `pipe/p_state.h`, `util/u_debug.h`, `util/simple_mtx.h`.
- **Integration role:** Header-side contract for initializing, draining, and cleaning up async debug callback state.
- **Risks/study notes:** Intentional unlocked read of `count` trades strict synchronization for low overhead; relies on re-check under mutex in `_u_async_debug_drain`.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/util/u_bitcast.h`
- **Purpose:** Strict-aliasing-safe bit reinterpret helpers between float/double and integer types.
- **Important symbols/config:** `u_bitcast_f2u`, `u_bitcast_d2u`, `u_bitcast_u2f`, `u_bitcast_u2d` using `memcpy`.
- **Dependencies:** C std headers only (`string.h`, `stdint.h`).
- **Integration role:** Utility header for serialization/hashing/packing shader constants and binary formats.
- **Risks/study notes:** Endianness is platform-native; behavior is raw bitcast, not numeric conversion.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/util/u_bitmask.c`
- **Purpose:** Growable bitset implementation with allocation helpers and iteration/search helpers.
- **Important symbols/config:** Internal `struct util_bitmask { words, size, filled }`; APIs: `add`, `set`, `clear`, `get`, `get_first_index`, `get_next_index`; resize doubles capacity.
- **Dependencies:** `u_memory` alloc macros, `util/compiler.h`, `util/u_debug.h`.
- **Integration role:** Generic index allocator/occupancy tracker across Gallium subsystems.
- **Risks/study notes:** Not thread-safe; `filled` is an optimization invariant (contiguous prefix set) and must stay consistent; operations are mostly linear scans from `filled` (can degrade with sparse high indices).

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/util/u_bitmask.h`
- **Purpose:** Public opaque API for the bitmask ADT.
- **Important symbols/config:** `UTIL_BITMASK_INVALID_INDEX`, forward-declared `struct util_bitmask`, create/destroy/set/get/add/iterate API.
- **Dependencies:** `util/compiler.h` for `bool` and helper macros.
- **Integration role:** Interface boundary hiding storage details from callers.
- **Risks/study notes:** Caller owns lifetime; no synchronization guarantees; out-of-memory surfaced as `UTIL_BITMASK_INVALID_INDEX` on mutating ops.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/util/u_blend.h`
- **Purpose:** Tiny helpers to detect destination-dependent blending.
- **Important symbols/config:** `util_blend_factor_uses_dest`, `util_blend_uses_dest`.
- **Dependencies:** `pipe/p_state.h`, shader enums.
- **Integration role:** Used to decide whether reads of destination buffer are required (affects optimization/fast clear/compression paths).
- **Risks/study notes:** Logic assumes Gallium blend-factor enum semantics; `SRC_ALPHA_SATURATE` treated as dest-dependent only for RGB path.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/util/u_blitter.c`
- **Purpose:** Core Gallium blitter engine for clears, copies, generic blits, resolves, mipmap generation, and driver-specific custom blit passes.
- **Important symbols/config:** `struct blitter_context_priv`; shader/state caches (`fs_texfetch_*`, `fs_resolve`, `blend`, `dsa`, samplers, rasterizer); entry points like `util_blitter_blit_generic`, `util_blitter_clear`, `util_blitter_generate_mipmap`, custom/fallback routines.
- **Dependencies:** Heavy Gallium surface/resource/state APIs; format helpers; shader generators (`u_simple_shaders`); uploader; draw helpers.
- **Integration role:** Shared implementation behind many drivers’ `pipe_context` clear/copy/blit paths; centralizes shader-based fallback behavior.
- **Risks/study notes:** Correctness depends on callers saving/restoring required state via `u_blitter.h` helpers; many feature/caps branches (MSAA, stencil export, TXF/TXQ) make edge-case coverage important; recursion guard logs driver bugs; single-triangle mode avoids quad diagonal seam artifacts.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/util/u_blitter.h`
- **Purpose:** Public API and state-save contract for the blitter subsystem.
- **Important symbols/config:** `struct blitter_context`, draw callback contract, `util_blitter_save_*` inline helpers, clear/blit/copy/mipmap/custom APIs, `util_blitter_get_color_format_for_zs`.
- **Dependencies:** Gallium `pipe_*` types and framebuffer helpers.
- **Integration role:** Driver-facing integration layer: drivers save current CSO/state, call blitter operation, then let blitter restore.
- **Risks/study notes:** Misordered or missing `util_blitter_save_*` calls can leak/overwrite state; comments include legacy wording around attrib semantics (doc drift vs current enum names).

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/util/u_debug_cb.h`
- **Purpose:** Minimal default helper for `set_debug_callback`-style behavior on `pipe_context`.
- **Important symbols/config:** `u_default_set_debug_callback`.
- **Dependencies:** `util/u_debug.h`, `pipe/p_context.h`.
- **Integration role:** Reusable implementation for drivers that just copy/clear `ctx->debug`.
- **Risks/study notes:** Header guard/comment naming is inconsistent (`U_DEBUG_H` / `U_LOG_H`), which is easy to collide with other debug headers.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/util/u_debug_describe.c`
- **Purpose:** Human-readable string descriptors for Gallium resources/views/targets.
- **Important symbols/config:** `debug_describe_resource/surface/sampler_view/image_view/so_target`.
- **Dependencies:** `pipe/p_state.h`, format short-name helpers.
- **Integration role:** Used by debug/logging/refcount instrumentation to print stable object identifiers.
- **Risks/study notes:** Uses `sprintf` into caller-provided buffers; API comment says 256 bytes is enough, so callers must honor that.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/util/u_debug_describe.h`
- **Purpose:** Declarations for object-description helpers.
- **Important symbols/config:** Describer prototypes and forward declarations of pipe object types.
- **Dependencies:** None beyond C declarations.
- **Integration role:** Shared debug-print contract consumed by other debug modules.
- **Risks/study notes:** No buffer-size parameter in API, so size discipline is entirely caller-side.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/util/u_debug_flush.c`
- **Purpose:** MESA_DEBUG-only runtime detector for map/flush/reference hazards (sync map + flush/reference, recursive map misuse, bad unmap).
- **Important symbols/config:** `debug_flush_buf`, `debug_flush_ctx`, `debug_flush_map/unmap`, `debug_flush_cb_reference`, `debug_flush_might_flush`, `debug_flush_flush`; backtrace capture and reporting.
- **Dependencies:** debug stacktrace, hash table, mutex/list utilities, pipe map flags.
- **Integration role:** Optional safety instrumentation around command submission and buffer mapping lifecycle.
- **Risks/study notes:** Fixed map stack depth (`DEBUG_FLUSH_MAP_DEPTH`) relies on assert for overflow detection; large debug overhead by design; creation parameter naming/use appears inconsistent (`catch_reference_of_mapped` vs `catch_map_of_referenced`), worth verifying behavior.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/util/u_debug_flush.h`
- **Purpose:** MESA_DEBUG-gated public API for flush/map hazard instrumentation.
- **Important symbols/config:** Opaque `debug_flush_buf/ctx` and lifecycle + annotation functions.
- **Dependencies:** `bool` context via build includes; only active under `#if MESA_DEBUG`.
- **Integration role:** Hook points for drivers/winsys to annotate maps, references, and flush events.
- **Risks/study notes:** Entire API disappears in non-debug builds; call sites must be guarded or compiled accordingly.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/util/u_debug_image.c`
- **Purpose:** MESA_DEBUG image dumping utilities (PPM/BMP) from surfaces/transfers/raw RGBA buffers.
- **Important symbols/config:** `debug_dump_image`, `debug_dump_surface`, `debug_dump_texture`, `debug_dump_*_bmp`.
- **Dependencies:** format conversion (`util_format_translate`, `pipe_get_tile_rgba`), mapping helpers.
- **Integration role:** Diagnostics for inspecting render output/content in filesystem artifacts.
- **Risks/study notes:** Synchronous resource mapping and large temporary allocations can be expensive; minimal error propagation (mostly silent/printf).

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/util/u_debug_image.h`
- **Purpose:** Public declarations/macros for debug image dump helpers.
- **Important symbols/config:** Function declarations under `MESA_DEBUG`; no-op macros otherwise.
- **Dependencies:** format enums/types.
- **Integration role:** Lets call sites invoke dump helpers without pervasive `#if` blocks.
- **Risks/study notes:** Non-debug macro signatures must match declarations exactly; this header should be checked for macro/prototype consistency.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/util/u_debug_refcnt.c`
- **Purpose:** MESA_DEBUG refcount event logger (create/addref/release/destroy with backtraces), enabled by `GALLIUM_REFCNT_LOG`.
- **Important symbols/config:** `debug_refcnt_state`, `debug_reference_slowpath`, pointer-to-serial mapping (`debug_serial`), stack capture/print.
- **Dependencies:** debug/backtrace/symbol utilities, hash table, mutex, thread helpers.
- **Integration role:** Deep lifecycle tracing for leak/use-after-free investigations.
- **Risks/study notes:** High runtime and I/O overhead; potentially huge logs; concurrent writes to one file can interleave output.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/util/u_debug_refcnt.h`
- **Purpose:** Public interface for refcount logging hooks.
- **Important symbols/config:** `debug_reference_descriptor`, `debug_reference` inline wrapper, `debug_reference_slowpath` in debug builds.
- **Dependencies:** `pipe_reference` type, build-time `MESA_DEBUG`.
- **Integration role:** Called from reference-counted object code paths to optionally log transitions.
- **Risks/study notes:** In release builds it compiles to no-op; behavior differences between debug/release can mask timing-sensitive issues.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/util/u_draw.c`
- **Purpose:** Utility draw helpers around `pipe->draw_vbo`, especially max-index bounds and software handling of indirect/multi-draw.
- **Important symbols/config:** `util_draw_max_index`, `util_draw_indirect_read`, `util_draw_indirect`, `util_draw_multi`.
- **Dependencies:** vertex format descriptions, buffer mapping APIs, draw structs.
- **Integration role:** Shared frontend helpers to validate bounds and decompose indirect/multi draw into direct driver calls.
- **Risks/study notes:** Indirect paths rely on successful CPU mapping of argument buffers; malformed stride/count can still stress assumptions; helpers are functional fallbacks, not optimal for performance-critical hot paths.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/util/u_draw.h`
- **Purpose:** Inline convenience wrappers to build `pipe_draw_info` and issue common draw forms.
- **Important symbols/config:** `util_draw_init_info*`, `util_draw_arrays/elements`, instanced variants, indirect/multi/max-index declarations, `u_indirect_params`.
- **Dependencies:** `pipe/p_context.h`, `pipe/p_state.h`.
- **Integration role:** Reduces repetitive boilerplate across drivers/utilities issuing draw calls.
- **Risks/study notes:** Callers still must ensure index bounds, buffer state, and API invariants; wrapper use can hide expensive repeated state setup if used carelessly.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/util/u_draw_quad.c`
- **Purpose:** Small helpers to draw simple vertex-buffer-backed primitives (resource-backed or user-pointer) through CSO/pipe paths.
- **Important symbols/config:** `util_draw_vertex_buffer`, `util_draw_user_vertex_buffer`, `util_draw_user_vertices`.
- **Dependencies:** `cso_context` APIs, `util_draw_arrays`.
- **Integration role:** Legacy/simple quad-or-primitive submission utility, often used in helper paths.
- **Risks/study notes:** Assumes tightly packed float4 attributes and preconfigured vertex elements; verify header/implementation parameter ordering stays aligned.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/util/u_draw_quad.h`
- **Purpose:** Declarations for simple vertex-buffer draw helpers.
- **Important symbols/config:** Prototypes for the three quad/vertex helper functions.
- **Dependencies:** `pipe/p_context.h`, `util/u_draw.h`, CSO forward declarations.
- **Integration role:** Public interface consumed by utility and driver code.
- **Risks/study notes:** Prototype argument order for `util_draw_vertex_buffer` should be cross-checked against implementation to avoid silent call-site bugs.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/util/u_driconf.c`
- **Purpose:** Copies DRI option cache values into `st_config_options` and computes options hash (`blake3`).
- **Important symbols/config:** `u_driconf_fill_st_options`; `query_bool_option/query_int_option/query_string_option` macros; many GLSL/driver-behavior toggles.
- **Dependencies:** DRI option query API (`driQueryOption*`), `strdup`, `driComputeOptionsBlake3`.
- **Integration role:** Bridge from XML/DRI runtime config to state tracker option struct.
- **Risks/study notes:** String options allocate per non-empty value; ownership/lifetime of duplicated strings must be managed by caller/consumer.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/util/u_driconf.h`
- **Purpose:** Declaration for DRI option -> state-tracker options fill helper.
- **Important symbols/config:** `u_driconf_fill_st_options`.
- **Dependencies:** `util/xmlconfig.h`, `frontend/api.h` (`st_config_options`).
- **Integration role:** Shared entry point for consumers initializing `st_config_options`.
- **Risks/study notes:** Relies on compatible struct layout across frontend/state-tracker components.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/util/u_dual_blend.h`
- **Purpose:** Detects dual-source blending usage from blend factors/state.
- **Important symbols/config:** `util_blend_factor_is_dual_src`, `util_blend_state_is_dual`.
- **Dependencies:** `pipe/p_state.h`.
- **Integration role:** Capability checks/validation paths where dual-source outputs matter.
- **Risks/study notes:** Caller must pass valid RT index; helper does not bounds-check `index`.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/util/u_dump.h`
- **Purpose:** Central declarations for enum-to-string and structured state dump functions.
- **Important symbols/config:** `util_str_*`, `util_dump_*` functions for most `pipe_*` state objects and draw/blit structs.
- **Dependencies:** `pipe/p_state.h`, stdio.
- **Integration role:** Shared debug introspection and logging API across Gallium.
- **Risks/study notes:** Pure declaration header; correctness depends on keeping implementation enum tables synchronized with Gallium enums.

### FILE: `sources/graphics/mesa/src/gallium/auxiliary/util/u_dump_defines.c`
- **Purpose:** Implements enum name tables and dump helpers declared in `u_dump.h` (blend factors, logic ops, texture targets, query types, prim modes, transfer flags).
- **Important symbols/config:** `DEFINE_UTIL_STR_CONTINUOUS*` macros, `util_dump_flags_continuous`, table arrays `util_*_names` / `_short_names`.
- **Dependencies:** `u_math` (`u_bit_scan`), `u_debug`, `u_memory`.
- **Integration role:** Backend for readable dumps of Gallium constants.
- **Risks/study notes:** Table/enumerant drift is a maintenance hazard; flag-dump path should be reviewed carefully for unknown-bit handling and robustness against out-of-range bits.

