# Research: sources/desktop/gtk/demos/icon-editor/org.gtk.Shaper-symbolic.svg

Source group: `group-010394-f27587577850`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/demos/icon-editor/alpha-editor.c`
- Purpose: Small `GtkWidget`-based alpha (0..1) editor used in popovers/forms.
- Important symbols/config: `AlphaEditor`, `PROP_ALPHA`, template children `alpha_spin`/`alpha_scale`, `alpha_editor_set_alpha()`.
- Dependencies/integration: Loads `/org/gtk/Shaper/alpha-editor.ui`; property binding drives UI state.
- Risks/study notes: `double` equality compare (`==`) and no explicit clamp in setter can allow precision quirks/out-of-range values if externally set.

### `sources/desktop/gtk/demos/icon-editor/alpha-editor.h`
- Purpose: Public type/API declaration for alpha editor widget.
- Important symbols/config: `G_DECLARE_FINAL_TYPE`, `alpha_editor_new/get_alpha/set_alpha`.
- Dependencies/integration: Included by higher-level editors (notably `ColorEditor`).
- Risks/study notes: API is minimal; correctness depends on template binding behavior.

### `sources/desktop/gtk/demos/icon-editor/alpha-editor.ui`
- Purpose: Declarative UI for alpha editor (spin + horizontal scale).
- Important symbols/config: Bidirectional `alpha` property binding to shared `GtkAdjustment` (`alpha_adj`), digits `3`, range `0..1`.
- Dependencies/integration: Consumed by `alpha_editor.c` template initialization.
- Risks/study notes: Shared adjustment is clean; UI range enforcement happens here more than in C setter.

### `sources/desktop/gtk/demos/icon-editor/border-paintable.c`
- Purpose: Wrapper paintable adding debug overlays (bounds, grid, spines) around a `PathPaintable`.
- Important symbols/config: `BorderPaintable`, properties `paintable/show-bounds/show-spines/show-grid`, `snapshot_spines()`, `border_paintable_snapshot_with_weight()`.
- Dependencies/integration: Implements `GdkPaintable` + `GtkSymbolicPaintable`; depends on `PathPaintable` and GTK private SVG internals (`gtksvgelementprivate.h`).
- Risks/study notes: Tight coupling to private GTK SVG structs/APIs (`GtkSvg` fields, `SvgElement` internals) is version-fragile.

### `sources/desktop/gtk/demos/icon-editor/border-paintable.h`
- Purpose: Public declaration for overlay/debug paintable.
- Important symbols/config: Setters/getters for wrapped paintable and overlay toggles.
- Dependencies/integration: Used by window UI (`BorderPaintable` object in template).
- Risks/study notes: Behavior depends on wrapped `PathPaintable` signal forwarding.

### `sources/desktop/gtk/demos/icon-editor/checkerboard.png`
- Purpose: Checkerboard asset (likely transparency indicator).
- Important symbols/config: Small PNG (20x20-ish binary data).
- Dependencies/integration: In provided code, checkerboard is drawn procedurally in `color-paintable.c`, not from this asset.
- Risks/study notes: Potential dead/legacy asset unless referenced elsewhere.

### `sources/desktop/gtk/demos/icon-editor/color-editor.c`
- Purpose: Composite widget to choose “none/symbolic/custom” color and alpha.
- Important symbols/config: Properties `color-type`, derived read-only `symbolic`, `color`, `alpha`; stack switching in `color_editor_set_color_type()`.
- Dependencies/integration: Uses `AlphaEditor`, `ColorPaintable`, `GtkColorDialogButton`; template `/org/gtk/Shaper/color-editor.ui`.
- Risks/study notes: `color_type` is loosely validated (index assumptions); float equality on alpha may be precision-sensitive.

### `sources/desktop/gtk/demos/icon-editor/color-editor.h`
- Purpose: Public API for color editor control.
- Important symbols/config: `color_editor_set/get_color_type`, `set/get_color`, `set/get_alpha`.
- Dependencies/integration: Used by shape/path editors to edit paint attributes.
- Risks/study notes: Caller must keep `color_type` aligned with UI model semantics.

### `sources/desktop/gtk/demos/icon-editor/color-editor.ui`
- Purpose: UI for color selection workflow.
- Important symbols/config: Drop-down with 7 entries (`None`, symbolic colors, `Custom`), stack pages (`none/indicator/custom`), popover alpha editor.
- Dependencies/integration: Binds `ColorEditor` properties to `ColorPaintable` and `GtkColorDialogButton`.
- Risks/study notes: Correctness depends on enum/index mapping (`color-type` ↔ symbolic entries).

### `sources/desktop/gtk/demos/icon-editor/color-paintable.c`
- Purpose: Paintable swatch showing symbolic color with alpha over checkerboard.
- Important symbols/config: Properties `symbolic`, `alpha`; `snapshot_checkered_pattern()`.
- Dependencies/integration: Implements `GdkPaintable` + `GtkSymbolicPaintable`; used as indicator in `ColorEditor`.
- Risks/study notes: Implementation declares `G_TYPE_OBJECT` parent but struct/header model it as widget-like type (`GtkWidget`), which is an API/type-consistency risk; snapshot path assumes symbolic color array access.

### `sources/desktop/gtk/demos/icon-editor/color-paintable.h`
- Purpose: Type/API declaration for color swatch paintable.
- Important symbols/config: `set/get_symbolic`, `set/get_alpha`.
- Dependencies/integration: Instantiated in `color-editor.ui`.
- Risks/study notes: Declared parent type (`GtkWidget`) does not match `.c` derive type (`G_TYPE_OBJECT`), likely a bug-prone mismatch.

### `sources/desktop/gtk/demos/icon-editor/document-edit-symbolic.svg`
- Purpose: Symbolic pen/edit icon asset.
- Important symbols/config: Single path, 16x16 symbolic style.
- Dependencies/integration: Likely used in editor controls/resources.
- Risks/study notes: Static asset; low code risk.

### `sources/desktop/gtk/demos/icon-editor/example1.gpa`
- Purpose: Demo GPA icon showing state transitions (`plus/check/empty`) and animated strokes.
- Important symbols/config: `gpa:state-names`, per-path `gpa:states`, transition timing/easing, `gpa:origin`.
- Dependencies/integration: Openable via Examples menu and startup thumbnails.
- Risks/study notes: Good reference for transition authoring patterns and symbolic stroke usage (`gpa:stroke='foreground'`).

### `sources/desktop/gtk/demos/icon-editor/example2.gpa`
- Purpose: Demo of multi-color symbolic painting and varied stroke widths.
- Important symbols/config: `gpa:stroke` symbolic channels (`foreground/error/accent`), animated transitions, `gpa:stroke-width` lists.
- Dependencies/integration: Examples menu + preview thumbnails.
- Risks/study notes: Useful for studying color channel mapping and staged transition delays.

### `sources/desktop/gtk/demos/icon-editor/example3.gpa`
- Purpose: Demo of overlap/animation behavior (volume icon states).
- Important symbols/config: Mix of fade + animate, automatic animations, alternate direction, segments, origins.
- Dependencies/integration: Example asset for animation controls (`playing`, state changes).
- Risks/study notes: Good stress case for overlapping animated paths and state-driven visibility.

### `sources/desktop/gtk/demos/icon-editor/example4.gpa`
- Purpose: Demo emphasizing attachments/anchoring (`bell` motion).
- Important symbols/config: `gpa:attach-to`, `gpa:attach-pos`, hidden helper paths (`stroke='none'`).
- Dependencies/integration: Used to visualize spine/attachment debug overlays.
- Risks/study notes: Strong study file for how attachment metadata is encoded and edited.

### `sources/desktop/gtk/demos/icon-editor/example5.gpa`
- Purpose: Simple mostly-static GPA/SVG sample.
- Important symbols/config: Single complex `path`, minimal GPA metadata (`version`, `state`).
- Dependencies/integration: Example menu entry “Simple”.
- Risks/study notes: Baseline for non-animated import/export behavior.

### `sources/desktop/gtk/demos/icon-editor/example6.gpa`
- Purpose: Minimal animation overlap test (two circles).
- Important symbols/config: One faded static ring + one automatic segmented animation.
- Dependencies/integration: Example menu “Animation”.
- Risks/study notes: Useful reproducer for animation compositing/overlap issues.

### `sources/desktop/gtk/demos/icon-editor/fontify.c`
- Purpose: Async syntax-highlighting helper for text buffers using external `highlight` tool and Pango markup insertion.
- Important symbols/config: `fontify()`, `fontify_finish()`, incremental idle parsers (`parse_markup_idle`, `insert_markup_idle`), tag creation in `insert_tags_for_attributes()`.
- Dependencies/integration: Uses `GSubprocess`, Pango markup parser, GtkTextBuffer; invoked for help markdown rendering.
- Risks/study notes: External tool dependency (`highlight`) is optional; code has many attribute-type switches and asserts that may need updates when Pango adds new attrs.

### `sources/desktop/gtk/demos/icon-editor/fontify.h`
- Purpose: Public entry point for syntax highlighting helper.
- Important symbols/config: `void fontify(const char *format, GtkTextBuffer *buffer);`
- Dependencies/integration: Used by app help window setup.
- Risks/study notes: Thin interface; behavior heavily depends on runtime tool availability.

### `sources/desktop/gtk/demos/icon-editor/help-window.ui`
- Purpose: Help window template.
- Important symbols/config: `GtkWindow` + `GtkScrolledWindow` + read-only monospaced `GtkTextView` with buffer id `buffer`.
- Dependencies/integration: Loaded by `activate_help()` action.
- Risks/study notes: Static layout, low risk.

### `sources/desktop/gtk/demos/icon-editor/icon-editor-application.c`
- Purpose: Application-level lifecycle/actions (`about`, `help`, `quit`, inspector), CSS provider setup, window creation/open handling.
- Important symbols/config: `IconEditorApplication`, `app_entries`, startup accelerator wiring, `icon_editor_application_new()` app-id/resource path.
- Dependencies/integration: Depends on `IconEditorWindow`, `fontify`, compiled resources, profile/version macros.
- Risks/study notes: Help window lifecycle is cached in app instance; color-scheme bindings and CSS provider are global to display.

### `sources/desktop/gtk/demos/icon-editor/icon-editor-application.h`
- Purpose: Type/API declaration for application object.
- Important symbols/config: `ICON_EDITOR_APPLICATION_TYPE`, constructor `icon_editor_application_new()`.
- Dependencies/integration: Used by `main.c` and window constructors.
- Risks/study notes: Minimal, stable surface.

### `sources/desktop/gtk/demos/icon-editor/icon-editor-window.c`
- Purpose: Core editor controller: open/load/save/export/revert/close flows, preview grid, state/weight/animation toggles, compatibility-class export behavior.
- Important symbols/config: `IconEditorWindow` properties (`paintable`, `changed`, `show-*`, `invert-colors`, `weight`, `state`, `playing`, `compat-classes`), action table `win_entries`, `apply_compat_classes()`.
- Dependencies/integration: Binds UI template, `PaintableEditor`, `BorderPaintable`, `PathPaintable`, GTK private SVG serialization internals.
- Risks/study notes: Heavy coupling to private SVG internals; save/export mutates classes before serialization; global settings manipulation for invert-colors can affect broader app state.

### `sources/desktop/gtk/demos/icon-editor/icon-editor-window.h`
- Purpose: Public API for window creation/loading.
- Important symbols/config: `icon_editor_window_new()`, `icon_editor_window_load()`.
- Dependencies/integration: Used by app activate/open handlers.
- Risks/study notes: Simple API; load semantics include title update and paintable replacement.

### `sources/desktop/gtk/demos/icon-editor/icon-editor-window.ui`
- Purpose: Main UI template (empty-state + editor-state, menu/actions, preview matrix, settings popover, side editor).
- Important symbols/config: Extensive property/action bindings (`win.*`, `app.*`), `BorderPaintable` for central preview, `PaintableEditor` revealer.
- Dependencies/integration: Central glue between GObject properties and user-visible controls.
- Risks/study notes: Large binding graph; state upper bound in UI (`63`) differs from backend property max (`G_MAXUINT`).

### `sources/desktop/gtk/demos/icon-editor/icon-editor.css`
- Purpose: Application styling for window/editor controls and theme variants.
- Important symbols/config: CSS custom vars per scheme/contrast, selectors for `PaintableEditor`, `ColorEditor`, `AlphaEditor`, preview grid classes.
- Dependencies/integration: Loaded at app startup from resource.
- Risks/study notes: Hard-coded colors and widget-type selectors may need maintenance across GTK style/node changes.

### `sources/desktop/gtk/demos/icon-editor/icon-editor.gresource.xml`
- Purpose: Resource manifest compiling UI, CSS, icons, examples, and docs alias.
- Important symbols/config: Prefix `/org/gtk/Shaper`, `icon-format.md` alias to docs, `xml-stripblanks` preprocessing on many XML resources.
- Dependencies/integration: Required for all runtime `gtk_builder_add_from_resource` / icon resource loads.
- Risks/study notes: Missing/renamed files here break runtime resource lookup immediately.

### `sources/desktop/gtk/demos/icon-editor/identity-symbolic.svg`
- Purpose: Small symbolic identity icon asset.
- Important symbols/config: Single filled circle in 16x16 viewbox.
- Dependencies/integration: Included in gresource (likely used in transform/path UI).
- Risks/study notes: Static asset, minimal risk.

### `sources/desktop/gtk/demos/icon-editor/main.c`
- Purpose: Program entry point.
- Important symbols/config: Calls `g_application_run()` with new `IconEditorApplication`.
- Dependencies/integration: Bridges executable to application object.
- Risks/study notes: No custom argument preprocessing; all handled by `GApplication`.

### `sources/desktop/gtk/demos/icon-editor/meson.build`
- Purpose: Build/install definition for icon editor demo executable and resources.
- Important symbols/config: `icon_editor_sources`, `gnome.compile_resources`, executable `gtk4-icon-editor`, desktop/icon install paths.
- Dependencies/integration: Links against GTK static dep + module headers/profile config.
- Risks/study notes: Source list is manual; new files require explicit add to avoid link/build omissions.

### `sources/desktop/gtk/demos/icon-editor/mini-graph.c`
- Purpose: Custom widget that draws easing curves for GPA easing modes.
- Important symbols/config: `apply_easing_params()` cubic-bezier inversion, cached `GskPath` by size, `PROP_EASING`.
- Dependencies/integration: Uses `GpaEasing` enum from path-paintable domain; likely embedded in transition editors.
- Risks/study notes: `easing[self->easing]` index has no bounds guard while property range allows large values.

### `sources/desktop/gtk/demos/icon-editor/mini-graph.h`
- Purpose: Declaration for easing graph widget.
- Important symbols/config: `mini_graph_new()`, `mini_graph_set_easing()`.
- Dependencies/integration: Includes `path-paintable.h` for `GpaEasing`.
- Risks/study notes: Header-level dependency couples graph widget to paintable domain types.

### `sources/desktop/gtk/demos/icon-editor/number-editor.c`
- Purpose: Numeric value + unit editor widget (`SvgUnit` aware).
- Important symbols/config: Properties `min/max/value/unit`, helpers `number_editor_set/get`.
- Dependencies/integration: Template `/org/gtk/Shaper/number-editor.ui`; uses SVG unit enum.
- Risks/study notes: Relies on exact enum alignment with dropdown index; setter logic does not clamp to `min/max`.

### `sources/desktop/gtk/demos/icon-editor/number-editor.h`
- Purpose: Public API for number+unit editing.
- Important symbols/config: Includes private `gtksvgunitprivate.h`, exposes `SvgUnit` getters/setters.
- Dependencies/integration: Used by shape/transform editors.
- Risks/study notes: Private-header dependency can break with internal GTK refactors.

### `sources/desktop/gtk/demos/icon-editor/number-editor.ui`
- Purpose: UI template for number editor.
- Important symbols/config: Spin button bound to `min/max/value`; dropdown with unit strings (blank, `%`, `px`, `pt`, `in`, etc.) bound to `unit`.
- Dependencies/integration: Instantiated by `number-editor.c`.
- Risks/study notes: Unit list order must stay consistent with `SvgUnit` enum numeric values.

### `sources/desktop/gtk/demos/icon-editor/org.gtk.Shaper-symbolic.svg`
- Purpose: Symbolic app icon variant.
- Important symbols/config: Complex mask/gradient/filter composition, symbolic strokes.
- Dependencies/integration: Installed to `hicolor/symbolic/apps` and included in resources.
- Risks/study notes: Large symbolic SVG; rendering differences can surface across icon pipelines.

### `sources/desktop/gtk/demos/icon-editor/org.gtk.Shaper.Devel.svg`
- Purpose: Development app icon variant (includes caution/striped badge treatment).
- Important symbols/config: Extensive defs/masks/gradients; larger compositing tree.
- Dependencies/integration: Used when `PROFILE == devel` for branding/version display.
- Risks/study notes: Heavy SVG complexity; useful for testing serializer/renderer compatibility.

### `sources/desktop/gtk/demos/icon-editor/org.gtk.Shaper.desktop`
- Purpose: Desktop launcher metadata.
- Important symbols/config: `Exec=gtk4-icon-editor`, icon name `org.gtk.Shaper`, MIME types (`image/svg+xml`, `image/x-gtk-path-animation`).
- Dependencies/integration: Installed by Meson into applications dir.
- Risks/study notes: MIME handling and Exec name must match installed binary/package layout.

### `sources/desktop/gtk/demos/icon-editor/org.gtk.Shaper.svg`
- Purpose: Primary full-color app icon.
- Important symbols/config: Gradients/masks/stroke composition matching app branding.
- Dependencies/integration: Used for app/window/about visuals and installed icon theme asset.
- Risks/study notes: Complex static asset; serializer/rendering fidelity can matter for export/tests.

### `sources/desktop/gtk/demos/icon-editor/paintable-editor.c`
- Purpose: Side-panel editor for icon metadata, size/viewBox, per-shape controls, XML source view/edit, and compatibility toggles.
- Important symbols/config: `PaintableEditor`, properties `paintable`/`compat-classes`, dynamic `ShapeEditor` list, XML debounce parse (`xml_changed` → timeout), `paintable_editor_add_path()`.
- Dependencies/integration: Depends on `PathPaintable`, `ShapeEditor`, many GTK private SVG APIs/types (`SvgElement`, `SvgValue`, `gtk_svg_serialize/load`).
- Risks/study notes: Direct mutation of internal `GtkSvg` fields and private APIs is brittle; XML parse error highlighting depends on GLib >= 2.88 for accurate locations.

