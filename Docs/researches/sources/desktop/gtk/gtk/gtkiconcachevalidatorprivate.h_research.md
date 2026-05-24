# Research: sources/desktop/gtk/gtk/gtkiconcachevalidatorprivate.h

Source group: `group-010531-a7319848d8ac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/gtk/gtkgridlayout.c`
- **Purpose:** Implements `GtkGridLayout` (`GtkLayoutManager`) and `GtkGridLayoutChild` (`GtkLayoutChild`) for row/column attachment, spanning, measurement, baseline handling, and final child allocation.
- **Important symbols/configuration:** `GridChildAttach` (`pos`, `span`), `GridLine`/`GridLines`/`GridRequest`, child properties (`row`, `column`, `row-span`, `column-span`), layout properties (`row/column-spacing`, `row/column-homogeneous`, `baseline-row`), per-row `GtkBaselinePosition` via `row_properties`.
- **Dependencies:** GTK layout internals (`GtkLayoutManager`, `GtkWidget::measure/size_allocate`, `gtk_distribute_natural_allocation`), CSS spacing (`border-spacing` from `GtkCssStyle`), text direction (RTL mirroring), baseline APIs.
- **Integration role:** Core grid geometry engine used by widgets that attach children with per-child layout metadata; supports both independent measure and size-for-size contextual measure.
- **Risks:** Overlapping children are explicitly “undefined”; axis naming is non-obvious (`ROWS`/`COLUMNS` macros map to opposite orientation storage); spanning math and baseline split logic are complex and sensitive to off-by-one/empty-line edge cases; setters rely on property specs for span bounds (direct C calls can bypass).
- **Study notes:** Follow pipeline: `count_lines -> run(non-spanning/homogeneous/spanning) -> sum/allocate -> position -> allocate_children`; baseline behavior is split across `grid_request_non_spanning`, `grid_request_allocate`, and `grid_request_position`.

## FILE: `sources/desktop/gtk/gtk/gtkgridlayout.h`
- **Purpose:** Public API for `GtkGridLayout` and `GtkGridLayoutChild`.
- **Important symbols/configuration:** Type declarations, constructors, row/column spacing+homogeneous accessors, baseline-row and per-row baseline-position APIs, child attach/span setters/getters.
- **Dependencies:** `GtkLayoutManager`, `GtkLayoutChild`, `GtkBaselinePosition`.
- **Integration role:** Stable surface for app and widget code to configure grid placement without touching internals.
- **Risks:** API exposes integer row/column domains broadly (including negative indices), so callers must be deliberate about coordinate conventions.
- **Study notes:** Header maps closely to the `.c` property-backed methods; read together with docs for baseline semantics.

## FILE: `sources/desktop/gtk/gtk/gtkgridview.c`
- **Purpose:** Implements `GtkGridView`, a virtualized selectable grid on top of `GtkListBase`.
- **Important symbols/configuration:** `GTK_GRID_VIEW_MAX_VISIBLE_ROWS`, `DEFAULT_MAX_COLUMNS`, properties (`model`, `factory`, `min/max-columns`, `enable-rubberband`, `single-click-activate`, `tab-behavior`), signal `activate`, action `list.activate-item`.
- **Dependencies:** `GtkListBase`, `GtkListItemManager`/`GtkListTile` RB-tree structures, factory widgets (`GtkListItemWidget`), selection models (`GtkSelectionModel`, `GtkMultiSelection`), accessibility roles.
- **Integration role:** Bridges list-model data to grid-rendered interactive cells with virtualization, keyboard focus movement, hit-testing, rubberband selection, and scroll targeting.
- **Risks:** Layout math is dense (column index/start/end, splitting tiles, unknown row estimation via median); correctness depends on `n_columns` and spacing coherence; inert mode must correctly detach/reattach factories to avoid stale bindings.
- **Study notes:** Key flow is `measure -> size_allocate -> tile split/row height assignment -> list_base_allocate`; inspect `gtk_grid_view_split()` and `gtk_grid_view_get_position_from_allocation()` for most fragile geometry logic.

## FILE: `sources/desktop/gtk/gtk/gtkgridview.h`
- **Purpose:** Public API for `GtkGridView`.
- **Important symbols/configuration:** Type macros, constructor, model/factory setters/getters, min/max column controls, rubberband/single-click settings, tab behavior and `scroll_to` (since 4.12).
- **Dependencies:** `GtkListBase`, `GtkSelectionModel`, `GtkListItemFactory`, list scroll/tab enums.
- **Integration role:** User-facing entry point for creating grid-based list UIs with standardized behavior.
- **Risks:** Manual type macros (not `G_DECLARE_FINAL_TYPE`) are older style and easy to misuse outside idiomatic GTK patterns.
- **Study notes:** Availability annotations (`GDK_AVAILABLE_IN_*`) indicate feature timeline and compatibility boundaries.

## FILE: `sources/desktop/gtk/gtk/gtkheaderbar.c`
- **Purpose:** Implements `GtkHeaderBar` as a custom titlebar widget with start/end packing, center title widget, and window controls integration.
- **Important symbols/configuration:** Properties (`title-widget`, `show-title-buttons`, `decoration-layout`, `use-native-controls`), internal widgets (`GtkWindowHandle`, `GtkCenterBox`, start/end `GtkBox`), `GtkBuildable` child types (`start`, `end`, `title` deprecated alias).
- **Dependencies:** `GtkWindowControls`, `GtkWindowHandle`, `GtkCenterBox`, `GtkBuilder`, window/root/title notifications, CSS classes (`headerbar`, `default-decoration`, `start`, `end`, `title`).
- **Integration role:** Standard GTK top-bar component, especially for `GtkWindow.set_titlebar`, coordinating platform controls and custom content.
- **Risks:** Control widgets are dynamically created/removed based on `show-title-buttons`; state transitions must preserve child ordering and avoid duplicates; title fallback chain (window title -> app name -> program name) may surprise if unset.
- **Study notes:** `update_default_decoration()` and `_gtk_header_bar_track_default_decoration()` are key for style-state behavior; buildable parsing is centralized in `gtk_header_bar_buildable_add_child()`.

## FILE: `sources/desktop/gtk/gtk/gtkheaderbar.h`
- **Purpose:** Public API for `GtkHeaderBar`.
- **Important symbols/configuration:** Constructor, title widget APIs, pack/remove APIs, title button toggles, decoration layout, native controls (since 4.18).
- **Dependencies:** `GtkWidget`.
- **Integration role:** Main external contract for composing header bars and wiring titlebar behavior.
- **Risks:** `set_decoration_layout` accepts raw strings; malformed layouts are a caller concern.
- **Study notes:** API intentionally small; most behavior comes from property side effects in `.c`.

## FILE: `sources/desktop/gtk/gtk/gtkheaderbarprivate.h`
- **Purpose:** Private extension API for internal style tracking.
- **Important symbols/configuration:** `_gtk_header_bar_track_default_decoration()`.
- **Dependencies:** Internal compilation units using `GtkHeaderBar`.
- **Integration role:** Lets GTK internals enable dynamic `default-decoration` CSS class tracking.
- **Risks:** Private API stability is not guaranteed for external consumers.
- **Study notes:** Single-hook header; behavior implemented entirely in `gtkheaderbar.c`.

## FILE: `sources/desktop/gtk/gtk/gtkiconcache.c`
- **Purpose:** Loads and queries GTK icon-theme binary cache (`icon-theme.cache`) with optional mmap-backed storage.
- **Important symbols/configuration:** `GtkIconCache` (`ref_count`, `GMappedFile`, raw buffer), endian read macros `GET_UINT16/32`, cache freshness check via mtimes, debug-time validator gate.
- **Dependencies:** GLib file APIs (`g_stat`, `GMappedFile`), icon cache validator, `GtkStringSet`, hash tables.
- **Integration role:** Fast icon directory/index lookup path for icon theme resolution.
- **Risks:** Manual binary parsing and pointer arithmetic are brittle; assumes cache format integrity (stronger checks only when debug validation path runs); stale cache handling is mtime-based only.
- **Study notes:** `gtk_icon_cache_list_icons_in_directory()` is the core query path; note special remapping of `.symbolic.png` flags to in-memory virtual flag.

## FILE: `sources/desktop/gtk/gtk/gtkiconcacheprivate.h`
- **Purpose:** Private declarations for icon cache object and flag semantics.
- **Important symbols/configuration:** `IconCacheFlag` bitfield, including virtual `ICON_CACHE_FLAG_SYMBOLIC_PNG_SUFFIX`; constructors/refcount/query APIs.
- **Dependencies:** `gtkiconthemeprivate.h`, GLib hash types.
- **Integration role:** Shared contract between icon theme loader and cache parser.
- **Risks:** “Mostly on-disk flags” comment indicates subtle divergence between disk and runtime interpretation.
- **Study notes:** Keep flag translation rules aligned with `.c` when extending icon suffix handling.

## FILE: `sources/desktop/gtk/gtk/gtkiconcachevalidator.c`
- **Purpose:** Validates binary icon cache structure and optional string/pixbuf content checks.
- **Important symbols/configuration:** `CHECK_OFFSETS`, `CHECK_STRINGS`, `CHECK_PIXBUFS`; recursive validators (`check_hash`, `check_icon`, `check_image_list`, metadata checks).
- **Dependencies:** GLib, deprecated `GdkPixdata` deserialize path for deep pixbuf validation.
- **Integration role:** Defensive integrity check used in debug code paths before trusting mapped icon cache data.
- **Risks:** Recursive chain traversal could be expensive on malformed-but-deep caches; offset checks use per-field guards but still rely on careful invariants everywhere.
- **Study notes:** Start at `gtk_icon_cache_validate()`; follows cache format header -> directory list -> hash bucket chains.

## FILE: `sources/desktop/gtk/gtk/gtkiconcachevalidatorprivate.h`
- **Purpose:** Private validator interface and `CacheInfo` carrier.
- **Important symbols/configuration:** validation flags enum and `CacheInfo` fields (`cache`, `cache_size`, `n_directories`, `flags`).
- **Dependencies:** GLib core types.
- **Integration role:** Minimal ABI between cache loader and validator implementation.
- **Risks:** Caller must initialize `CacheInfo` consistently; wrong flags alter validation strictness.
- **Study notes:** `n_directories` is populated during validation and then reused by later checks.

## FILE: `sources/desktop/gtk/gtk/gtkiconhelper.c`
- **Purpose:** Implements `GtkIconHelper`, a `GObject` + `GdkPaintable` adapter that resolves icon definitions to paintables and snapshots them with CSS styling.
- **Important symbols/configuration:** `GtkImageDefinition` source storage modes, `pixel_size`, `use_fallback`, `texture_is_symbolic`, `gtk_icon_helper_invalidate_for_change()` CSS-affect rules, `gtk_icon_size_set_style_classes()`.
- **Dependencies:** CSS nodes/styles (`GtkCssNode`, `GtkCssStyleChange`), icon theme lookup, symbolic paintable support, widget signals (`direction-changed`, `scale-factor`).
- **Integration role:** Central icon rendering helper for image-like widgets; decouples definition state from actual loaded paintable and styling.
- **Risks:** Lazy caching plus multiple invalidation triggers can cause subtle redraw/resize behavior; symbolic redraw path depends on correctly tracking `texture_is_symbolic`.
- **Study notes:** Core lifecycle: set definition -> invalidate -> lazy `ensure_paintable` -> snapshot; understand storage-type switch in `gtk_icon_helper_load_paintable()`.

## FILE: `sources/desktop/gtk/gtk/gtkiconhelperprivate.h`
- **Purpose:** Private API surface for creating/configuring `GtkIconHelper`.
- **Important symbols/configuration:** Definition setters (`_set_gicon`, `_set_icon_name`, `_set_paintable`), sizing/fallback toggles, state getters, invalidation APIs.
- **Dependencies:** `GtkImageDefinition`, CSS internals, `GtkImage` types.
- **Integration role:** Shared helper interface for internal GTK widgets that render icons.
- **Risks:** Private APIs expose many mutators; caller ordering/invalidation discipline matters.
- **Study notes:** `_gtk_icon_helper_clear()` and `_gtk_icon_helper_set_definition()` are the canonical state-reset/update entry points.

## FILE: `sources/desktop/gtk/gtk/gtkiconpaintable.c`
- **Purpose:** Implements `GtkIconPaintable` as both `GdkPaintable` and `GtkSymbolicPaintable`, with lazy icon loading, optional threaded preload, and symbolic recoloring behavior.
- **Important symbols/configuration:** filename/resource/loadable source triad, `desired_size`/`desired_scale`, mutex-protected `paintable`, `is_symbolic` detection by name suffix, symbolic recolor via color matrix fallback for texture-backed symbolic icons.
- **Dependencies:** `GtkIconTheme`, GIO loadable/file icons, GDK paintable/texture loaders, profiler marks, symbolic paintable interface.
- **Integration role:** Result object returned from icon-theme lookups and file-based icon loading; used broadly in GTK icon rendering paths.
- **Risks:** Symbolic detection is filename-based (documented as potentially changing); lazy load under mutex must remain deadlock-safe; fallback on load failure rewrites icon identity to `"image-missing"`.
- **Study notes:** Distinguish three layers: source metadata, lazy load (`icon_ensure_paintable__locked`), and snapshot path (`gtk_icon_paintable_snapshot_with_weight`).

## FILE: `sources/desktop/gtk/gtk/gtkiconpaintable.h`
- **Purpose:** Public API for file-based `GtkIconPaintable` creation/introspection.
- **Important symbols/configuration:** `gtk_icon_paintable_new_for_file()`, `get_file()`, deprecated `get_icon_name()` and `is_symbolic()` (4.20 deprecations).
- **Dependencies:** GDK/GTK public headers.
- **Integration role:** Public construction and limited metadata access for consumers needing paintable icons.
- **Risks:** Deprecated APIs may disappear from future usage patterns; callers should avoid relying on deprecated symbolic/name introspection.
- **Study notes:** Public surface is intentionally narrow versus richer private constructors in private header.

## FILE: `sources/desktop/gtk/gtk/gtkiconpaintableprivate.h`
- **Purpose:** Private struct and constructors for multiple icon source types.
- **Important symbols/configuration:** `IconKey` cache key fields, `GtkIconPaintable` internal fields (`in_cache`, source metadata, `texture_lock`, loaded paintable), internal constructors for texture/path/loadable and threaded load entry.
- **Dependencies:** `GtkIconTheme`, SVG subsystem include, GSK/GDK internals.
- **Integration role:** Internal contract between icon theme/cache code and paintable implementation.
- **Risks:** Concurrent access correctness depends on strict lock boundaries around mutable loaded-state fields.
- **Study notes:** Comments clearly split immutable post-construction fields from lock-protected runtime cache fields; this is the key mental model for maintenance.

