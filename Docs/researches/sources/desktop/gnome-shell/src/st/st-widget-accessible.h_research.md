# Research: sources/desktop/gnome-shell/src/st/st-widget-accessible.h

Source group: `group-010310-0f3aa8224619`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/gnome-shell/src/st/st-theme-node.c`
- **Purpose:** Core implementation of `StThemeNode`, the immutable per-actor style snapshot used by GNOME Shell’s St toolkit. It resolves matched CSS declarations into concrete, cached values (colors, lengths, font, shadows, background, geometry, paint extents).
- **Important symbols/config:**
  - Lifecycle/caching: `st_theme_node_new()`, `ensure_properties()`, `_st_theme_node_ensure_geometry()`, `_st_theme_node_ensure_background()`.
  - Generic lookups: `st_theme_node_lookup_color/double/time/length/url/shadow`.
  - Typed getters: border/padding/margin/size/font/icon/text/background/paint helpers.
  - Equality/hash: `st_theme_node_equal()`, `st_theme_node_hash()`, `st_theme_node_geometry_equal()`, `st_theme_node_paint_equal()`.
  - St-specific CSS extensions: `-st-accent-color`, `-st-accent-fg-color`, `st-transparentize`, `st-mix`, `st-lighten`, `st-darken`, `-st-icon-style`, `-st-background-image-shadow`.
  - Scale-aware conversion uses `node->cached_scale_factor` and context resolution.
- **Dependencies:** GLib/GObject, Clutter, Cogl, Pango, libcroco AST (`CRDeclaration`, `CRTerm`, etc.), `StTheme`, `StThemeContext`, `StShadow`, `StBorderImage`, `StIconColors`, `StSettings`.
- **Integration role:** Consumes declarations produced by `_st_theme_get_matched_properties()` (`st-theme.c`) and provides the stable style API used by `StWidget`/layout/paint code (including viewport content box and paint box computations).
- **Risks/edge cases:**
  - Parsing is intentionally permissive for some shorthands; unsupported tokens are often ignored, which can hide stylesheet mistakes.
  - Recursion for inherited properties depends on a valid acyclic parent tree.
  - Rounding to scaled integer pixels may cause subtle layout differences across scale factors.
  - Some CSS features are unsupported/partial (`auto` in many lengths, percentages in several paths, limited border style semantics).
  - Warning-heavy failure mode (`g_warning`) rather than hard errors can mask production styling regressions.
- **Study notes:** Best understood as two layers: (1) selector results to declaration list, (2) declaration list to cached render/layout primitives. Focus on `ensure_properties` -> typed parser helpers -> cache fields used by paint/layout helpers.

### FILE: `sources/desktop/gnome-shell/src/st/st-theme-node.h`
- **Purpose:** Public API contract for `StThemeNode` plus enums/structs used in style/layout/paint integration.
- **Important symbols/config:**
  - Type/API: `G_DECLARE_FINAL_TYPE(StThemeNode, ...)`.
  - Geometry enums: `StSide`, `StCorner`.
  - Style enums: `StTextDecoration`, `StTextAlign`, `StGradientType`, `StIconStyle`.
  - Paint cache struct: `StThemeNodePaintState`.
  - Public getters and adjustment helpers for preferred size/content/paint boxes.
- **Dependencies:** Clutter, Pango, `st-border-image.h`, `st-icon-colors.h`, `st-shadow.h`.
- **Integration role:** Main interface consumed by widgets/actors; separates generic property lookup APIs from higher-level cached property getters.
- **Risks/notes:** Header comments expose behavior assumptions (immutability, physical-pixel semantics). Consumers must recreate nodes on style identity changes.

### FILE: `sources/desktop/gnome-shell/src/st/st-theme-private.h`
- **Purpose:** Private bridge between theme matching/parsing and theme-node resolution.
- **Important symbols:** `_st_theme_get_matched_properties()`, `_st_theme_resolve_url()`, `_st_theme_parse_declaration_list()`.
- **Dependencies:** libcroco + `st-theme.h`.
- **Integration role:** Internal-only contract used heavily by `st-theme-node.c` and `st-theme.c`.
- **Risks/notes:** Any signature/behavior drift here directly breaks parsing and resource resolution in style node computation.

### FILE: `sources/desktop/gnome-shell/src/st/st-theme.c`
- **Purpose:** Implements `StTheme`, the stylesheet cascade manager and selector matching engine (adapted from libcroco logic).
- **Important symbols/config:**
  - Object state: application/theme/default stylesheet `GFile`s, custom stylesheet list, `CRCascade`, lookup maps (`stylesheets_by_file`, `files_by_stylesheet`).
  - Load/unload: `st_theme_load_stylesheet()`, `st_theme_unload_stylesheet()`, `st_theme_get_custom_stylesheets()`.
  - Matching pipeline: `add_matched_properties()` + `sel_matches_style_real()` + `compare_declarations()`.
  - URL resolution/parsing internals: `resolve_stylesheet()`, `_st_theme_resolve_url()`, `_st_theme_parse_declaration_list()`.
  - Signal: `"custom-stylesheets-changed"`.
- **Dependencies:** GObject/GIO, libcroco, `st-theme-node.h`, `st-theme-private.h`.
- **Integration role:** Produces ordered declaration lists for a node; `StThemeNode` depends on this ordering for effective cascade behavior.
- **Risks/edge cases:**
  - Selector support is incomplete (`+` combinator and attribute selectors unsupported).
  - Relies on declaration sort behavior and statement specificity mutation (`cur_stmt->specificity`).
  - `@import` failure sentinel uses `(CRStyleSheet *)-1`; robust but non-idiomatic pointer marker.
  - URL resolution is intentionally “lame” per comment; relative path handling is limited.
- **Study notes:** Key to correctness is declaration ordering: origin + `!important` + extension-sheet offset + specificity + stable-ish ordering.

### FILE: `sources/desktop/gnome-shell/src/st/st-theme.h`
- **Purpose:** Public API for `StTheme` construction and dynamic stylesheet management.
- **Important symbols:** `st_theme_new()`, `st_theme_load_stylesheet()`, `st_theme_unload_stylesheet()`, getters for three base stylesheet tiers.
- **Dependencies:** GObject; includes `st-theme-node.h`.
- **Integration role:** Entry point used by `StThemeContext`/UI code to define active CSS cascade.
- **Risks/notes:** Caller responsibility for load/unload lifecycle and reacting to `"custom-stylesheets-changed"` downstream.

### FILE: `sources/desktop/gnome-shell/src/st/st-types.h`
- **Purpose:** Shared St enum definitions; here mainly background sizing mode.
- **Important symbols:** `StBackgroundSize` (`AUTO`, `CONTAIN`, `COVER`, `FIXED`).
- **Dependencies:** GLib/GObject, Clutter.
- **Integration role:** Used by theme-node background parsing/state (`background-size` handling).
- **Risks/notes:** Minimal; include-guard policy enforces inclusion via umbrella headers.

### FILE: `sources/desktop/gnome-shell/src/st/st-viewport.c`
- **Purpose:** Implements `StViewport`, a `StWidget` subclass + `StScrollable` implementation that provides scroll-adjusted transform, clipping, allocation, painting, and picking.
- **Important symbols/config:**
  - Scrollable interface: `scrollable_set_adjustments()`, `scrollable_get_adjustments()`.
  - Properties: `hadjustment`, `vadjustment`, `clip-to-view` (default `TRUE`).
  - Allocation/layout: `st_viewport_allocate()` computes viewport/content boxes via `StThemeNode`.
  - Rendering/picking: `st_viewport_apply_transform()`, `st_viewport_paint_node()`, `st_viewport_paint()`, `st_viewport_pick()`, `st_viewport_get_paint_volume()`.
  - RTL behavior: horizontal adjustment inversion in `get_hadjustment_value()`.
- **Dependencies:** Clutter/graphene/cogl, `StWidget`, `StScrollable`, `StAdjustment`, `StThemeNode`.
- **Integration role:** Demonstrates direct consumption of theme-node geometry helpers (`st_theme_node_get_content_box`) to keep border/background static while scrolling children.
- **Risks/edge cases:**
  - Correctness depends on synchronized transform/paint/pick/paint-volume compensation offsets.
  - Clipping only applied when `clip-to-view` and adjustments exist; behavior differs for unadjusted content.
  - Adjustment values are cast/rounded in transform path, potentially causing subpixel discrepancies.

### FILE: `sources/desktop/gnome-shell/src/st/st-viewport.h`
- **Purpose:** Public declaration for `StViewport`.
- **Important symbols:** `G_DECLARE_DERIVABLE_TYPE(StViewport, ...)`, `st_viewport_set_clip_to_view()`, `st_viewport_get_clip_to_view()`.
- **Dependencies:** `st-widget.h`.
- **Integration role:** Public API for scrollable container usage in St-based UI.
- **Risks/notes:** Thin header; behavior mostly defined in `.c` via `StScrollable` interface implementation.

### FILE: `sources/desktop/gnome-shell/src/st/st-widget-accessible.h`
- **Purpose:** Declares accessibility wrapper type for `StWidget`.
- **Important symbols:** `StWidgetAccessible` deriving from `ClutterActorAccessible`.
- **Dependencies:** `st-widget.h`, Clutter accessibility types.
- **Integration role:** Accessibility integration point for St widgets (ATK/accessible object layer via Clutter).
- **Risks/notes:** Header-only in this slice; implementation details and role/state exposure are outside provided context.

