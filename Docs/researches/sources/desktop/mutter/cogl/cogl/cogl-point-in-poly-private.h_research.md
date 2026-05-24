# Research: sources/desktop/mutter/cogl/cogl/cogl-point-in-poly-private.h

Source group: `group-011548-c561bb165a2c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/mutter/cogl/cogl/cogl-pixel-buffer.h`
- **Purpose:** Public API for `CoglPixelBuffer`, a GPU-side buffer for pixel data uploads/maps.
- **Important symbols/config:** `COGL_TYPE_PIXEL_BUFFER`, cast/check macros, `cogl_pixel_buffer_new(context, size, data)`, `G_DEFINE_AUTOPTR_CLEANUP_FUNC`.
- **Dependencies:** `CoglContext`, `cogl-types`, GObject.
- **Integration role:** Bridges generic buffer APIs (`cogl_buffer_set_data`, `cogl_buffer_map`) with pixel-oriented allocations.
- **Risks:** Header docs mention “vertex data” in one place for pixel buffer creation; possible doc copy/paste confusion.
- **Study notes:** Ownership is GObject-based; constructor optionally performs immediate upload from CPU memory.

### `sources/desktop/mutter/cogl/cogl/cogl-pixel-format.c`
- **Purpose:** Central runtime lookup table mapping `CoglPixelFormat` to properties.
- **Important symbols/config:** `format_info_table`, `CoglPixelFormatInfo {format_str, aligned, n_planes, bpp[]}`; APIs: `cogl_pixel_format_get_bytes_per_pixel`, `cogl_pixel_format_get_n_planes`, `cogl_pixel_format_to_string`, `_cogl_pixel_format_is_endian_dependant`.
- **Dependencies:** GLib (`G_N_ELEMENTS`, assertions), enum definitions from `cogl-pixel-format.h`.
- **Integration role:** Used by texture upload/conversion paths to compute stride, plane handling, diagnostics.
- **Risks:** Endianness helper appears semantically fragile (`aligned` flag vs function name); also string entries for some FP formats look copy/paste inconsistent.
- **Study notes:** Linear scans are acceptable given small table size, but format-table/header sync is critical.

### `sources/desktop/mutter/cogl/cogl/cogl-pixel-format.h`
- **Purpose:** Public enum and bit-encoding scheme for all supported pixel formats.
- **Important symbols/config:** flag bits (`COGL_A_BIT`, `COGL_PREMULT_BIT`, `COGL_DEPTH_BIT`, etc.), `CoglPixelFormat` enum, `COGL_PIXEL_FORMAT_CAIRO_ARGB32_COMPAT`, `COGL_PIXEL_FORMAT_MAX_PLANES`, helper inline `_cogl_pixel_format_can_have_premult`.
- **Dependencies:** GLib, Cogl macros/types.
- **Integration role:** Canonical format contract shared across renderer, textures, dma-buf APIs, and conversion logic.
- **Risks:** Manual bit-packing plus separate lookup table is easy to desynchronize when adding formats.
- **Study notes:** The large comment explains encoding constraints; read it before extending format list.

### `sources/desktop/mutter/cogl/cogl/cogl-point-in-poly-private.h`
- **Purpose:** Private declaration for point-in-polygon test in screen space.
- **Important symbols/config:** `_cogl_util_point_in_screen_poly(point_x, point_y, vertices, stride, n_vertices)`.
- **Dependencies:** GLib types, raw vertex memory layout assumptions.
- **Integration role:** Internal geometric predicate likely used by hit-testing/picking/clip logic.
- **Risks:** `void* + stride` API is flexible but easy to misuse with wrong layout/stride.
- **Study notes:** Expects first two floats per vertex as `(x,y)`.

### `sources/desktop/mutter/cogl/cogl/cogl-point-in-poly.c`
- **Purpose:** Implements Franklin-style crossing-number point-in-polygon test.
- **Important symbols/config:** `_cogl_util_point_in_screen_poly`; rounds vertex coords via `COGL_UTIL_NEARBYINT` before testing.
- **Dependencies:** `cogl-util.h`, private header, GLib.
- **Integration role:** Robustness-oriented screen-space inclusion test for raster-aligned polygons/rectangles.
- **Risks:** Pixel-rounding improves stability for UI rectangles but can alter boundary behavior for subpixel geometry.
- **Study notes:** Algorithm toggles parity (`c = !c`) per edge crossing; boundary classification is intentionally asymmetric/consistent.

### `sources/desktop/mutter/cogl/cogl/cogl-primitive.c`
- **Purpose:** GObject implementation of retained drawable geometry (`CoglPrimitive`).
- **Important symbols/config:** fields for `mode`, `first_vertex`, `n_vertices`, `indices`, `attributes`; constructors (`new`, `new_with_attributes`, typed convenience constructors), mutators, `cogl_primitive_draw`.
- **Dependencies:** `CoglAttribute`, `CoglIndices`, framebuffer private draw entrypoints, GPtrArray, GObject.
- **Integration role:** High-level draw unit passed to framebuffer pipeline draw paths (indexed or non-indexed).
- **Risks:** `cogl_primitive_new_with_attributes` refs attribute before type check; early failure paths can leak/refcount oddly.
- **Study notes:** Convenience constructors build attribute buffers and canonical attribute names (`cogl_position_in`, `cogl_color_in`, `cogl_tex_coord0_in`).

### `sources/desktop/mutter/cogl/cogl/cogl-primitive.h`
- **Purpose:** Public API for creating/configuring/drawing primitives.
- **Important symbols/config:** `CoglPrimitive` type, convenience vertex structs (`P2`, `P3`, `P2C4`, `P2T2`, `P3T2`), constructors, index and vertex count setters, draw API.
- **Dependencies:** Cogl types/attribute/framebuffer headers, GObject.
- **Integration role:** Main user-facing retained-geometry abstraction above raw attribute buffers.
- **Risks:** Docs emphasize `n_vertices` is draw count, not storage size; misuse can cause out-of-bounds reads in lower layers.
- **Study notes:** API docs repeatedly note sliced/meta textures are not directly handled by primitive draw API.

### `sources/desktop/mutter/cogl/cogl/cogl-primitives-private.h`
- **Purpose:** Private immediate-mode rectangle/2D primitive helper declarations.
- **Important symbols/config:** `_cogl_rectangle_immediate`, `cogl_2d_primitives_immediate`, `CoglMultiTexturedRect`, `_cogl_framebuffer_draw_multitextured_rectangles`.
- **Dependencies:** framebuffer/pipeline/vertex types (via including units), GLib.
- **Integration role:** Internal escape hatch to draw directly when journal flush recursion would be unsafe.
- **Risks:** Private API is performance/ordering sensitive; misuse may bypass expected batching/state validation.
- **Study notes:** `CoglMultiTexturedRect` packs position and concatenated per-layer texcoords.

### `sources/desktop/mutter/cogl/cogl/cogl-primitives.c`
- **Purpose:** Implements rectangle/multitexture emission logic, including sliced-texture fallback paths.
- **Important symbols/config:** layer/texcoord validators, `_cogl_multitexture_quad_single_primitive`, `_cogl_texture_quad_multiple_primitives`, immediate draw helpers.
- **Dependencies:** context, pipeline, texture, framebuffer, journal, attribute internals; math/string.
- **Integration role:** Core bridge from high-level rectangle draws to journaled quads or multi-primitive fallback.
- **Risks:** Complex fallback logic can silently drop/replace layers with warnings; behavior differs for sliced/non-repeatable textures.
- **Study notes:** Wrap-mode normalization (`AUTOMATIC` -> repeat/clamp depending path) is central to correctness.

### `sources/desktop/mutter/cogl/cogl/cogl-private.h`
- **Purpose:** Small internal utility declarations.
- **Important symbols/config:** `I_(str)` intern-string macro, `_cogl_check_extension`.
- **Dependencies:** pipeline/context/flags headers, GLib interned string API.
- **Integration role:** Shared internal helpers used across Cogl internals.
- **Risks:** Minimal; mostly utility surface.
- **Study notes:** `I_` is a common micro-optimization for static string keys/quarks.

### `sources/desktop/mutter/cogl/cogl/cogl-profile.c`
- **Purpose:** Optional profiling integration (compiled with `COGL_ENABLE_PROFILE`) via UProf.
- **Important symbols/config:** global `_cogl_uprof_context`; debug option bridge (`COGL_DEBUG_*` <-> UProf booleans); `atexit` report emission gated by `COGL_PROFILE_OUTPUT_REPORT`.
- **Dependencies:** `uprof`, Cogl debug subsystem, GLib logging, libc `atexit/getenv`.
- **Integration role:** Attaches Cogl timers/counters to app/mainloop profiling context.
- **Risks:** `_cogl_profile_trace_message` uses `va_list` unsafely (reused after `g_logv`/`va_end`), likely bug/UB.
- **Study notes:** Report usefulness depends on app providing a `"Mainloop"` timer in UProf mainloop context.

### `sources/desktop/mutter/cogl/cogl/cogl-profile.h`
- **Purpose:** Profiling API facade with compile-time no-op fallback.
- **Important symbols/config:** macro aliases to UProf (`COGL_TIMER_START`, etc.) when enabled; no-op macros and `_cogl_profile_trace_message -> g_message` when disabled.
- **Dependencies:** `uprof.h` only in profile builds; GLib macros otherwise.
- **Integration role:** Lets callsites keep instrumentation calls without ifdefs everywhere.
- **Risks:** Behavior differs significantly by build flag; trace semantics change to plain logging when disabled.
- **Study notes:** Good example of zero-cost instrumentation toggling in C.

### `sources/desktop/mutter/cogl/cogl/cogl-rectangle-map.c`
- **Purpose:** Rectangle packer/free-space tracker using binary space partition tree.
- **Important symbols/config:** `CoglRectangleMapNode` types (branch/filled/empty), `largest_gap` pruning metric, add/remove/split helpers, DFS stack reuse.
- **Dependencies:** GLib containers (`GArray`), `MtkRectangle`, Cogl debug/util.
- **Integration role:** Likely atlas/resource allocator for sub-rectangle placement.
- **Risks:** Uses `unsigned int` area products (`width*height`) that may overflow on large dimensions.
- **Study notes:** Removal can coalesce sibling empty leaves upward; algorithm based on blackpawn lightmap packing.

### `sources/desktop/mutter/cogl/cogl/cogl-rectangle-map.h`
- **Purpose:** Public-private interface for rectangle map allocator structure.
- **Important symbols/config:** create/add/remove/query/foreach/free APIs, callback type.
- **Dependencies:** GLib, `cogl-types`, `mtk`.
- **Integration role:** Encapsulates allocation bookkeeping behind opaque `CoglRectangleMap`.
- **Risks:** Caller must remove only exact returned rectangles; API assumes strict consistency.
- **Study notes:** `value_destroy_func` gives map ownership semantics over associated payloads.

### `sources/desktop/mutter/cogl/cogl/cogl-renderer-private.h`
- **Purpose:** Private renderer helper declarations for internals.
- **Important symbols/config:** accessors for driver, idle closures list, GL module, idle closure registration.
- **Dependencies:** GModule, driver/winsys private headers, closure-list internals.
- **Integration role:** Internal wiring between renderer core and winsys/driver subsystems.
- **Risks:** Private accessor exposure encourages tight coupling across subsystems.
- **Study notes:** Idle closures are tracked via internal intrusive list APIs.

### `sources/desktop/mutter/cogl/cogl/cogl-renderer.c`
- **Purpose:** Implements `CoglRenderer` lifecycle, driver selection, winsys connection, and dma-buf/modifier querying.
- **Important symbols/config:** `_cogl_drivers` preference list, `COGL_DRIVER` env override, explicit driver override API, dynamic GL lib loading (`g_module_open`), winsys vfunc dispatch.
- **Dependencies:** GObject, GIO errors, winsys class vfuncs, driver subclasses (GL3/GLES2/NOP).
- **Integration role:** Root object that binds chosen graphics driver to platform winsys before creating displays/contexts.
- **Risks:** Ownership contracts are subtle (`set_custom_winsys`/winsys data setters don’t ref/cleanup previous payload immediately); misuses can leak or double-own.
- **Study notes:** Connection order matters: driver chosen first so EGL/GL symbol availability is correct before winsys connect.

### `sources/desktop/mutter/cogl/cogl/cogl-renderer.h`
- **Purpose:** Public renderer API and driver-selection contract.
- **Important symbols/config:** `CoglRenderer` type, `CoglDriverId` enum, connect/select/get APIs, dma-buf/modifier APIs, winsys data/custom winsys APIs.
- **Dependencies:** pixel formats, winsys types, GObject.
- **Integration role:** Entry point for backend selection and capability discovery before display/context creation.
- **Risks:** Some APIs imply preconditions (connected/unconnected states) but rely on caller discipline.
- **Study notes:** Defaults favor automatic selection; explicit driver forcing is mainly for diagnostics/testing.

### `sources/desktop/mutter/cogl/cogl/cogl-sampler-cache-private.h`
- **Purpose:** Private sampler-state cache API and key struct.
- **Important symbols/config:** `CoglSamplerCacheEntry` (`sampler_object`, filters, wrap modes), wrap-mode enum mirroring GL enums plus `AUTOMATIC`.
- **Dependencies:** Cogl GL header, context; defines missing GLES constants if absent.
- **Integration role:** Deduplicates sampler objects and exposes immutable-ish state handles for pipelines.
- **Risks:** Enum values intentionally synchronized with pipeline wrap enum; drift would break zero-conversion assumption.
- **Study notes:** `GL_ALWAYS` is reused as sentinel for `AUTOMATIC` (non-clashing, but non-obvious).

### `sources/desktop/mutter/cogl/cogl/cogl-sampler-cache.c`
- **Purpose:** Two-level sampler cache implementation (Cogl-visible state vs canonical GL state).
- **Important symbols/config:** hash/equality pairs for Cogl and GL semantics; canonicalization maps `AUTOMATIC` to `CLAMP_TO_EDGE`; update APIs return canonical entry pointers.
- **Dependencies:** GLib hash tables, context->driver vfuncs (`sampler_init/free`), Cogl util hash functions.
- **Integration role:** Ensures pipeline state comparisons can use pointer identity while minimizing GL sampler object count.
- **Risks:** Not thread-safe; relies on context/driver lifetime correctness since cache stores raw context pointer.
- **Study notes:** Distinct hash tables are key design: preserve API-level distinctions while reusing identical GL objects.

### `sources/desktop/mutter/cogl/cogl/cogl-scanout.c`
- **Purpose:** Implements scanout abstraction and `CoglScanoutBuffer` interface plumbing.
- **Important symbols/config:** `CoglScanout` object (buffer + src/dst rects), `scanout-failed` signal, interface dispatch for copy/width/height.
- **Dependencies:** GObject interface/type system, framebuffer/onscreen types, `graphene_rect_t`, `MtkRectangle`.
- **Integration role:** Represents direct scanout candidates and fallback copy path coordination.
- **Risks:** Constructor stores `scanout_buffer` directly and finalize unrefs it; callers must match implied ownership transfer correctly.
- **Study notes:** Default src rect lazily maps to full buffer size when unset.

### `sources/desktop/mutter/cogl/cogl/cogl-scanout.h`
- **Purpose:** Public API for scanout object and scanout-buffer interface.
- **Important symbols/config:** `CoglScanout`, `CoglScanoutBufferInterface` vfuncs (`copy_to_framebuffer`, `get_width`, `get_height`), rect getters/setters, failure notifier.
- **Dependencies:** framebuffer, onscreen, Cogl types, MTK.
- **Integration role:** Backend-agnostic contract for zero-copy presentation paths.
- **Risks:** Interface vfuncs are required by convention; missing implementations will fail at runtime.
- **Study notes:** API exposes both source crop (`graphene_rect_t`) and destination placement (`MtkRectangle`).

### `sources/desktop/mutter/cogl/cogl/cogl-snippet-private.h`
- **Purpose:** Internal details for shader snippet object and hook-band constants.
- **Important symbols/config:** hook band constants (`COGL_SNIPPET_HOOK_BAND_SIZE`, first hook offsets), full `struct _CoglSnippet`, immutability helper, capability query helper.
- **Dependencies:** GLib, public snippet header.
- **Integration role:** Supports shader codegen ordering/grouping and snippet lifecycle control.
- **Risks:** Hook-offset constants must remain aligned with public `CoglSnippetHook` enum values.
- **Study notes:** Capability tagging (`domain`,`capability`) enables optional feature gating for snippets.

### `sources/desktop/mutter/cogl/cogl/cogl-snippet.c`
- **Purpose:** GObject implementation for mutable-then-immutable shader snippets.
- **Important symbols/config:** setters/getters for `declarations/pre/replace/post`; `_cogl_snippet_modify` guard; `_cogl_snippet_make_immutable`; capability set/get.
- **Dependencies:** GLib/GObject, private snippet struct.
- **Integration role:** Stores user GLSL fragments consumed later by pipeline shader generation.
- **Risks:** Post-attach mutation is silently ignored except warning; callers may think updates applied when they are not.
- **Study notes:** `set_capability` permits one-time assignment only (`g_return_if_fail (!capability_domain)`).

### `sources/desktop/mutter/cogl/cogl/cogl-snippet.h`
- **Purpose:** Public API/docs for shader snippet hooks and semantics.
- **Important symbols/config:** `CoglSnippet` type, `CoglSnippetHook` enum, constructors and source-section setters/getters, capability setter.
- **Dependencies:** GObject and broader pipeline API expectations.
- **Integration role:** Main extension point for injecting GLSL into Cogl-generated shaders at controlled hook points.
- **Risks:** Extensive flexibility means shader portability/correctness is caller responsibility; global declarations can collide.
- **Study notes:** Docs define ordering semantics (`pre` reverse order, `post` forward order, `replace` suppresses earlier same-hook code).

### `sources/desktop/mutter/cogl/cogl/cogl-soft-float.c`
- **Purpose:** Modified Berkeley SoftFloat-based implementations of select FP operations with round-toward-zero behavior.
- **Important symbols/config:** endian/indexing macros, helper shift/jam/multiword arithmetic primitives, exported ops (`cogl_double_add/sub/mul/fma_rtz`, `cogl_float_fma_rtz`, conversion helpers).
- **Dependencies:** `cogl-soft-float.h`, GLib byte-order macros, compiler builtins (`__builtin_clz*`), fixed-width ints.
- **Integration role:** Deterministic software FP fallback/utility for conversions and math paths needing explicit RTZ semantics.
- **Risks:** Low-level bit math is correctness-critical; any deviation from SoftFloat assumptions can introduce subtle numeric bugs.
- **Study notes:** Code intentionally simplifies IEEE edge handling (flags/signaling behavior not fully modeled), focusing on practical NaN/Inf/zero cases.

### `sources/desktop/mutter/cogl/cogl/cogl-soft-float.h`
- **Purpose:** Public declarations for software floating-point helper operations.
- **Important symbols/config:** prototypes for RTZ double ops, float FMA, double->float conversion with selectable rounding, float->half conversion.
- **Dependencies:** GLib (`gboolean`), stdint.
- **Integration role:** Thin API surface exposing deterministic numeric helpers to other Cogl modules.
- **Risks:** Naming mixes strict RTZ and configurable rounding (`cogl_double_to_f32`), so callers must choose intentionally.
- **Study notes:** Header explicitly documents provenance and modification from SoftFloat 3e.

