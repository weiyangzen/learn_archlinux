# Research: sources/graphics/mesa/src/gallium/auxiliary/util/u_live_shader_cache.h

Source group: `group-021002-609b08ea2774`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/util/u_dump_state.c`
- **Purpose:** Pretty-printer/dumper for many Gallium state structs (`pipe_*`) for debugging/logging.
- **Important symbols/config:** Core emitters (`util_dump_*` primitives), macro layer (`util_dump_member`, `util_dump_array`, etc.), enum-to-string wrappers (`util_str_*`), and many public `util_dump_<state>` entry points.
- **Dependencies:** `u_dump.h`, format naming (`util_format_name`), TGSI disassembly (`tgsi_dump_to_file`), Gallium `pipe_*` types.
- **Integration role:** Shared debug utility used by drivers/tools to inspect runtime state snapshots.
- **Risks/study notes:** Uses a static formatting buffer in `util_stream_writef` (not thread-safe); output intentionally leaves trailing separators; `util_dump_image_view` dereferences `state->resource` without local null check.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/util/u_file.h`
- **Purpose:** Tiny cross-platform wrapper around file access checks.
- **Important symbols/config:** `u_file_access(path, mode)`; branches on `DETECT_OS_POSIX` / `DETECT_OS_WINDOWS`.
- **Dependencies:** `<unistd.h>` or `<io.h>` and compile-time OS detection macros.
- **Integration role:** Normalizes `access` vs `_access` callsites.
- **Risks/study notes:** Fallback `#else` returns `0` (success) on unknown OS, which can mask unsupported-platform behavior.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/util/u_framebuffer.c`
- **Purpose:** Framebuffer-state compare/copy/unref helpers plus size/layer/sample queries and sample-location Y-flip.
- **Important symbols/config:** `util_framebuffer_state_equal`, `util_copy_framebuffer_state`, `util_unreference_framebuffer_state`, `util_framebuffer_min_size`, `util_framebuffer_get_num_layers`, `util_framebuffer_get_num_samples`, `util_sample_locations_flip_y`.
- **Dependencies:** `pipe_surface_equal`, `pipe_resource_reference`, `pipe_surface_size`, Gallium screen/context caps.
- **Integration role:** Centralizes correct refcounting and normalization logic for framebuffer state handling.
- **Risks/study notes:** Equality compares many fields but only those explicitly listed; sample-location flip relies on modulo/wraparound and fixed temporary buffer sizing assumptions.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/util/u_framebuffer.h`
- **Purpose:** Public declarations for framebuffer utility helpers.
- **Important symbols/config:** APIs matching `u_framebuffer.c`; legacy macro `PIPE_FB_SURFACES` (explicitly discouraged by comment).
- **Dependencies:** `pipe/p_state.h`, `pipe_screen` types for flip helper.
- **Integration role:** Shared utility interface for drivers/state trackers.
- **Risks/study notes:** Header advertises a legacy pattern (`PIPE_FB_SURFACES`) that newer code should avoid.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/util/u_gen_mipmap.c`
- **Purpose:** Generic mipmap generation via repeated `pipe->blit`.
- **Important symbols/config:** `util_gen_mipmap`; checks format class (skip stencil-only/integer), format support, level bounds, and filter (`LINEAR`/`NEAREST`).
- **Dependencies:** `util_format_*`, `u_minify`, `util_num_layers`, Gallium `pipe_context::blit`.
- **Integration role:** Fallback/common path when driver wants utility-based mipmap generation.
- **Risks/study notes:** Assumes destination mip levels are preallocated; behavior depends on blit support/quality for format+target.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/util/u_gen_mipmap.h`
- **Purpose:** Declaration of mipmap utility API.
- **Important symbols/config:** `util_gen_mipmap(...)` signature includes level/layer range and filter.
- **Dependencies:** `pipe/p_state.h`.
- **Integration role:** Enables drivers/state trackers to call shared mipmap generation logic.
- **Risks/study notes:** No policy in header; caller must provide valid ranges and compatible texture state.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/util/u_handle_table.c`
- **Purpose:** Generic integer-handle to object table with optional destructor.
- **Important symbols/config:** `handle_table_create/add/set/get/remove/destroy`, growth via doubling (`HANDLE_TABLE_INITIAL_SIZE`), `filled` optimization.
- **Dependencies:** Mesa alloc helpers/macros (`MALLOC_STRUCT`, `REALLOC`, etc.), assertions.
- **Integration role:** Utility for subsystems needing stable opaque handles.
- **Risks/study notes:** Linear probe from `filled` can degrade with sparse removals; no internal locking (caller must serialize).

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/util/u_handle_table.h`
- **Purpose:** Public handle-table API.
- **Important symbols/config:** Opaque `struct handle_table`; optional destroy callback contract.
- **Dependencies:** C ABI only.
- **Integration role:** Reusable ADT for handle indirection.
- **Risks/study notes:** Handle `0` is reserved as failure/invalid sentinel; callers must account for that.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/util/u_helpers.c`
- **Purpose:** Mixed helper implementations for buffer/state copying, query profiling helpers, throttling, vertex-state init, color clamp, and image->sampler-view conversion.
- **Important symbols/config:** `util_set_*_buffers_*`, `util_upload_index_buffer`, `util_lower_uint64_vertex_elements`, `util_begin/end_*_query`, `util_throttle_*`, `util_clamp_color`, `util_image_to_sampler_view`.
- **Dependencies:** `u_inlines`, upload manager, format utils, query/fence APIs, OS memory/time helpers.
- **Integration role:** “Glue” layer for frequent driver-side chores and bring-up/profiling utilities.
- **Risks/study notes:** Bitmask helpers use 32-bit masks (slot-count assumptions); some helpers are explicitly bring-up/profiling oriented and can block (`wait_for_idle`, sync query reads).

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/util/u_helpers.h`
- **Purpose:** Public declarations for helper utilities and `util_throttle` structure.
- **Important symbols/config:** APIs from `u_helpers.c`; inline `util_varying_is_point_coord`; `struct util_throttle` ring of fences/memory usage.
- **Dependencies:** `pipe/p_state.h`, shader enums, stdio.
- **Integration role:** Shared helper surface across Gallium drivers.
- **Risks/study notes:** Throttle state is mutable shared state; caller-side synchronization/ownership matters.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/util/u_index_modify.c`
- **Purpose:** Rebuild/convert index streams into user memory with optional index bias.
- **Important symbols/config:** `util_shorten_ubyte_elts_to_userptr`, `util_rebuild_ushort_elts_to_userptr`, `util_rebuild_uint_elts_to_userptr`.
- **Dependencies:** `pipe_buffer_map/unmap` helpers; draw info/index source union.
- **Integration role:** Supports paths needing CPU-side transformed index arrays.
- **Risks/study notes:** Narrowing ubyte->ushort is safe, but biasing can wrap by cast; no bounds validation of caller-provided output buffer.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/util/u_index_modify.h`
- **Purpose:** Declarations for index-modification helpers.
- **Important symbols/config:** Function prototypes parameterized by index type path and transfer flags.
- **Dependencies:** Forward decls of Gallium structs.
- **Integration role:** Interface for index conversion utility use.
- **Risks/study notes:** Contract assumes caller chooses matching function for actual `index_size`.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/util/u_inlines.h`
- **Purpose:** Large core inline utility layer for Gallium refcounting, resource/surface/sampler helpers, mapping/copy operations, and common state predicates.
- **Important symbols/config:** `pipe_reference*`, `pipe_resource_reference/destroy`, `pipe_vertex_buffer_reference`, buffer/texture map/write/copy helpers, state-copy helpers, primitive/logic/depth-stencil predicates.
- **Dependencies:** Broad Gallium headers plus debug/refcount/atomic/upload/math utilities.
- **Integration role:** Foundational header used widely; codifies common lifetime and data-path idioms.
- **Risks/study notes:** Many helpers rely on strict caller invariants (context ownership, valid ranges); incorrect use can cause refcount or sync bugs quickly due to inline ubiquity.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/util/u_live_shader_cache.c`
- **Purpose:** Live dedup cache of shader CSOs keyed by shader IR hash.
- **Important symbols/config:** `util_live_shader_cache_init/deinit/get`, `util_shader_reference`; hash table keyed by BLAKE3 digest bytes; mutex-protected table/refcounts.
- **Dependencies:** TGSI parsing, NIR serialization, blob, hash table, BLAKE3, Gallium refcount helpers.
- **Integration role:** Avoids duplicate shader object creation across equivalent IR/state.
- **Risks/study notes:** Parallel creation race is handled by post-create recheck; cache lifetime requires strict use of `util_shader_reference` for eviction correctness.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/util/u_live_shader_cache.h`
- **Purpose:** Public API/contracts for live shader cache.
- **Important symbols/config:** `struct util_live_shader_cache`, `struct util_live_shader`, callback hooks (`create_shader`/`destroy_shader`), usage guidance in comments.
- **Dependencies:** `simple_mtx`, `pipe/p_state.h`, BLAKE3 constants.
- **Integration role:** Standardizes shareable shader dedup integration points in drivers.
- **Risks/study notes:** Driver shader structs must embed `util_live_shader`; misuse of direct destroy paths bypasses cache bookkeeping.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/util/u_log.c`
- **Purpose:** Chunk/page-based logging framework with optional auto-loggers.
- **Important symbols/config:** `u_log_context_*`, `u_log_printf`, `u_log_chunk`, page APIs (`u_log_new_page`, `u_log_page_print/destroy`), recursion guard in `u_log_flush`.
- **Dependencies:** dynamic allocation helpers, `vasprintf`, simple chunk-type vtable (`destroy`/`print`).
- **Integration role:** Driver/debug infrastructure for deferred or structured logging.
- **Risks/study notes:** No locking in context/page operations (assume external serialization); OOM only prints to stderr and may drop log chunks.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/util/u_log.h`
- **Purpose:** Logging framework interface and data structures.
- **Important symbols/config:** `u_log_chunk_type`, `u_log_context`, auto-logger callback typedef, API declarations.
- **Dependencies:** stdio, debug printf-format attribute macro.
- **Integration role:** Public contract for page/chunk logging in Gallium code.
- **Risks/study notes:** Ownership semantics of chunk `data` depend on chunk type’s `destroy` callback.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/util/u_prim.c`
- **Purpose:** Primitive enum-to-string conversion helper.
- **Important symbols/config:** `u_prim_name`; compile-time size assertions for packed enum fields.
- **Dependencies:** debug enum dump utilities, `pipe_draw_info`/`pipe_draw_vertex_state_info` layout assumptions.
- **Integration role:** Debug/trace readability for primitive modes.
- **Risks/study notes:** Assumes specific enum/storage packing; assertions catch ABI/layout regressions at build time.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/util/u_prim.h`
- **Purpose:** Primitive topology math/validation helpers.
- **Important symbols/config:** `u_prim_vertex_count`, `u_prims_for_vertices`, `u_trim_pipe_prim`, `u_stream_outputs_for_vertices`, base/tess mapping helpers.
- **Dependencies:** `shader_enums.h`, Gallium primitive enums, util macros.
- **Integration role:** Shared primitive accounting for draw validation, decomposition, and transform-feedback sizing.
- **Risks/study notes:** Many helpers assume valid primitive enum and assert on unsupported cases; trimming behavior can silently reduce vertex counts.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/util/u_prim_restart.c`
- **Purpose:** Primitive-restart utilities: translate restart indices and emulate restart by splitting draws.
- **Important symbols/config:** `util_translate_prim_restart_data`, `util_prim_restart_convert_to_direct`, `util_draw_vbo_without_prim_restart`.
- **Dependencies:** index-buffer map helpers, primitive trimming helpers, indirect draw command layout.
- **Integration role:** Fallback path when hardware/driver lacks native primitive-restart support for a case.
- **Risks/study notes:** CPU scan/split path can be costly; indirect command read assumes expected struct layout and sufficient buffer range.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/util/u_prim_restart.h`
- **Purpose:** Public API for primitive-restart helpers.
- **Important symbols/config:** conversion/draw-emulation declarations plus `util_prim_restart_index_from_size`.
- **Dependencies:** `pipe/p_defines.h`.
- **Integration role:** Utility contract for restart handling in draw paths.
- **Risks/study notes:** `index_size` expected in {1,2,4}; other values are invalid across implementation paths.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/util/u_pstipple.c`
- **Purpose:** Polygon stipple emulation utility using texture sampling + fragment kill shader transformation.
- **Important symbols/config:** stipple texture create/update, sampler/sampler-view creation, TGSI transform context and prolog injection in `util_pstipple_create_fragment_shader`.
- **Dependencies:** Gallium resource/sampler APIs, TGSI scan/transform/dump modules, `u_sampler` helper.
- **Integration role:** Compatibility path for GPUs/drivers without native polygon stipple.
- **Risks/study notes:** TGSI-specific transformation path; coordinate-origin handling is noted but not fully implemented in code comments (`XXX`), so orientation assumptions are important.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/util/u_pstipple.h`
- **Purpose:** API surface for polygon-stipple helpers.
- **Important symbols/config:** texture/sampler/shader helper declarations.
- **Dependencies:** compiler types and forward declarations.
- **Integration role:** Enables drivers/state trackers to plug in stipple emulation.
- **Risks/study notes:** Shader helper operates on TGSI tokens, so non-TGSI-only paths won’t use it directly.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/util/u_pwr8.h`
- **Purpose:** POWER8 little-endian vector intrinsic portability layer with SSE-like helper semantics.
- **Important symbols/config:** `__m128i` typedef/union, pack/unpack/add/sub/mul/shift/load/store/movemask/transpose helpers.
- **Dependencies:** `_ARCH_PWR8`, `UTIL_ARCH_LITTLE_ENDIAN`, VMX/AltiVec intrinsics/asm.
- **Integration role:** Architecture-specific SIMD support for code shared with x86-style vector idioms.
- **Risks/study notes:** Compiles only on specific arch/endian combination; correctness depends on endian-sensitive permute masks.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/util/u_range.h`
- **Purpose:** Simple 1D interval tracking with union/intersection checks and optional write locking.
- **Important symbols/config:** `struct util_range {start,end,write_mutex}`, `util_range_add`, `util_ranges_intersect/covered`, init/destroy.
- **Dependencies:** atomic/context-count checks, mutex helpers, `pipe_resource` flags.
- **Integration role:** Tracks initialized/valid byte ranges for resources.
- **Risks/study notes:** Explicitly only partially thread-safe (readers unlocked); relies on context-count/single-thread flags to skip locking.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/util/u_rect.h`
- **Purpose:** Inclusive integer rectangle operations.
- **Important symbols/config:** `u_rect_test_intersection`, `u_rect_find_intersection`, `u_rect_possible_intersection`, `u_rect_union`.
- **Dependencies:** math macros (`MIN2/MAX2`).
- **Integration role:** Small geometry helper used in clipping/scissor-like calculations.
- **Risks/study notes:** Coordinates are inclusive; empty rectangle encoding is `(x1<x0 || y1<y0)` and is handled explicitly.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/util/u_resource.c`
- **Purpose:** Resource utility functions for size estimation and linked-resource traversal.
- **Important symbols/config:** `util_resource_size`, `util_resource_num`, `util_resource_at_index`.
- **Dependencies:** format block/stride helpers, minify helper, `pipe_resource->next` linkage.
- **Integration role:** Generic metadata helpers for diagnostics/accounting/utility paths.
- **Risks/study notes:** Size computation uses `unsigned` accumulation and can overflow for very large resources.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/util/u_resource.h`
- **Purpose:** Declarations for resource helpers plus array-target classification helper.
- **Important symbols/config:** `util_texture_is_array(target)` inline.
- **Dependencies:** `pipe/p_state.h`.
- **Integration role:** Common resource introspection utilities.
- **Risks/study notes:** `util_texture_is_array` is target-based only; not a layer-count check.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/util/u_sample_positions.c`
- **Purpose:** Default implementation of standard MSAA sample positions.
- **Important symbols/config:** static position tables for 1x/2x/4x/8x/16x and `u_default_get_sample_position`.
- **Dependencies:** none beyond context type and `UNREACHABLE`.
- **Integration role:** Fallback/sample-position provider matching common Vulkan/D3D standardized positions.
- **Risks/study notes:** Only supports canonical sample counts; invalid counts hit `UNREACHABLE`.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/util/u_sample_positions.h`
- **Purpose:** Declaration for default sample-position callback.
- **Important symbols/config:** `u_default_get_sample_position(...)`.
- **Dependencies:** `pipe/p_context.h`.
- **Integration role:** Drop-in callback for `pipe_context::get_sample_position` style hooks.
- **Risks/study notes:** Caller must ensure `sample_index` is valid for `sample_count`.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/util/u_sampler.c`
- **Purpose:** Initializes default `pipe_sampler_view` templates.
- **Important symbols/config:** internal `default_template(...)`, public `u_sampler_view_default_template(...)`.
- **Dependencies:** format description/swizzle utilities and `pipe_resource` metadata.
- **Integration role:** Standardized sampler-view initialization path used by multiple utilities/drivers.
- **Risks/study notes:** Applies Gallium-style missing-component expansion (with green/blue override logic), which is API-semantics-sensitive.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/util/u_sampler.h`
- **Purpose:** Declaration for sampler-view default template helper.
- **Important symbols/config:** `u_sampler_view_default_template`.
- **Dependencies:** Gallium format/state headers.
- **Integration role:** Reusable initializer API for sampler view creation.
- **Risks/study notes:** Helper sets broad defaults; callers may still need explicit overrides (levels/layers/swizzles).

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/util/u_screen.c`
- **Purpose:** Screen-level utilities: initialize default caps, default timestamp, and shared `pipe_screen` lookup/cache by DRM fd description.
- **Important symbols/config:** `u_init_pipe_screen_caps`, `u_default_get_timestamp`, `u_pipe_screen_lookup_or_create`, internal fd hash/equality and wrapped destroy (`drm_screen_destroy`).
- **Dependencies:** pipe screen/caps, mutex/hash utilities, OS file/time helpers, optional libdrm (`drmGetCap`).
- **Integration role:** Common baseline capability setup and screen-object deduplication/lifetime management across winsys/driver boundaries.
- **Risks/study notes:** Global fd table + mutex is process-wide shared state; fallback fd-description equality is heuristic when `os_same_file_description` cannot decide.

## FILE: `sources/graphics/mesa/src/gallium/auxiliary/util/u_screen.h`
- **Purpose:** Public declarations for screen utilities.
- **Important symbols/config:** caps init, default timestamp, `pipe_screen_create_function` typedef, lookup-or-create API.
- **Dependencies:** forward declarations only.
- **Integration role:** Entry points for winsys/driver integration with shared screen utility logic.
- **Risks/study notes:** `u_pipe_screen_lookup_or_create` expects a creator compatible with refcount/destroy wrapping performed in `u_screen.c`.

