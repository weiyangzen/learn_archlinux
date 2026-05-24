# Research: sources/desktop/gtk/demos/gtk-demo/org.gtk.gtk4.NodeEditor.Devel.svg

Source group: `group-010381-804ba13ea8e9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/demos/gtk-demo/main.c`
- **Purpose:** Entry point and controller for `gtk4-demo`; builds the main window, demo list/tree, search, source/info panes, and app actions.
- **Important symbols/config:** `GtkDemo` GObject type; global UI state (`selection`, `notebook`, `search_entry`); `load_file()` state machine parsing C header comments; `display_funcs[]` extension→viewer routing; CLI options `--run`, `--list`, `--autoquit`.
- **Dependencies:** GTK4/GIO/GObject, GResources, `demos.h` (generated demo registry), `fontify.h`, `profile_conf.h`.
- **Integration role:** Central orchestrator tying together UI (`main.ui`), compiled resources, generated demo metadata, and per-demo entry functions.
- **Risks:** `PROP_KEYWORDS` is declared as string param spec but returned as boxed data; `create_demo_model()` assumes `demo_can_run()` truthy (currently always true); `load_file()` comment parser is format-fragile.
- **Study notes:** Key flow is `create_window()` → selection/filter models → `selection_cb()` → `load_file()`/`gtk_demo_run()`.

### `sources/desktop/gtk/demos/gtk-demo/main.ui`
- **Purpose:** Builder XML for the main demo application window.
- **Important symbols/config:** IDs `window`, `listview`, `searchbar`, `search-entry`, `notebook`, `info-textview`, `source-textview`; header bar Run/Search/Menu controls; menu model `gear_menu`.
- **Dependencies:** Loaded from resource path `/ui/main.ui`; actions resolved in C (`win.run`, `app.about`, etc.).
- **Integration role:** Declarative layout consumed by `create_window()` in `main.c`.
- **Risks:** Action/menu IDs must stay aligned with action setup in `main.c`; accessibility relations depend on stable widget IDs.
- **Study notes:** Notebook first two tabs are static (Info/Source); extra tabs are appended dynamically at runtime.

### `sources/desktop/gtk/demos/gtk-demo/mandelbrot.glsl`
- **Purpose:** Fragment shader rendering animated Mandelbrot zoom visuals.
- **Important symbols/config:** `MANDELBROT_ITER=240`, `mandelbrot()`, helper transforms (`pR`, `pMod2`), derivative-based adaptive supersampling in `mainImage`.
- **Dependencies:** Shadertoy-style uniforms (`iTime`, `iResolution`) supplied by host demo widget.
- **Integration role:** Visual asset for shader demo(s), likely under `shadertoy.c`/`gtkshadertoy.c`.
- **Risks:** High iteration count can be GPU-expensive on weaker hardware; derivative-based branch can vary across drivers.
- **Study notes:** Good reference for anti-aliasing tradeoff pattern using `dFdx/dFdy` of iteration metric.

### `sources/desktop/gtk/demos/gtk-demo/markup.c`
- **Purpose:** Demo showing `GtkTextBuffer` markup parsing and editable source-vs-rendered views.
- **Important symbols/config:** `source_toggled()`, `gtk_text_buffer_insert_markup()`, stack pages `"formatted"`/`"source"`.
- **Dependencies:** Reads `/markup/markup.txt` from GResources.
- **Integration role:** TextView feature demo (markup parsing and round-trip editing).
- **Risks:** Invalid user-edited markup may produce unexpected render results; no explicit parse error UI.
- **Study notes:** Clear minimal example of dual-buffer workflow: raw markup editing + rendered output regeneration.

### `sources/desktop/gtk/demos/gtk-demo/markup.txt`
- **Purpose:** Markup sample corpus used by `markup.c`.
- **Important symbols/config:** Pango markup spans for size/style/weight/colors/underline/strikethrough/sup/sub/OpenType/line-height/transforms/hyphenation controls.
- **Dependencies:** Consumed as resource text by `gtk_text_buffer_insert_markup()`.
- **Integration role:** Test vector for markup features and rendering behavior.
- **Risks:** Contains edge-case attributes and likely typos (`Olique`, `overline_color`) useful for robustness testing.
- **Study notes:** Useful as a compact checklist of markup attributes to verify in text rendering pipelines.

### `sources/desktop/gtk/demos/gtk-demo/mask.c`
- **Purpose:** Demo for mask render nodes via custom widget.
- **Important symbols/config:** `demo4_widget_new()`, `progress` property bound from `GtkScale` adjustment.
- **Dependencies:** Local helper widget in `demo4widget.*`.
- **Integration role:** Wrapper window connecting user input slider to rendering demo internals.
- **Risks:** Assumes `demo4_widget` exposes `progress` property with compatible range semantics.
- **Study notes:** Good example of property binding from adjustment instead of manual signal plumbing.

### `sources/desktop/gtk/demos/gtk-demo/menus.ui`
- **Purpose:** Declarative menu model example for actions/shortcuts/submenus.
- **Important symbols/config:** `menubar` with `app.*`, `win.*`, `text.*`, `clipboard.*`, `selection.*` action namespaces and accelerator attributes.
- **Dependencies:** Requires corresponding action groups in whichever demo loads this UI.
- **Integration role:** Demonstrates `GMenuModel` authoring with targets and accelerators.
- **Risks:** Purely declarative; breaks silently if action names/targets are missing.
- **Study notes:** Good reference for stateful actions with `<attribute name="target">`.

### `sources/desktop/gtk/demos/gtk-demo/meson.build`
- **Purpose:** Build/install definition for gtk-demo binaries, resources, metadata, and assets.
- **Important symbols/config:** `demos` file list (display order), `demos_h` generated via `geninclude.py`, `gnome.compile_resources()`, executables `gtk4-demo` and `gtk4-demo-application`.
- **Dependencies:** Meson + GNOME module, generated `profile_conf_h`, resource XML, icon/desktop/schema/appdata files.
- **Integration role:** Governs demo composition, compile flags, installs, and generated headers/resources.
- **Risks:** Demo ordering/edit mistakes affect UI order; platform-conditional `pagesetup.c` inclusion can hide unix-only regressions on non-Unix builds.
- **Study notes:** `common_cflags` are filtered to relax prototype/declaration strictness specifically for demos.

### `sources/desktop/gtk/demos/gtk-demo/messages.txt`
- **Purpose:** Large historical pipe-delimited tweet-like dataset.
- **Important symbols/config:** Records include id, author/account, message, timestamp, reply/repost-ish fields.
- **Dependencies:** Likely consumed by a list/model demo (not shown in this slice).
- **Integration role:** Realistic text dataset for list rendering/filtering/perf exercises.
- **Risks:** Legacy links/content may be stale; format is implicit (no schema in file).
- **Study notes:** Treat as fixture data, not authoritative external content.

### `sources/desktop/gtk/demos/gtk-demo/minigraph.c`
- **Purpose:** Custom `MiniGraph` widget visualizing transfer/filter curves.
- **Important symbols/config:** `FilterKind` enum, union parameter storage, `create_path()` for IDENTITY/LEVELS/LINEAR/GAMMA/DISCRETE/TABLE, snapshot with border + blue stroke.
- **Dependencies:** GTK snapshot API, GSK path/stroke APIs, `math.h`.
- **Integration role:** Reusable visualization component for filter/path demos.
- **Risks:** Potential divide-by-zero in linear/table math (`m==0`, `n<=1`); setters accept raw arrays without constness.
- **Study notes:** Clean example of immediate-mode path generation mapped into GTK snapshot rendering.

### `sources/desktop/gtk/demos/gtk-demo/minigraph.h`
- **Purpose:** Public API for `MiniGraph` widget.
- **Important symbols/config:** Constructor plus mode-specific setters (`set_linear`, `set_gamma`, `set_discrete`, etc.).
- **Dependencies:** GTK type system via `G_DECLARE_FINAL_TYPE`.
- **Integration role:** Interface boundary for demos embedding graph widget.
- **Risks:** Mutable `float *values` params suggest caller-owned buffers but API copies only first up to 6 values.
- **Study notes:** Pair with `minigraph.c` to understand expected value ranges and repaint behavior.

### `sources/desktop/gtk/demos/gtk-demo/neon.glsl`
- **Purpose:** Neonwave scene shader (sun/city/grid road/post-process).
- **Important symbols/config:** SDF helpers (`circle`, `box`, `pmin/pmax`), `sunEffect()`, `groundEffect()`, vignette/post tone mapping.
- **Dependencies:** Shadertoy uniforms and GLSL derivative ops.
- **Integration role:** Shader asset for visual demo pipelines.
- **Risks:** Heavy math/loops can be costly; visual output sensitive to precision and driver behavior.
- **Study notes:** Useful study piece for SDF composition and stylized palette generation via HSV.

### `sources/desktop/gtk/demos/gtk-demo/nodewidget.c`
- **Purpose:** `NodeWidget` that displays a deserialized `GskRenderNode` from resource data.
- **Important symbols/config:** `node_widget_new(resource)`, `gsk_render_node_deserialize()`, scaling transform to fit ~100px.
- **Dependencies:** GResources, GSK render node/transform APIs.
- **Integration role:** Adapter to embed serialized render-node snapshots inside GTK widget tree.
- **Risks:** Missing explicit error checks for resource load/deserialize failures; `dispose()` unrefs `self->node` unconditionally.
- **Study notes:** Demonstrates render-node reuse without custom drawing code.

### `sources/desktop/gtk/demos/gtk-demo/nodewidget.h`
- **Purpose:** Header for `NodeWidget`.
- **Important symbols/config:** `NODE_TYPE_WIDGET`, `node_widget_new(const char *resource)`.
- **Dependencies:** GTK type system.
- **Integration role:** Enables other demos to instantiate node previews.
- **Risks:** API assumes resource path validity.
- **Study notes:** Minimal wrapper API, implementation logic is all in `.c`.

### `sources/desktop/gtk/demos/gtk-demo/none_cursor.png`
- **Purpose:** Binary PNG asset, likely transparent/blank cursor graphic.
- **Important symbols/config:** 32x32 RGBA PNG header visible in binary dump.
- **Dependencies:** Referenced by cursor-related demo/resource manifest elsewhere.
- **Integration role:** Data asset for custom cursor behavior tests.
- **Risks:** Binary-only here; semantics depend on external loader/reference.
- **Study notes:** Validate usage path in cursor demo if behavior seems missing.

### `sources/desktop/gtk/demos/gtk-demo/org.gtk.Demo4.appdata.xml.in`
- **Purpose:** AppStream metadata template for GTK Demo.
- **Important symbols/config:** `<id>org.gtk.Demo4</id>`, screenshots, homepage, translation domain `gtk40`, release version placeholder `@BUILD_VERSION@`.
- **Dependencies:** Meson `configure_file()` fills template and installs.
- **Integration role:** Software center metadata and release info for packaging.
- **Risks:** Screenshot URLs and contact info can age; template must match desktop ID.
- **Study notes:** Keep metadata IDs consistent with `.desktop` and app ID in `main.c`.

### `sources/desktop/gtk/demos/gtk-demo/org.gtk.Demo4.desktop`
- **Purpose:** Desktop launcher entry.
- **Important symbols/config:** `Exec=gtk4-demo`, `Icon=org.gtk.Demo4`, categories `Development;GTK;`.
- **Dependencies:** Installed by Meson; icon theme assets must include matching icon name.
- **Integration role:** OS/app-menu integration point.
- **Risks:** Exec/icon mismatch breaks launcher experience.
- **Study notes:** Simple but must stay synchronized with binary name and app ID branding.

### `sources/desktop/gtk/demos/gtk-demo/org.gtk.Demo4.gschema.xml`
- **Purpose:** GSettings schema for demo app preference enum.
- **Important symbols/config:** Enum `org.gtk.Demo4.Application.Color` (`red|green|blue`), schema key `color` default `'red'`.
- **Dependencies:** Compiled via `gnome.compile_schemas()`.
- **Integration role:** Persistent app setting backing preference demos.
- **Risks:** Enum nick changes are ABI/data-compat sensitive.
- **Study notes:** Minimal example of enum-backed key in GSettings schema.

### `sources/desktop/gtk/demos/gtk-demo/org.gtk.gtk4.NodeEditor.Devel.svg`
- **Purpose:** Complex SVG icon asset (NodeEditor development-themed).
- **Important symbols/config:** Multiple gradients/masks/clipPaths; layered node-like shapes.
- **Dependencies:** Used by SVG paintable demo (`paintable_svg.c`) via resource path.
- **Integration role:** Real-world vector asset for `GtkSvg` rendering/state testing.
- **Risks:** Complex filters/masks may render differently across backends.
- **Study notes:** Useful stress asset for SVG feature coverage.

### `sources/desktop/gtk/demos/gtk-demo/overlay.c`
- **Purpose:** Interactive `GtkOverlay` demo combining background grid and overlaid controls.
- **Important symbols/config:** `do_number()` writes clicked number into shared entry; decorative label marked `can-target=FALSE`.
- **Dependencies:** GTK overlay/grid/entry/button APIs.
- **Integration role:** Demonstrates overlay layering with mixed interactive/decorative widgets.
- **Risks:** Fixed sizes/text styling are demo-oriented, not adaptive UI best practice.
- **Study notes:** Good pattern for pointer passthrough via `gtk_widget_set_can_target(FALSE)`.

### `sources/desktop/gtk/demos/gtk-demo/overlay_decorative.c`
- **Purpose:** Overlay demo with decorative images and interactive scale controlling text margins.
- **Important symbols/config:** Global `GtkTextTag *tag`; `margin_changed()` updates text view left margin and tag spacing.
- **Dependencies:** Resource images `/overlay2/decor1.png` and `/overlay2/decor2.png`.
- **Integration role:** Shows combining non-interactive overlays with active controls.
- **Risks:** `tag` global is single-instance oriented; assumes one active demo window.
- **Study notes:** Demonstrates overlay placement using halign/valign anchors.

### `sources/desktop/gtk/demos/gtk-demo/pagesetup.c`
- **Purpose:** Unix-only page setup dialog demo (`GtkPageSetupUnixDialog`).
- **Important symbols/config:** `done_cb()` destroys dialog on response.
- **Dependencies:** `gtk/gtkunixprint.h`; only built on Unix per `meson.build`.
- **Integration role:** Printing settings demo independent of full print dialog.
- **Risks:** Platform-gated; unavailable on non-Unix builds.
- **Study notes:** Minimal modal-dialog lifecycle pattern.

### `sources/desktop/gtk/demos/gtk-demo/paint.c`
- **Purpose:** Advanced painting demo with stylus pressure/eraser and tablet pad actions.
- **Important symbols/config:** Custom `DrawingArea` widget; cairo backing surface; stylus gesture backlog handling; pad action table (`pad_actions`) mapping colors/brush controls.
- **Dependencies:** GTK gestures/controllers, GDK device tools, Cairo, translation macros.
- **Integration role:** Demonstrates realistic input stack integration (mouse/stylus/pad).
- **Risks:** Brush size from dial/strip is not clamped; heavy redraw on motion; assumes pad mapping availability.
- **Study notes:** Strong reference for custom widget lifecycle (`map/unmap/root/unroot`) plus offscreen surface persistence.

### `sources/desktop/gtk/demos/gtk-demo/paintable.c`
- **Purpose:** Baseline custom `GdkPaintable` implementation drawing a nuclear symbol.
- **Important symbols/config:** `GtkNuclearIcon` object, shared renderer `gtk_nuclear_snapshot()`, `get_flags()` returns static size+contents.
- **Dependencies:** GObject + GdkPaintable interface + GSK path/stroke.
- **Integration role:** Foundation used by later paintable demos (animated, symbolic, media stream).
- **Risks:** Rotation stored but immutable post-construction (intentional for static demo).
- **Study notes:** Canonical minimal paintable pattern with interface implementation.

### `sources/desktop/gtk/demos/gtk-demo/paintable.h`
- **Purpose:** Shared declarations for paintable demo family.
- **Important symbols/config:** `gtk_nuclear_snapshot()`, constructors for icon/animation/media stream.
- **Dependencies:** GTK types (`GdkPaintable`, `GtkMediaStream`).
- **Integration role:** Cross-file contract among paintable demo variants.
- **Risks:** API includes advanced constructors; callers must manage refs/lifetime.
- **Study notes:** Start here before reading paintable variant implementations.

### `sources/desktop/gtk/demos/gtk-demo/paintable_animated.c`
- **Purpose:** Animated `GdkPaintable` demo using timeout-driven rotation.
- **Important symbols/config:** `GtkNuclearAnimation`, `MAX_PROGRESS=500`, `gdk_paintable_invalidate_contents()` in timer step, `get_current_image()` for static snapshot.
- **Dependencies:** Base snapshot renderer from `paintable.c`.
- **Integration role:** Shows non-static paintable semantics and invalidation contract.
- **Risks:** Timer-based animation (10ms) not frame-clock synchronized; potential jitter.
- **Study notes:** Key learning point is implementing `get_current_image()` for non-static paintables.

### `sources/desktop/gtk/demos/gtk-demo/paintable_emblem.c`
- **Purpose:** Composite paintable overlaying emblem paintable atop base icon.
- **Important symbols/config:** `DemoIcon` (icon/emblem/flags), `demo_icon_new_with_paintable()`, invalidate propagation when emblem is dynamic.
- **Dependencies:** Icon theme lookup, base and animated paintables.
- **Integration role:** Demonstrates paintable composition and flag propagation.
- **Risks:** Ownership/ref semantics are implicit; first created icon in demo window is not explicitly unreffed before variable reuse.
- **Study notes:** Good reference for forwarding `invalidate-contents` from child paintables.

### `sources/desktop/gtk/demos/gtk-demo/paintable_mediastream.c`
- **Purpose:** Custom `GtkMediaStream` that renders animated nuclear icon as video.
- **Important symbols/config:** `DURATION` in microseconds, `play/pause/seek` vfuncs, `gtk_media_stream_update()`, stream prepared/ended notifications.
- **Dependencies:** Inherits `GtkMediaStream`; reuses paintable snapshot logic.
- **Integration role:** Demonstrates implementing a media stream backend with paintable output.
- **Risks:** Timer source lifecycle must remain correct across play/pause/finalize; no true async seek handling (immediate success only).
- **Study notes:** Excellent example of media clock progression using monotonic time deltas.

### `sources/desktop/gtk/demos/gtk-demo/paintable_svg.c`
- **Purpose:** Demo using `GtkSvg` paintable from resource or user-selected file.
- **Important symbols/config:** `_Open` file dialog with SVG/GPA filters; click gesture cycles SVG state (`0..63`).
- **Dependencies:** `GtkFileDialog`, `GtkSvg`, resource `org.gtk.gtk4.NodeEditor.Devel.svg`.
- **Integration role:** Bridges vector assets into scalable `GtkPicture`.
- **Risks:** Minimal error handling for failed open/load/parse; state-count assumption hardcoded.
- **Study notes:** Useful for modern async file dialog + dynamic paintable replacement pattern.

### `sources/desktop/gtk/demos/gtk-demo/paintable_symbolic.c`
- **Purpose:** Symbolic paintable demo that follows theme colors via `GtkSymbolicPaintable`.
- **Important symbols/config:** `WarningLevel` state machine; `snapshot_symbolic()` chooses background from symbolic warning/error colors.
- **Dependencies:** Paintable base renderer, symbolic color API.
- **Integration role:** Demonstrates theme-aware recoloring contract for custom paintables.
- **Risks:** Demo intentionally includes random window close behavior; not suitable as production UX pattern.
- **Study notes:** Key mechanism is calling `gtk_symbolic_paintable_snapshot_symbolic()` from regular snapshot.

### `sources/desktop/gtk/demos/gtk-demo/panes.c`
- **Purpose:** Basic `GtkPaned` demo with nested horizontal+vertical split.
- **Important symbols/config:** `gtk_paned_set_start_child/end_child`, shrink flags disabled for fixed behavior.
- **Dependencies:** Core GTK container widgets.
- **Integration role:** Intro example for adjustable split panes.
- **Risks:** Fixed-size non-resizable window limits behavior exploration.
- **Study notes:** Straightforward template for nested pane composition.

### `sources/desktop/gtk/demos/gtk-demo/password_entry.c`
- **Purpose:** Password entry demo with confirmation and default-action gating.
- **Important symbols/config:** Two `GtkPasswordEntry` widgets; `update_button()` enables Done only when non-empty and equal; peek icons enabled.
- **Dependencies:** GTK password entry and accessibility property APIs.
- **Integration role:** Demonstrates common password UX mechanics.
- **Risks:** Uses static globals for controls (single-window demo assumption).
- **Study notes:** Good reference for simple validation via `notify::text`.

### `sources/desktop/gtk/demos/gtk-demo/path_explorer.c`
- **Purpose:** Custom `PathExplorer` widget to inspect/visualize `GskPath` geometry, stroke/fill behavior, bounds, points, tangents, curvature.
- **Important symbols/config:** Extensive GObject properties (`path`, stroke params, dashes, start/end trim, colors, show flags); `_gsk_stroke_set_dashes()` parser; `update_path()/update_closest_point()/update_bounds()`.
- **Dependencies:** GTK snapshot/event controllers, GSK path measure APIs, Graphene math types.
- **Integration role:** Core interactive engine for path explorer demo UI.
- **Risks:** `path_explorer_snapshot()` uses widget width for both width and height (likely bug); `path_explorer_set_path()` assumes non-null path; dash parsing reports warnings but no user-facing errors.
- **Study notes:** Rich example of property-driven custom rendering with geometry introspection overlays.

### `sources/desktop/gtk/demos/gtk-demo/path_explorer.h`
- **Purpose:** Public declaration for `PathExplorer`.
- **Important symbols/config:** Final type declaration and `path_explorer_new()`.
- **Dependencies:** GTK type macros.
- **Integration role:** Used by builder/UI layer in `path_explorer_demo.c`.
- **Risks:** No high-level API wrappers; expects property-based configuration externally.
- **Study notes:** All behavior is exposed through GObject properties rather than custom methods.

### `sources/desktop/gtk/demos/gtk-demo/path_explorer_demo.c`
- **Purpose:** Window-level demo wiring UI controls to `PathExplorer`.
- **Important symbols/config:** Resource-loaded UI/CSS; bidirectional binding with transforms `path_to_text()` and `text_to_path()` between entry text and `path` property.
- **Dependencies:** `path_explorer.h`, `range-editor.h`, resources `/path_explorer_demo/*`.
- **Integration role:** Presentation shell around `PathExplorer` engine.
- **Risks:** Invalid path text can parse to `NULL`; downstream setter may not tolerate null safely.
- **Study notes:** Good example of `g_object_bind_property_full()` with custom transform functions.

### `sources/desktop/gtk/demos/gtk-demo/path_explorer_demo.css`
- **Purpose:** Styling for path explorer demo UI and custom `rangeeditor` widget.
- **Important symbols/config:** Light/dark CSS variables; custom trough/highlight/slider/mark visuals.
- **Dependencies:** Loaded via `gtk_css_provider_load_from_resource()` in demo code.
- **Integration role:** Makes custom controls visually coherent and theme-adaptive.
- **Risks:** Relies on widget CSS node names/classes (`rangeeditor`, `.pathexplorer`) staying stable.
- **Study notes:** Clear pattern for scoped demo styling with color-scheme media queries.

