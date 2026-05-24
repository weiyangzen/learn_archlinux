# Research: sources/desktop/mutter/clutter/clutter/pango/clutter-text-accessible-private.h

Source group: `group-011540-9a0384b8b13f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/mutter/clutter/clutter/pango/clutter-actor-pango.h`
- **Purpose:** Public Clutter API for getting/creating `PangoContext`/`PangoLayout` tied to a `ClutterActor`.
- **Important symbols:** `clutter_actor_get_pango_context()`, `clutter_actor_create_pango_context()`, `clutter_actor_create_pango_layout()`.
- **Dependencies:** Pango (`pango/pango.h`), Clutter core types (`ClutterActor`).
- **Integration role:** Entry point for actor-specific text shaping/layout setup used by higher-level text rendering paths.
- **Risks:** Header is gated (`__CLUTTER_H_INSIDE__`/`CLUTTER_COMPILATION`); direct include misuse breaks builds.
- **Study notes:** Compare semantics of “get” vs “create” context in implementation to understand caching/lifetime rules.

### `sources/desktop/mutter/clutter/clutter/pango/clutter-pango-display-list.c`
- **Purpose:** Builds and renders a retained display list of text draw ops (textured glyph quads, rectangles, trapezoids).
- **Important symbols/config:**
  - `ClutterPangoDisplayList` with node list + `ClutterPangoPipelineCache`.
  - Node types: `PANGO_DISPLAY_LIST_TEXTURE`, `RECTANGLE`, `TRAPEZOID`.
  - Texture batching via same texture + same color override.
  - Render path split: journal rectangles vs VBO (`len < 25` threshold).
- **Dependencies:** GLib (`GSList`, `GArray`), Cogl (`CoglPipeline`, `CoglPrimitive`, framebuffer draw APIs), color-state transform API.
- **Integration role:** Consumed by `clutter-pango-render.c`; acts as the GPU-friendly intermediate for `PangoRenderer` output.
- **Risks:**
  - Hardcoded VBO threshold (`25`) is explicitly heuristic.
  - Rebuild churn if color overrides/texture grouping change frequently.
  - Assumes correct lifecycle of cached pipeline/primitive objects.
- **Study notes:** Key performance hotspot; profile `emit_rectangles_through_journal()` vs `emit_vertex_buffer_geometry()` for real workloads.

### `sources/desktop/mutter/clutter/clutter/pango/clutter-pango-display-list.h`
- **Purpose:** API contract for display-list creation, mutation, rendering, and destruction.
- **Important symbols:** `clutter_pango_display_list_add_texture/rectangle/trapezoid`, `..._render()`, color override setters.
- **Dependencies:** `clutter-pango-pipeline-cache.h`, `clutter-color-state.h`, Cogl types.
- **Integration role:** Internal module boundary between text renderer and low-level draw emission.
- **Risks:** Caller must maintain valid `CoglTexture`/`CoglFramebuffer` and match color-state conversion path.
- **Study notes:** Good map of allowed primitive ops emitted by Clutter’s Pango renderer.

### `sources/desktop/mutter/clutter/clutter/pango/clutter-pango-glyph-cache.c`
- **Purpose:** Glyph atlas/cache manager: lookup/create glyph textures, redraw dirty glyphs, react to atlas reorganization.
- **Important symbols/config:**
  - `ClutterPangoGlyphCache` with `hash_table`, `atlases`, reorganize hook list.
  - Key = `(PangoFont*, PangoGlyph)`, direct pointer comparison with owned font refs.
  - Two atlas strategies: global atlas first, fallback local atlas.
  - Dirty pipeline: `value->dirty`, `has_dirty_glyphs`, `clutter_pango_glyph_cache_set_dirty_glyphs()`.
  - Color glyph detection via FreeType `FT_HAS_COLOR`.
- **Dependencies:** Pango+Cairo (`pangocairo`, `cairo-ft`), Cogl atlas/texture APIs, GLib hooks/hash.
- **Integration role:** Backing store for glyph bitmaps used by renderer/display list.
- **Risks:**
  - Atlas reorg invalidates texture coords; correctness depends on callback propagation.
  - CPU rasterization/upload on dirty glyphs can spike per-frame cost.
  - Architecture-dependent pixel format conversion (`BGRA_8888_PRE` vs `ARGB_8888_PRE`).
- **Study notes:** Understand `create=TRUE/FALSE` lookup paths; rendering assumes pre-warmed cache (no mid-draw allocation).

### `sources/desktop/mutter/clutter/clutter/pango/clutter-pango-glyph-cache.h`
- **Purpose:** Public/internal interface for glyph cache and glyph metadata.
- **Important symbols:** `PangoGlyphCacheValue` (texture + UVs + draw rect + `dirty`/`has_color` bits), lookup and reorganize callback APIs.
- **Dependencies:** Pango font types, Cogl texture/context, GLib.
- **Integration role:** Shared data contract between cache and renderer.
- **Risks:** Consumers must handle `texture == NULL` for zero-size glyphs and respect `dirty` contract.
- **Study notes:** `tx*` normalized UVs plus `tx_pixel/ty_pixel` make both sampling and atlas upload offsets explicit.

### `sources/desktop/mutter/clutter/clutter/pango/clutter-pango-pipeline-cache.c`
- **Purpose:** Caches Cogl pipelines keyed by texture to avoid repeated pipeline setup for glyph rendering.
- **Important symbols/config:**
  - `ClutterPangoPipelineCache`, hash table of `PangoPipelineCacheEntry`.
  - Base pipelines: RGBA texture pipeline and alpha-only pipeline with custom combine string.
  - Weak-lifecycle handling via qdata destroy callback removing hash entry.
- **Dependencies:** Cogl pipeline/texture APIs, GLib hash/quark.
- **Integration role:** Used by display-list rendering to get per-texture or solid-color pipelines.
- **Risks:**
  - Ownership model is subtle (weak pipeline ref in cache entry, external refs returned).
  - Hash key can be `NULL` for color-only pipeline; relies on direct-hash behavior.
- **Study notes:** Alpha pipeline combine mode is central for premultiplied text color correctness.

### `sources/desktop/mutter/clutter/clutter/pango/clutter-pango-pipeline-cache.h`
- **Purpose:** Declares pipeline-cache struct and API.
- **Important symbols:** `clutter_pango_pipeline_cache_new/get/free`.
- **Dependencies:** Cogl, GLib.
- **Integration role:** Shared utility between renderer and display list.
- **Risks:** Struct is exposed (not opaque), so ABI-sensitive if external code accesses fields.
- **Study notes:** `..._get()` returns new ref; callers must unref.

### `sources/desktop/mutter/clutter/clutter/pango/clutter-pango-private.h`
- **Purpose:** Internal Pango/Clutter bridge declarations for renderer creation, cache prewarming, and layout drawing.
- **Important symbols/config:** `clutter_pango_renderer_new()`, `clutter_ensure_glyph_cache_for_layout()`, `clutter_show_layout()`, text-direction mapping inline helper.
- **Dependencies:** Pango, Cogl, Clutter color-state/context types.
- **Integration role:** Internal contract used by text paint nodes and text actor rendering paths.
- **Risks:** Internal API: misuse across module boundaries may bypass required ordering (prewarm before draw).
- **Study notes:** Doc comment explicitly warns against mid-scene glyph-cache mutation; important for rendering determinism.

### `sources/desktop/mutter/clutter/clutter/pango/clutter-pango-render.c`
- **Purpose:** Implements `ClutterPangoRenderer` (`PangoRenderer` subclass) that converts Pango draw calls into `ClutterPangoDisplayList` ops and renders them.
- **Important symbols/config:**
  - `ClutterPangoRenderer` fields: `glyph_cache`, `pipeline_cache`, active `display_list`.
  - `PangoLayoutQdata` caches display list per layout and tracks first-line pointer for invalidation.
  - `clutter_show_layout()` path: cache check/build, draw with matrix translation, color-state transform.
  - Glyph path handles unknown glyph boxes and color fonts (`has_color`).
- **Dependencies:** Pango/PangoCairo/Cairo FT, Cogl, Clutter context internals, glyph/pipeline/display-list modules.
- **Integration role:** Core text rendering engine used by paint nodes and likely `ClutterText`.
- **Risks:**
  - Relies on first-line pointer trick for change detection; non-obvious invalidation semantics.
  - Assumes `clutter_ensure_glyph_cache_for_layout()` called before draw (`g_assert` on non-dirty glyphs).
  - Color override state transitions must stay synchronized across mixed color/non-color glyphs.
- **Study notes:** Start with `clutter_show_layout()` and trace into draw callbacks (`draw_glyphs`, `draw_rectangle`, `draw_trapezoid`) for full pipeline understanding.

### `sources/desktop/mutter/clutter/clutter/pango/clutter-text-accessible-private.h`
- **Purpose:** Private type declaration for `ClutterTextAccessible`.
- **Important symbols:** `CLUTTER_TYPE_TEXT_ACCESSIBLE`, `G_DECLARE_FINAL_TYPE`.
- **Dependencies:** `ClutterActorAccessible`.
- **Integration role:** Header boundary for accessibility implementation source.
- **Risks:** Private header; not intended as stable external API.
- **Study notes:** Minimal wrapper; all behavior is in `.c`.

### `sources/desktop/mutter/clutter/clutter/pango/clutter-text-accessible.c`
- **Purpose:** ATK accessibility implementation for `ClutterText`, covering `AtkText`, `AtkEditableText`, and `AtkAction`.
- **Important symbols/config:**
  - Class: `ClutterTextAccessible` with cached selection/cursor and deferred signal/action state.
  - Reused GTK/Pango boundary logic for text slicing (`_gtk_pango_get_text_before/at/after` and helpers).
  - Emits ATK signals on text insert/delete/caret/selection changes.
  - Action support for “activate” when `clutter_text_get_activatable()` is true.
  - Attribute mapping from Pango attrs to ATK attrs.
- **Dependencies:** ATK, Pango layout APIs, Clutter text actor APIs, GLib main loop/signals.
- **Integration role:** Accessibility bridge from visual text widget to assistive technologies.
- **Risks:**
  - `cally_text_action_do_action()` has `g_return_val_if_fail (index != 0, FALSE);` which appears inverted for “only action 0”; likely behavior bug.
  - `AtkCoordType coords` is accepted in extent/point APIs but not meaningfully branched; coordinate-space assumptions may be implicit.
  - Large copied logic from GTK-era code increases maintenance burden.
- **Study notes:** Validate ATK boundary behavior with multilingual/RTL text and selection updates; action-index guard deserves focused test.

### `sources/desktop/mutter/clutter/clutter/pango/clutter-text-buffer.c`
- **Purpose:** Implements `ClutterTextBuffer`, a shareable editable UTF-8 text storage object with signals and virtual methods.
- **Important symbols/config:**
  - Private fields track bytes/chars/capacity and `max_length`.
  - Core vfuncs: `get_text`, `get_length`, `insert_text`, `delete_text`.
  - Signals: `inserted-text`, `deleted-text`.
  - Security-minded memory wipe via `trash_area()` on realloc/delete/finalize.
  - Max size constant usage through `CLUTTER_TEXT_BUFFER_MAX_SIZE`.
- **Dependencies:** GObject, GLib UTF-8 helpers, Clutter marshal/private macros.
- **Integration role:** Backend model for `ClutterText`; can be subclassed for custom storage policies.
- **Risks:**
  - UTF-8 char/byte conversions are frequent and must stay correct under truncation.
  - Reallocation/zeroization path is security-sensitive for password-like text.
  - Derived classes must preserve signal/property semantics.
- **Study notes:** Good extension point for secure buffers or undo/redo-backed text models.

### `sources/desktop/mutter/clutter/clutter/pango/clutter-text-buffer.h`
- **Purpose:** Public API for `ClutterTextBuffer`, including derivable class contract.
- **Important symbols/config:** `CLUTTER_TEXT_BUFFER_MAX_SIZE`, class vfunc/signals, text insert/delete/get/set/max-length APIs.
- **Dependencies:** Clutter public types/GObject.
- **Integration role:** Stable interface for consumers and subclass authors.
- **Risks:** Subclass authors must implement UTF-8 character-based semantics (not byte-based) consistently.
- **Study notes:** Signals are explicit helper emitters for subclasses (`..._emit_inserted_text/deleted_text`).

### `sources/desktop/mutter/clutter/clutter/pango/clutter-text-node.c`
- **Purpose:** Paint node that draws a `PangoLayout` with a color during scene graph painting.
- **Important symbols/config:**
  - `ClutterTextNode` stores `PangoLayout*` + `CoglColor`.
  - `pre_draw` guards on non-null layout.
  - `draw` iterates paint ops, supports `PAINT_OP_TEX_RECT`, optional clip if layout exceeds op rect, then calls `clutter_show_layout()`.
- **Dependencies:** Clutter paint-node internals/context, Cogl framebuffer, Pango layout extents, internal Pango renderer API.
- **Integration role:** Scene-graph node-level integration point between generic paint operations and text renderer.
- **Risks:** Only one opcode path actively handled; other opcodes ignored by design.
- **Study notes:** Clip behavior is tied to layout pixel extents and target primitive bounds; relevant for ellipsized/overflow text painting.

### `sources/desktop/mutter/clutter/clutter/pango/clutter-text-node.h`
- **Purpose:** Public declaration for `ClutterTextNode` type and constructor.
- **Important symbols:** `CLUTTER_TYPE_TEXT_NODE`, `clutter_text_node_new(PangoLayout*, CoglColor*)`.
- **Dependencies:** Pango, Clutter paint-node headers.
- **Integration role:** API surface for creating text paint nodes in rendering code.
- **Risks:** Include guard restricts direct inclusion outside proper Clutter umbrella headers.
- **Study notes:** Constructor refs `PangoLayout`; caller can unref original after creation.

