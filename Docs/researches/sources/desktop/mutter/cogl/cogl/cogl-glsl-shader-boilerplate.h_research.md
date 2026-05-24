# Research: sources/desktop/mutter/cogl/cogl/cogl-glsl-shader-boilerplate.h

Source group: `group-011545-008838a631a2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/mutter/cogl/cogl/cogl-framebuffer-private.h`
- **Purpose:** Internal framebuffer contract for Cogl; defines private state bits, driver config, and non-public helpers used by journal/driver/context code.
- **Important symbols/config:** `CoglFramebufferDriverConfig` (`FBO` vs `BACK`, `disable_depth_and_stencil`), ordered `CoglFramebufferStateIndex` (flush order is significant), bitmask `CoglFramebufferState`, private read flag `COGL_READ_PIXELS_NO_FLIP`.
- **Dependencies:** Driver abstraction (`cogl-framebuffer-driver.h`), matrix stack internals, journal internals, clip stack, attributes, winsys.
- **Integration role:** Bridge layer between high-level framebuffer API and low-level draw/read/flush operations; exposes hooks used by journal flush paths and driver backends.
- **Risks:** Reordering `CoglFramebufferStateIndex` can cause incorrect flush sequencing (clip before matrices is required); private flags mixed with public read flags can be misused if not masked carefully.
- **Study notes:** Track callers of `_cogl_framebuffer_compare`, `_cogl_framebuffer_flush_journal`, and `_cogl_framebuffer_read_pixels_into_bitmap` to understand state lifetime and fast paths.

## FILE: `sources/desktop/mutter/cogl/cogl/cogl-framebuffer.c`
- **Purpose:** Core implementation of `CoglFramebuffer` lifecycle, state tracking, clear/read/blit/draw helpers, matrix/clip/viewport control.
- **Important symbols/config:** `CoglFramebufferPrivate` (context/driver/journal/deps/clear tracking), `DESTROY` signal, lazy allocation via `ensure_size_initialized`, `depth_buffer_clear_needed`, `clear_clip_dirty`.
- **Dependencies:** Cogl context/driver/pipeline/journal/clip/matrix subsystems; GL driver path (`glBlitFramebuffer`); Graphene matrices.
- **Integration role:** Central orchestration point that synchronizes journal batching, framebuffer state flush, driver IO, and API-visible framebuffer behavior.
- **Risks:**  
  - Journal/state interactions are delicate (many operations must flush before state mutation).  
  - Clear optimization correctness depends on strict clip/color/depth conditions.  
  - Dependency graph uses recursive cycle check (`find_cycle`); deep chains could be costly.  
  - Blit path manually overrides clip/scissor state and must re-mark state dirty.
- **Study notes:** Follow `cogl_framebuffer_clear4f`, `_cogl_framebuffer_read_pixels_into_bitmap`, and `cogl_framebuffer_blit` together; these are key for correctness/perf tradeoffs.

## FILE: `sources/desktop/mutter/cogl/cogl/cogl-framebuffer.h`
- **Purpose:** Public framebuffer API and docs for allocation, viewport/matrix/clip control, drawing, readback, blit, and sync.
- **Important symbols/config:** Derivable type `CoglFramebufferClass` with vfuncs `allocate` and `is_y_flipped`; public error domain `COGL_FRAMEBUFFER_ERROR`.
- **Dependencies:** Public Cogl types (`Pipeline`, `Indices`, `Bitmap`, `Texture`), `graphene`, `mtk`, GObject.
- **Integration role:** API boundary consumed by Clutter/Mutter and apps; maps to internal machinery in `cogl-framebuffer.c`.
- **Risks:** Public contract around orientation, premultiplication, and clip/scissor behavior must match backend behavior exactly.
- **Study notes:** The docs are unusually detailed and explain many non-obvious semantics (blit orientation, read-pixel premult behavior, discard semantics).

## FILE: `sources/desktop/mutter/cogl/cogl/cogl-gl-header.h`
- **Purpose:** Build-time GL/GLES include shim with compile guards.
- **Important symbols/config:** `HAVE_GL` vs `HAVE_GLES2`; fallback typedef `GLeglImageOES` if absent.
- **Dependencies:** `config.h`, platform GL headers.
- **Integration role:** Normalizes graphics API includes for internal Cogl compilation units.
- **Risks:** Wrong feature macro configuration can silently pull wrong GL API family.
- **Study notes:** Check build system definitions (`HAVE_GL`, `HAVE_GLES2`) when diagnosing platform compile issues.

## FILE: `sources/desktop/mutter/cogl/cogl/cogl-glib-source.c`
- **Purpose:** Custom `GSource` that drives Cogl renderer idle closure processing in GLib main loop.
- **Important symbols/config:** `CoglGLibSource` (`renderer`, `expiration_time`), `prepare/check/dispatch` funcs, named source `"[mutter] Cogl"`.
- **Dependencies:** `CoglRenderer` private idle-closure list, GLib source API.
- **Integration role:** Event-loop bridge so Cogl internal deferred work runs under main context scheduling.
- **Risks:** `prepare` uses `*timeout = 999 / 1000` (integer 0), which may cause immediate re-dispatch behavior if intentional assumptions change.
- **Study notes:** Confirm expected cadence/CPU behavior in runtime tracing; this source is easy to overlook during idle-loop debugging.

## FILE: `sources/desktop/mutter/cogl/cogl/cogl-glib-source.h`
- **Purpose:** Public declaration for creating the Cogl GLib `GSource`.
- **Important symbols/config:** `cogl_glib_source_new(renderer, priority)`.
- **Dependencies:** GLib, `CoglRenderer` type via `cogl-context.h`.
- **Integration role:** API entry used by embedding code to attach Cogl processing into main loop.
- **Risks:** Inclusion guard enforces only `<cogl/cogl.h>` inclusion path.
- **Study notes:** Pair with `.c` for lifecycle; this API creates source but caller must attach/destroy.

## FILE: `sources/desktop/mutter/cogl/cogl/cogl-glsl-shader-boilerplate.h`
- **Purpose:** String macro boilerplate for generated GLSL snippets (uniforms/attributes/varyings aliases).
- **Important symbols/config:** `_COGL_COMMON_SHADER_BOILERPLATE`, vertex/fragment boilerplate macros, fallback macros remapping `attribute`/`varying` for newer GLSL syntax.
- **Dependencies:** GLSL compiler behavior assumptions.
- **Integration role:** Shared injected shader prelude used by pipeline/shader generation code.
- **Risks:** Macro/string drift can break shader compatibility across GL/GLES versions; depends on optimizer removing unused declarations.
- **Study notes:** Useful when debugging generated shader source mismatches or varying/attribute naming issues.

## FILE: `sources/desktop/mutter/cogl/cogl/cogl-graphene.c`
- **Purpose:** Utility transforms/projects point arrays using Graphene matrices with stride-aware input/output.
- **Important symbols/config:** `cogl_graphene_matrix_transform_points`, `cogl_graphene_matrix_project_points_f3`, helper row-transpose path (`init_matrix_rows`).
- **Dependencies:** Graphene matrix/vector ops, GLib assertions.
- **Integration role:** Used by journal/software transform and other math paths needing bulk vertex transforms.
- **Risks:** Caller must supply correct `n_components`, strides, and output buffer layout; incorrect stride causes memory corruption.
- **Study notes:** Distinguish “transform to 3D output” vs “project to homogeneous 4D”; both are used in rendering math but not interchangeable.

## FILE: `sources/desktop/mutter/cogl/cogl/cogl-graphene.h`
- **Purpose:** Public API for Cogl/Graphene point transform and projection helpers.
- **Important symbols/config:** Three exported functions for single-point projection, bulk transform, bulk projection.
- **Dependencies:** Graphene, Cogl public macros/types.
- **Integration role:** Reusable math API exposed to higher-level rendering code.
- **Risks:** API permits in-place operation; stride mistakes are the main hazard.
- **Study notes:** Header examples clarify mixed-struct stride usage; good reference for safe call patterns.

## FILE: `sources/desktop/mutter/cogl/cogl/cogl-half-float.c`
- **Purpose:** Float16/float32 conversion routines (Mesa-derived), including rounding modes and utility conversions.
- **Important symbols/config:** `cogl_float_to_half_slow` (round-to-nearest-even), `cogl_half_to_float_slow`, `cogl_half_to_unorm8`, `cogl_uint16_div_64k_to_half`.
- **Dependencies:** SSE intrinsics for fast rounding helper when available; math and soft-float support.
- **Integration role:** Numeric conversion backend for pixel/shader/format processing where fp16 is needed.
- **Risks:** Precision/rounding edge cases (NaN payload handling, denorm behavior) are subtle and correctness-critical.
- **Study notes:** The comments explain why RTNE behavior mirrors GPU hardware; important for CPU/GPU constant-folding consistency.

## FILE: `sources/desktop/mutter/cogl/cogl/cogl-half-float.h`
- **Purpose:** Public inline/front-door half-float API with runtime CPU-capability fast path.
- **Important symbols/config:** `FP16_ONE`, `FP16_ZERO`, inline `cogl_float_to_half`, `cogl_half_to_float`, `cogl_float_to_float16_rtz`, `cogl_half_is_negative`.
- **Dependencies:** CPU caps (`COGL_CPU_CAP_F16C`), x86 intrinsics/inline asm, slow-path functions.
- **Integration role:** Chooses optimal conversion path per machine while preserving API semantics.
- **Risks:** Inline asm/intrinsic path is architecture-specific; must stay consistent with slow-path rounding behavior.
- **Study notes:** Compare RTZ vs RTNE APIs when auditing format conversion correctness.

## FILE: `sources/desktop/mutter/cogl/cogl/cogl-index-buffer-private.h`
- **Purpose:** Private struct declarations for `CoglIndexBuffer` inheriting `CoglBuffer`.
- **Important symbols/config:** Minimal subclass layout (`parent_instance` only).
- **Dependencies:** `cogl-buffer-private.h`.
- **Integration role:** Internal type plumbing for index-buffer objects.
- **Risks:** Low; mostly ABI/layout sensitivity for GObject subclassing.
- **Study notes:** Behavior is implemented in base `CoglBuffer`; this file is structural.

## FILE: `sources/desktop/mutter/cogl/cogl/cogl-index-buffer.c`
- **Purpose:** `CoglIndexBuffer` type implementation and constructor.
- **Important symbols/config:** `cogl_index_buffer_new(context, bytes)` sets default bind target to `INDEX_BUFFER`, static update hint, driver-created impl.
- **Dependencies:** Cogl context/driver buffer implementation factory.
- **Integration role:** Allocates GPU-side index storage consumed by `CoglIndices` and draw calls.
- **Risks:** Allocation/update hints impact perf; wrong target/hint would degrade driver behavior.
- **Study notes:** Constructor is thin; real behavior inherits from generic buffer object.

## FILE: `sources/desktop/mutter/cogl/cogl/cogl-index-buffer.h`
- **Purpose:** Public API/type macros for index buffers.
- **Important symbols/config:** GObject-style macros, `cogl_index_buffer_new`.
- **Dependencies:** `CoglContext`, GObject.
- **Integration role:** User-facing entry for allocating index data storage.
- **Risks:** Legacy macro-style type declarations imply older API patterns; include guards enforce central header use.
- **Study notes:** Pairs with generic `cogl_buffer_*` APIs for data upload/map.

## FILE: `sources/desktop/mutter/cogl/cogl/cogl-indices-private.h`
- **Purpose:** Internal `CoglIndices` object layout and helper declaration.
- **Important symbols/config:** Fields `buffer` and `type`; `cogl_indices_type_get_size`.
- **Dependencies:** Private index-buffer type, public Cogl type enums.
- **Integration role:** Glue object describing index type + storage for indexed drawing.
- **Risks:** Type-size mapping must stay exhaustive with `CoglIndicesType`.
- **Study notes:** Keep in sync with public enum additions.

## FILE: `sources/desktop/mutter/cogl/cogl/cogl-indices.c`
- **Purpose:** `CoglIndices` implementation, creation from raw index data, and rectangle-index cache generation in context.
- **Important symbols/config:** `cogl_indices_new`, getters, `cogl_context_get_rectangle_indices` with byte/short cached buffers and growth strategy.
- **Dependencies:** `CoglIndexBuffer`, `CoglBuffer` upload path, context-level caches.
- **Integration role:** Provides reusable indexed-geometry metadata and fast quad index reuse for batching.
- **Risks:** Cache growth/replacement logic must manage refs correctly; threshold logic determines index type and perf.
- **Study notes:** Rectangle index cache is a key primitive for journal quad flushing.

## FILE: `sources/desktop/mutter/cogl/cogl/cogl-indices.h`
- **Purpose:** Public `CoglIndices` API for indexed drawing metadata.
- **Important symbols/config:** Final type declaration, constructor from raw data, buffer/type accessors.
- **Dependencies:** `CoglIndexBuffer`, GObject.
- **Integration role:** Public abstraction separating index interpretation from vertex buffers.
- **Risks:** User must ensure index data length/type match draw calls.
- **Study notes:** Doc block gives strong rationale for indices and mentions reusable rectangle indices utility.

## FILE: `sources/desktop/mutter/cogl/cogl/cogl-journal-private.h`
- **Purpose:** Internal journal data structures and APIs for deferred quad batching/flushing.
- **Important symbols/config:** `CoglJournal` fields (`entries`, `vertices`, VBO pool, `fast_read_pixel_count`), `COGL_JOURNAL_VBO_POOL_SIZE`, `CoglJournalEntry` layout.
- **Dependencies:** Framebuffer, pipeline, clip stack, texture, attribute buffer types.
- **Integration role:** Core batching mechanism between draw API calls and driver submissions.
- **Risks:** Circular framebuffer/journal reference requires careful flush/dispose handling.
- **Study notes:** Understanding entry layout and VBO pool usage is essential for rendering performance work.

## FILE: `sources/desktop/mutter/cogl/cogl/cogl-journal.c`
- **Purpose:** Full journal engine: log quads, batch by state, optional software clipping/transform, upload vertices, issue draw calls, fast read-pixel heuristic.
- **Important symbols/config:** Multi-stage batching (`viewport`→`dither`→`clip`→`stride/layers`→`pipeline`→`modelview`), `COGL_JOURNAL_HARDWARE_CLIP_THRESHOLD`, software transform/clip debug flags.
- **Dependencies:** Framebuffer/context/pipeline/clip/matrix/attribute/index subsystems plus Graphene math and GL profiling/debug infrastructure.
- **Integration role:** Performance-critical heart of Cogl’s immediate-style API, minimizing state changes and draw calls.
- **Risks:**  
  - Very stateful and order-dependent; small changes can break correctness or batching.  
  - Fast read-pixel path assumes simple opaque-color scenes.  
  - Complex clip/modelview logic is fragile.  
  - Potential suspicious cast in clipping helper (`CoglClipStackRect *rect_entry = (CoglClipStackRect *)entry`) deserves audit.
- **Study notes:** Start from `_cogl_journal_log_quad` and `_cogl_journal_flush`; then inspect software clip path and fast read-pixel path separately.

## FILE: `sources/desktop/mutter/cogl/cogl/cogl-list.c`
- **Purpose:** Minimal intrusive doubly-linked list utilities (Wayland-style).
- **Important symbols/config:** `_cogl_list_init/insert/remove/empty/insert_list`.
- **Dependencies:** `cogl-list.h` struct definitions.
- **Integration role:** Lightweight internal container used in hot/internal subsystems (e.g., idle closure list handling).
- **Risks:** Intrusive list requires strict lifetime discipline; removing non-linked nodes or double-removes can corrupt pointers.
- **Study notes:** Semantics mirror classic circular sentinel list; good to treat as low-level primitive with no safety checks.

