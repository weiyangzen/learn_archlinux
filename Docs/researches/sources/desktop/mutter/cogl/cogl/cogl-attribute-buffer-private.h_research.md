# Research: sources/desktop/mutter/cogl/cogl/cogl-attribute-buffer-private.h

Source group: `group-011543-87b86041fd23`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/mutter/cogl/cogl/cogl-atlas-private.h`
- **Purpose:** Private `CoglAtlas` object layout and internal helpers for atlas rectangle removal/copy.
- **Important symbols/config:** `struct _CoglAtlas` fields (`map`, `texture`, `texture_format`, `flags`, pre/post reorganize `GHookList`s), `_cogl_atlas_remove`, `_cogl_atlas_copy_rectangle`.
- **Dependencies:** `CoglRectangleMap`, `CoglContext`, `CoglTexture`, `MtkRectangle`, GObject/hooks.
- **Integration role:** Shared internal contract used by atlas manager and atlas-texture layer during packing/migration.
- **Risks:** Private struct coupling is tight; field changes ripple across atlas/texture internals.
- **Study notes:** Track lifecycle of `map`/`texture` and hook invocation ordering.

## `sources/desktop/mutter/cogl/cogl/cogl-atlas-texture-private.h`
- **Purpose:** Private instance/class definitions for atlas-backed texture wrapper.
- **Important symbols/config:** `internal_format`, `rectangle` (includes 1px border), owning `atlas` ref, `sub_texture` (atlas subtexture or migrated standalone texture).
- **Dependencies:** `CoglTexture` inheritance, `CoglAtlas`, `MtkRectangle`.
- **Integration role:** Bridge between public `CoglTexture` API and atlas allocation/migration machinery.
- **Risks:** Dual-state (`in atlas` vs `migrated out`) requires careful invariants.
- **Study notes:** Border semantics (`+1/-2`) are central to sampling correctness.

## `sources/desktop/mutter/cogl/cogl/cogl-atlas-texture.c`
- **Purpose:** Full implementation of atlas texture behavior (allocation, upload, migration, draw-time forwarding).
- **Important symbols/config:**  
  - Allocation path: `allocate_space`, `allocate_with_size`, `allocate_from_bitmap`.  
  - Migration path: `_cogl_atlas_texture_migrate_out_of_atlas`, `_cogl_atlas_copy_rectangle`.  
  - Reorg callbacks: pre/post hooks, storage-change notifications.  
  - Border upload logic: `_cogl_atlas_texture_set_region_with_border`.
- **Dependencies:** `cogl-atlas`, `cogl-sub-texture`, texture driver/gl private APIs, journal/flush paths, bitmap conversion.
- **Integration role:** Makes atlas textures mostly transparent to rendering pipeline by delegating virtual texture ops to `sub_texture`.
- **Risks:**  
  - Silent failure when migration copy fails (OOM etc.) may leave degraded/ambiguous behavior.  
  - Frequent atlas reorganize/flush can stall rendering.  
  - State-sensitive object refs around reorganization are complex.
- **Study notes:** Follow when mipmaps/non-quad rendering trigger forced de-atlasing; inspect premult handling via upload format override.

## `sources/desktop/mutter/cogl/cogl/cogl-atlas-texture.h`
- **Purpose:** Public API for creating atlas textures and context-level reorganize callbacks.
- **Important symbols/config:** `cogl_atlas_texture_new_with_size`, `cogl_atlas_texture_new_from_bitmap`, callback add/remove APIs.
- **Dependencies:** Public `CoglContext`, `CoglTexture`, GLib type system.
- **Integration role:** Entry point for app code to use shared context atlases with lazy allocation.
- **Risks:** API docs mention limitations but callers may miss migration side effects.
- **Study notes:** Public semantics are “meta texture”; actual storage may move over time.

## `sources/desktop/mutter/cogl/cogl/cogl-atlas.c`
- **Purpose:** Atlas manager: reserve space, repack/resize atlases, migrate texture contents, maintain hooks.
- **Important symbols/config:**  
  - `cogl_atlas_reserve_space` (core packing/reorg path).  
  - `_cogl_atlas_create_map`, `_cogl_atlas_get_initial_size`, `_cogl_atlas_migrate`.  
  - Flags: `COGL_ATLAS_CLEAR_TEXTURE`, `COGL_ATLAS_DISABLE_MIGRATION`.
- **Dependencies:** Rectangle map, texture2d/sliced, blit subsystem, GL driver capability checks.
- **Integration role:** Central allocator for shared atlas textures in a `CoglContext`.
- **Risks:**  
  - Potential hook allocation mismatch in `cogl_atlas_add_reorganize_callback` (allocates from opposite hook list before prepend).  
  - Full repacks imply global flush-sensitive behavior.
- **Study notes:** Waste threshold heuristic (`~6%`) influences when atlas grows vs repacks.

## `sources/desktop/mutter/cogl/cogl/cogl-atlas.h`
- **Purpose:** Public atlas object API (mostly internal-facing in practice).
- **Important symbols/config:** `CoglAtlasUpdatePositionCallback`, `CoglAtlasFlags`, `cogl_atlas_new`, `cogl_atlas_reserve_space`, reorganize callback registration.
- **Dependencies:** `CoglTexture`, `MtkRectangle`, GObject.
- **Integration role:** Low-level atlas primitive consumed by atlas-texture implementation.
- **Risks:** Limited API surface exposes behavior via callbacks; misuse can break position sync.
- **Study notes:** Callback contract is key: atlas clients must handle texture/rect changes immediately.

## `sources/desktop/mutter/cogl/cogl/cogl-attribute-buffer-private.h`
- **Purpose:** Private type layout for attribute buffer (thin subclass of `CoglBuffer`).
- **Important symbols/config:** `struct _CoglAttributeBuffer` with only `CoglBuffer` parent.
- **Dependencies:** `cogl-buffer-private.h`.
- **Integration role:** Type marker for vertex attribute storage.
- **Risks:** Minimal; behavior inherited from base buffer implementation.
- **Study notes:** Most logic lives in generic buffer/driver code, not here.

## `sources/desktop/mutter/cogl/cogl/cogl-attribute-buffer.c`
- **Purpose:** Constructors for attribute buffers with driver-backed impl.
- **Important symbols/config:** `cogl_attribute_buffer_new_with_size`, `cogl_attribute_buffer_new`.
- **Dependencies:** `CoglContext` driver factory (`cogl_driver_create_buffer_impl`), `cogl_buffer_set_data`.
- **Integration role:** Standard creation path for VBO-style attribute data containers.
- **Risks:** `cogl_attribute_buffer_new` intentionally abort-on-error style (no `GError`).
- **Study notes:** Distinguish “alloc descriptor now” vs actual GPU storage allocation on first upload/map.

## `sources/desktop/mutter/cogl/cogl/cogl-attribute-buffer.h`
- **Purpose:** Public API and docs for attribute buffer creation.
- **Important symbols/config:** Type macros, constructor docs, ownership/error semantics.
- **Dependencies:** `CoglContext`, GLib types.
- **Integration role:** User-facing vertex attribute data container API.
- **Risks:** Historical allowance of `NULL` data kept for 1.x compatibility.
- **Study notes:** Emphasizes non-NULL return assumption and deferred allocation model.

## `sources/desktop/mutter/cogl/cogl/cogl-attribute-private.h`
- **Purpose:** Internal attribute metadata/state and draw-flush interfaces.
- **Important symbols/config:**  
  - `CoglAttributeNameID/State`.  
  - `struct _CoglAttribute` layout.  
  - `CoglDrawFlags` affecting validation/flush behavior.  
  - `_cogl_flush_attributes_state`.
- **Dependencies:** Pipeline/framebuffer internals, attribute buffer, context.
- **Integration role:** Connects attribute descriptors to pipeline validation and backend draw submission.
- **Risks:** Draw flags can bypass safeguards; internal-only correctness-critical API.
- **Study notes:** Builtin attribute name indexing (`COGL_ATTRIBUTE_COLOR_NAME_INDEX`) is global contract.

## `sources/desktop/mutter/cogl/cogl/cogl-attribute.c`
- **Purpose:** Attribute object implementation: name registration/validation and draw-state flush path.
- **Important symbols/config:**  
  - `validate_cogl_attribute_name`, `_cogl_attribute_register_attribute_name`.  
  - `cogl_attribute_new`, normalization defaults.  
  - `validate_layer_cb` and `_cogl_flush_attributes_state`.
- **Dependencies:** Context hash/arrays for attribute names, pipeline layers, textures/journal/framebuffer, driver flush vfunc.
- **Integration role:** Front-loads attribute semantic checks and ensures texture layers are render-safe before non-quad draws.
- **Risks:**  
  - Invalid names/components produce runtime warnings/NULL.  
  - Layer validation may disable layers when repeat/hardware constraints fail.
- **Study notes:** Non-quad drawing can force atlas texture migration via `ensure_non_quad_rendering`.

## `sources/desktop/mutter/cogl/cogl/cogl-attribute.h`
- **Purpose:** Public attribute declaration API for vertex layout.
- **Important symbols/config:** `cogl_attribute_new`, `cogl_attribute_set_normalized`, `cogl_attribute_get_buffer`; builtin attribute naming conventions.
- **Dependencies:** Attribute buffer and index APIs.
- **Integration role:** User-facing mapping from CPU/GPU vertex data layout to shader attributes.
- **Risks:** Wrong `stride/offset/components/type` silently causes rendering corruption.
- **Study notes:** Docs are detailed; treat them as the canonical layout contract.

## `sources/desktop/mutter/cogl/cogl/cogl-bitmap-conversion.c`
- **Purpose:** Pixel format conversion, pack/unpack pipelines, premult/unpremult transforms, upload-format preparation.
- **Important symbols/config:**  
  - Multi-medium conversion (`MEDIUM_TYPE_8/16/FLOAT`).  
  - Template-generated `_cogl_unpack_*` / `_cogl_pack_*` usage.  
  - `_cogl_bitmap_convert_for_upload` with driver capability branching.  
  - SSE2 premultiply fast path for RGBA8-like formats.
- **Dependencies:** GL driver feature checks, half-float helpers, bitmap map/unmap, texture premult rules.
- **Integration role:** Core CPU-side format compatibility layer feeding texture uploads and bitmap ops.
- **Risks:**  
  - Apparent loop-pointer increment omissions in 16-bit/float premult/unpremult span helpers (worth verification).  
  - Architecture-specific SSE inline asm path adds portability/debug complexity.
- **Study notes:** Understand two-stage strategy: prefer driver/native conversion, fallback to Cogl CPU conversion.

## `sources/desktop/mutter/cogl/cogl/cogl-bitmap-packing.h`
- **Purpose:** Macro-template implementation of exhaustive pack/unpack conversions between many `CoglPixelFormat` variants and RGBA intermediates.
- **Important symbols/config:** Format-specific `G_PASTE(_cogl_unpack_* / _cogl_pack_*)`, shared macro contracts (`UNPACK_*`, `PACK_*`, `component_type`).
- **Dependencies:** Included multiple times with different macro definitions by conversion module.
- **Integration role:** Generated inner loops for pixel conversion paths.
- **Risks:** Large switch/macro surface is easy to regress and hard to unit-test exhaustively.
- **Study notes:** Read with the including file (`cogl-bitmap-conversion.c`) to understand actual instantiated variants.

## `sources/desktop/mutter/cogl/cogl/cogl-bitmap-private.h`
- **Purpose:** Private bitmap struct and internal bitmap utility APIs.
- **Important symbols/config:** `struct _CoglBitmap` fields (`data`, `shared_bmp`, `buffer`, map/bound flags), conversion/copy/map helpers.
- **Dependencies:** `CoglBuffer`, `CoglContext`, pixel format.
- **Integration role:** Internal bridge between CPU memory, pixel buffers, and texture upload pipeline.
- **Risks:** Shared/redirected mapping model requires strict map/unmap discipline.
- **Study notes:** `shared_bmp` semantics are used by atlas upload path to override premult interpretation without copying data.

## `sources/desktop/mutter/cogl/cogl/cogl-bitmap.c`
- **Purpose:** Bitmap object lifecycle, constructors, map/unmap, copy/subregion copy, premult-status conversion glue.
- **Important symbols/config:**  
  - Constructors: `new_for_data`, `new_with_size`, `new_from_buffer`, `_new_with_malloc_buffer`, `_new_shared`.  
  - `_cogl_bitmap_map` redirects through `shared_bmp` and can map underlying `CoglBuffer`.
- **Dependencies:** Buffer internals, pixel buffer, context, conversion helpers.
- **Integration role:** Primary bitmap data container implementation consumed by textures and conversions.
- **Risks:**  
  - Asserts on dispose if still mapped/bound.  
  - Mapping shared bitmaps recursively depends on correct owner lifetime.
- **Study notes:** `cogl_bitmap_new_for_data` takes ownership semantics through object qdata free hook in malloc-backed path.

## `sources/desktop/mutter/cogl/cogl/cogl-bitmap.h`
- **Purpose:** Public bitmap API for CPU-side image representation and buffer-backed bitmaps.
- **Important symbols/config:** Creation APIs (`new_from_buffer`, `new_with_size`, `new_for_data`) and getters.
- **Dependencies:** Context, buffer, pixel buffer/format APIs.
- **Integration role:** Entry point for staging image data before texture upload/readback.
- **Risks:** Caller must respect rowstride; misuse causes memory corruption or visual artifacts.
- **Study notes:** API explicitly supports zero-copy style workflows via pixel buffers.

## `sources/desktop/mutter/cogl/cogl/cogl-bitmask.c`
- **Purpose:** Dynamic bitmask implementation with small-bitset inline encoding and array fallback.
- **Important symbols/config:**  
  - Inline vs array representation helpers (`_cogl_bitmask_has_array`, convert-to-array path).  
  - Set/xor/range/popcount/foreach operations.
- **Dependencies:** GLib `GArray`, `cogl-flags` iteration macros.
- **Integration role:** Utility container for variable-sized flag sets throughout Cogl internals.
- **Risks:**  
  - Bit-level correctness is subtle; `_cogl_bitmask_set_range_in_array` clear path looks suspicious (only clears one bit in top word).  
  - Pointer-tagging assumptions depend on alignment/platform constraints.
- **Study notes:** Compile-time assert ensures `unsigned long` fits pointer width.

## `sources/desktop/mutter/cogl/cogl/cogl-bitmask.h`
- **Purpose:** Public/internal header for bitmask type, inline fast-path ops, and API declarations.
- **Important symbols/config:** Tagged-pointer encoding macros, `COGL_BITMASK_MAX_DIRECT_BITS`, inline `_get/_set/_set_range/_destroy/_popcount`.
- **Dependencies:** GLib, `cogl-util`.
- **Integration role:** Defines ABI/semantics for all bitmask consumers.
- **Risks:** Heavy macro/inlines can hide representation pitfalls in debugging.
- **Study notes:** Direct representation keeps zero-allocation path for small bitsets.

## `sources/desktop/mutter/cogl/cogl/cogl-blend-string.c`
- **Purpose:** Parser/compiler for Cogl blend/texture-combine DSL strings into structured statements.
- **Important symbols/config:**  
  - Parser FSMs (`ParserState`, `ParserArgState`).  
  - Source/function tables per context.  
  - `_cogl_blend_string_compile`, `_cogl_blend_string_split_rgba_statement`.  
  - Validation routines for blend vs tex-combine constraints.
- **Dependencies:** Context debug flags, GLib error/reporting, parser structs from header.
- **Integration role:** Converts textual blend specs into validated internal representation used by pipeline setup.
- **Risks:** Hand-rolled parser is fragile; subtle syntax/compat edge cases can miscompile or reject valid intent.
- **Study notes:** Validation intentionally enforces strict blend argument ordering (`SRC_COLOR`, `DST_COLOR`) for blending context.

## `sources/desktop/mutter/cogl/cogl/cogl-blend-string.h`
- **Purpose:** Data model and API for blend-string parsing output and errors.
- **Important symbols/config:** Enums for context/channel/source/function/error, structs for source/factor/argument/statement, compile/split APIs.
- **Dependencies:** GLib types.
- **Integration role:** Shared contract between parser and rendering/pipeline consumers.
- **Risks:** Enum ordering impacts debug stringify assumptions (noted in comments).
- **Study notes:** Statement model supports up to two statements (RGB + A separation) and up to 3 args/function.

