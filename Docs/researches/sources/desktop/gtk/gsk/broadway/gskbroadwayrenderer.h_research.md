# Research: sources/desktop/gtk/gsk/broadway/gskbroadwayrenderer.h

Source group: `group-010498-0917deb5051e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/gtk/gsk/broadway/gskbroadwayrenderer.c`

**Purpose**
- Implements `GskBroadwayRenderer`, a `GskRenderer` backend that serializes a GSK render tree into Broadway node commands/textures for browser-side rendering.
- Optimizes frame-to-frame updates via node ID reuse and selective subtree pruning by clip bounds.
- Falls back to rasterizing unsupported node types into textures.

**Important Symbols / Behavior**
- `struct _GskBroadwayRenderer`: runtime state:
  - `draw_context` (`GdkBroadwayDrawContext`)
  - per-frame `nodes`, `node_textures`, `node_lookup`
  - cross-frame `last_node_lookup`, `last_root`, `next_node_id`
- Lifecycle:
  - `gsk_broadway_renderer_realize()`: validates Broadway surface, attaches draw context.
  - `gsk_broadway_renderer_unrealize()`: detaches and clears context.
  - `gsk_broadway_renderer_render()`: begin frame, emit nodes, end frame, rotate reuse caches.
- Serialization helpers: `add_uint32`, `add_float`, `add_rect`, `add_rounded_rect`, `add_matrix`, `add_string`, etc.
- Reuse logic:
  - `add_new_node()` emits `BROADWAY_NODE_REUSE` when possible.
  - Container reuse guarded by full visibility (`node_is_fully_visible`) to avoid reusing clip-pruned partial subtrees.
- Tree traversal/encoding:
  - `gsk_broadway_renderer_add_node()` handles many `GskRenderNode` types directly.
  - Unsupported/complex types fall back to texture snapshot rendering.
- Color-matrix fast path:
  - For `GSK_COLOR_MATRIX_NODE` over `GSK_TEXTURE_NODE`, uses `get_colorized_texture()` to CPU-transform pixels and cache per `(matrix, offset)` on source texture object data.

**Configuration / Constants**
- Works only when Broadway backend is active (`GDK_IS_BROADWAY_SURFACE` at realize time).
- Raster fallback max dimension clamp: `MAX_IMAGE_SIZE 32767`.
- Node ID wrap safety: when `next_node_id > G_MAXUINT32/2`, clears reuse map and resets IDs.
- Uses display scale factor (`broadway_display->scale_factor`) for fallback rasterization.

**Dependencies**
- GTK/GSK/GDK internals and private headers (`gdkprivate-broadway.h`, `gsk*private.h`).
- Cairo for fallback rendering and pixel access.
- Graphene math types (`graphene_rect_t`, matrices, vec4).
- Broadway protocol node type enums (`BroadwayNodeType`) and texture registration (`gdk_broadway_display_ensure_texture`).

**Integration Role**
- Concrete renderer plugged via `GskRendererClass` vfuncs (`realize`, `unrealize`, `render`, `render_texture`).
- Produces node/texture payload consumed by Broadway draw context / server path (`broadwayd` then browser).
- Acts as compatibility backend: native node encoding where supported, texture fallback otherwise.

**Risks / Caveats**
- Heavy CPU cost in:
  - generic fallback rasterization for unsupported nodes,
  - per-pixel colorization in `get_colorized_texture()`.
- Cache growth risk: colorized texture list attached per texture may grow with many unique matrices/offsets.
- Clip-tracking is intentionally best-effort; correctness depends on conservative handling of partial containers.
- Uses several private/internal APIs: fragile across GTK internals refactors.
- Broadway renderer path is deprecated directionally (Broadway retirement note appears in API docs).

**Study Notes**
- Focus on `add_new_node()` + `collect_reused_child_nodes()` for incremental rendering semantics.
- Map each `GSK_*_NODE` case in `gsk_broadway_renderer_add_node()` to corresponding `BROADWAY_NODE_*` encoding.
- Track ownership comments around `node_textures` and frame boundaries (`begin_frame_full`/`end_frame_full`).
- Compare direct node encoding vs fallback texture path to understand performance characteristics.

---

### FILE: `sources/desktop/gtk/gsk/broadway/gskbroadwayrenderer.h`

**Purpose**
- Public/installed declaration surface for Broadway renderer type and constructor.

**Important Symbols / Configuration**
- Guarded by `#ifdef GDK_WINDOWING_BROADWAY` (only available when Broadway windowing support is built).
- GObject type macros for `GskBroadwayRenderer`.
- API:
  - `gsk_broadway_renderer_get_type()`
  - `gsk_broadway_renderer_new()` marked `GDK_DEPRECATED_IN_4_20`.
- Autoptr cleanup helper: `G_DEFINE_AUTOPTR_CLEANUP_FUNC`.

**Dependencies**
- Includes core `gdk/gdk.h`, `gsk/gskrenderer.h`, and Broadway-specific `gdk/broadway/gdkbroadway.h` under the Broadway guard.

**Integration Role**
- Enables backend-specific renderer instantiation by clients/builds that include Broadway support.
- Pairs with `.c` implementation where class vfunc wiring occurs.

**Risks / Caveats**
- Conditional compilation means callers must not assume availability across all builds/platforms.
- Constructor deprecation indicates migration pressure away from Broadway renderer usage.

**Study Notes**
- Treat as thin ABI/type boundary; real behavior is entirely in `gskbroadwayrenderer.c`.
- Deprecation and compile guards are the main architectural signals here.

