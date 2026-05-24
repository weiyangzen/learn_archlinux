# Research: sources/desktop/gtk/demos/gtk-demo/gtk-logo-interactive.svg

Source group: `group-010379-4b9f85659828`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/demos/gtk-demo/glarea.c`
- **Purpose:** Minimal `GtkGLArea` demo rendering a rotating colored triangle with X/Y/Z sliders.
- **Important symbols/config:** `rotation_angles[]`, `vertex_data`, `init_buffers()`, `create_shader()/init_shaders()`, `compute_mvp()`, `render()`, `realize()/unrealize()`.
- **Dependencies:** GTK4 (`GtkGLArea`, signals), GDK GL API selection (GL vs GLES), Epoxy OpenGL, GResource shader files.
- **Integration role:** Demo entrypoint `do_glarea()` toggles window visibility; GL resource lifecycle tied to widget realize/unrealize.
- **Risks/study notes:** Uses manual matrix math and raw GL state; shader/resource path mismatch or GL context errors fail rendering. Good reference for GL-in-GTK lifecycle patterns.

### `sources/desktop/gtk/demos/gtk-demo/glowingstars.glsl`
- **Purpose:** Shadertoy-style full-screen fragment effect (“flying through glowing stars”).
- **Important symbols/config:** `mainImage`, `effect`, `color`, `planeCol`, utility macros (`TIME`, `RESOLUTION`, `MROT`, `SABS`), layered plane loop (`furthest=6`).
- **Dependencies:** Expects Shadertoy uniforms (`iTime`, `iResolution`, derivatives `dFdy`).
- **Integration role:** Likely loaded by `GtkShadertoy` demo as user fragment body.
- **Risks/study notes:** Performance-sensitive on weaker GPUs; depends on derivative support and precision behavior across GL/GLES.

### `sources/desktop/gtk/demos/gtk-demo/gnome-applets.png`
- **Purpose:** Binary PNG asset (32x32-ish icon-sized art).
- **Important symbols/config:** Not source-readable in text dump.
- **Dependencies:** Resource pipeline (GResource) when referenced by demos.
- **Integration role:** Visual asset for icon/image demos.
- **Risks/study notes:** No semantic metadata visible here; verify license/provenance and scaling quality in HiDPI contexts.

### `sources/desktop/gtk/demos/gtk-demo/gnome-calendar.png`
- **Purpose:** Binary PNG asset.
- **Important symbols/config:** Not inspectable as code.
- **Dependencies:** GDK image/pixbuf loaders via resource or file APIs.
- **Integration role:** Demo icon art.
- **Risks/study notes:** Treat as opaque binary; check usage sites for expected size/theme behavior.

### `sources/desktop/gtk/demos/gtk-demo/gnome-foot.png`
- **Purpose:** Binary PNG asset.
- **Important symbols/config:** Opaque image data.
- **Dependencies:** GTK image stack.
- **Integration role:** Icon/image showcase content.
- **Risks/study notes:** Potential raster scaling artifacts vs symbolic/SVG alternatives.

### `sources/desktop/gtk/demos/gtk-demo/gnome-fs-directory.png`
- **Purpose:** Directory icon PNG used by filesystem-style icon view.
- **Important symbols/config:** Referenced by `iconview.c` as `FOLDER_NAME`.
- **Dependencies:** `gdk_pixbuf_new_from_resource`.
- **Integration role:** Distinguishes directory rows in icon model.
- **Risks/study notes:** Hardcoded resource path coupling (`/iconview/...`); missing resource asserts/crashes.

### `sources/desktop/gtk/demos/gtk-demo/gnome-fs-regular.png`
- **Purpose:** File icon PNG used by icon view demo.
- **Important symbols/config:** Referenced by `iconview.c` as `FILE_NAME`.
- **Dependencies:** GdkPixbuf resource loading.
- **Integration role:** Non-directory item visualization.
- **Risks/study notes:** Same resource-path fragility as directory icon.

### `sources/desktop/gtk/demos/gtk-demo/gnome-gimp.png`
- **Purpose:** Binary PNG asset.
- **Important symbols/config:** Opaque.
- **Dependencies:** Image loaders/resource system.
- **Integration role:** General icon demo asset.
- **Risks/study notes:** Validate theme consistency; raster-only.

### `sources/desktop/gtk/demos/gtk-demo/gnome-gmush.png`
- **Purpose:** Binary PNG asset.
- **Important symbols/config:** Opaque.
- **Dependencies:** GTK image rendering.
- **Integration role:** Icon/image demo content.
- **Risks/study notes:** No programmatic metadata; usage must be found externally.

### `sources/desktop/gtk/demos/gtk-demo/gnome-gsame.png`
- **Purpose:** Binary PNG asset.
- **Important symbols/config:** Opaque.
- **Dependencies:** Image pipeline.
- **Integration role:** Visual sample asset.
- **Risks/study notes:** Same as other PNG assets.

### `sources/desktop/gtk/demos/gtk-demo/gnu-keys.png`
- **Purpose:** Binary PNG asset.
- **Important symbols/config:** Opaque.
- **Dependencies:** Resource/image APIs.
- **Integration role:** Demo imagery.
- **Risks/study notes:** Ensure licensing/source records maintained outside file.

### `sources/desktop/gtk/demos/gtk-demo/graphwidget.c`
- **Purpose:** Custom `GtkWidget` that draws an animated stroked waveform path.
- **Important symbols/config:** `GraphWidget` private fields (`path`, `stroke`, `period`, `amplitude`), `update_path()`, frame `tick_cb`, `snapshot`, `measure`.
- **Dependencies:** GTK4 snapshot API, GSK (`GskPathBuilder`, `GskStroke`), Graphene points.
- **Integration role:** Reusable demo widget for lightweight animated vector graphics.
- **Risks/study notes:** `sin(angle)` uses degree-like angle without radian conversion; animation speed/shape may be unintuitive. Tick callback ID not explicitly removed in dispose (relies on widget teardown behavior).

### `sources/desktop/gtk/demos/gtk-demo/graphwidget.h`
- **Purpose:** Public type declaration for `GraphWidget`.
- **Important symbols/config:** `GRAPH_TYPE_WIDGET`, `G_DECLARE_FINAL_TYPE`, `graph_widget_new()`.
- **Dependencies:** GTK type system macros.
- **Integration role:** Include for consumers creating graph widgets.
- **Risks/study notes:** Minimal API surface; no property-based configuration exposed.

### `sources/desktop/gtk/demos/gtk-demo/gtk-logo-interactive.svg`
- **Purpose:** Interactive SVG variant of GTK logo with focus/active behavior and SMIL animations.
- **Important symbols/config:** `<animateTransform id='rotate'>`, `<animate id='blink'>`, anchor links to animation IDs, CSS focus/active rules.
- **Dependencies:** SVG/SMIL support in renderer.
- **Integration role:** Demonstrates interactive vector asset behavior.
- **Risks/study notes:** Contains malformed-looking standalone `/>` after `animateTransform`; portability of SMIL interactions varies across renderers.

### `sources/desktop/gtk/demos/gtk-demo/gtk-logo.svg`
- **Purpose:** Static GTK logo source SVG (Inkscape-authored).
- **Important symbols/config:** Three colored faces + line details (`path6976`..`path6984`), extensive metadata.
- **Dependencies:** SVG renderer.
- **Integration role:** Canonical static logo asset; likely basis for derived variants.
- **Risks/study notes:** Includes authoring metadata noise; can be cleaned for smaller distribution if needed.

### `sources/desktop/gtk/demos/gtk-demo/gtk_logo_cursor.png`
- **Purpose:** Binary PNG cursor/logo asset.
- **Important symbols/config:** Opaque.
- **Dependencies:** Image loading/rendering.
- **Integration role:** Likely cursor-related visual in a demo.
- **Risks/study notes:** Cursor hotspot and scale behavior not visible from binary dump alone.

### `sources/desktop/gtk/demos/gtk-demo/gtkfishbowl.c`
- **Purpose:** Custom container animating many child widgets (“fish”) and optionally auto-benchmarking count to match refresh capacity.
- **Important symbols/config:** Properties `animating`, `benchmark`, `count`, `framerate`, `update-delay`; internal `GtkFishbowlChild` with normalized positions/velocities; `gtk_fishbowl_tick()`, `gtk_fishbowl_do_update()`.
- **Dependencies:** GTK widget sizing/allocation, frame clock/timings, GLib hash tables, GObject properties.
- **Integration role:** Performance/animation stress harness for arbitrary widget creation function.
- **Risks/study notes:** Benchmark feedback loop can oscillate; relies on frame timing quality. Child order/removal via `gtk_widget_get_first_child()` is simplistic but acceptable for demo behavior.

### `sources/desktop/gtk/demos/gtk-demo/gtkfishbowl.h`
- **Purpose:** Public API for `GtkFishbowl`.
- **Important symbols/config:** Type macros, `GtkFishCreationFunc`, getters/setters for count/animating/benchmark/framerate/update delay, `set_creation_func`.
- **Dependencies:** GTK/GObject C type macros.
- **Integration role:** Contract for fishbowl users.
- **Risks/study notes:** Legacy macro style (not `G_DECLARE_*`); still valid but more verbose.

### `sources/desktop/gtk/demos/gtk-demo/gtkgears.c`
- **Purpose:** GTK GLArea port of classic gears demo with shader lighting and FPS label support.
- **Important symbols/config:** Gear geometry generation (`create_gear`), matrix math helpers (`multiply/rotate/translate/perspective/invert`), GL shader setup for GL/GLES, tick-driven `angle`.
- **Dependencies:** GTK4 `GtkGLArea`, Epoxy/OpenGL, frame clock, math library.
- **Integration role:** Advanced GL demo showcasing custom geometry, transforms, and animation loop integration.
- **Risks/study notes:** Shader compile/link errors only logged (debug) not surfaced as UI errors; manual matrix code assumes rigid transform in `invert()`.

### `sources/desktop/gtk/demos/gtk-demo/gtkgears.h`
- **Purpose:** Public API for `GtkGears`.
- **Important symbols/config:** Axis enum (`X/Y/Z`), type macros, `gtk_gears_set_axis/get_axis`, `gtk_gears_set_fps_label`.
- **Dependencies:** GTK type system.
- **Integration role:** Enables embedding gears widget and external control UI.
- **Risks/study notes:** No property APIs; axis bounds checked in functions.

### `sources/desktop/gtk/demos/gtk-demo/gtkshadertoy.c`
- **Purpose:** `GtkGLArea` wrapper emulating Shadertoy pipeline with editable `mainImage` fragment logic.
- **Important symbols/config:** Shader prefix/suffix concatenation per API, uniforms (`iResolution`, `iTime`, `iTimeDelta`, `iFrame`, `iMouse`), drag gestures updating mouse uniforms, hot shader reload via `image_shader_dirty`.
- **Dependencies:** GTK4 GLArea, Epoxy GL, GError/GDK GL error domain, gestures/event controllers.
- **Integration role:** Interactive shader playground in GTK demos.
- **Risks/study notes:** Uniform set is partial vs full Shadertoy contract (`iChannel*` declared but not bound). Compilation errors are propagated to `GtkGLArea` error state.

### `sources/desktop/gtk/demos/gtk-demo/gtkshadertoy.h`
- **Purpose:** Public API for shader toy widget.
- **Important symbols/config:** Type macros, constructor, getter/setter for image shader source.
- **Dependencies:** GTK type system.
- **Integration role:** External controls can inject fragment code.
- **Risks/study notes:** Raw shader string API implies caller must manage GLSL compatibility.

### `sources/desktop/gtk/demos/gtk-demo/headerbar.c`
- **Purpose:** Demo of `GtkHeaderBar` composition and titlebar usage.
- **Important symbols/config:** Start/end packing, linked nav buttons, switch with accessibility label, custom title.
- **Dependencies:** GTK widgets (`GtkHeaderBar`, `GtkWindowControls` behavior implicit via titlebar).
- **Integration role:** Simple reference pattern for modern titlebars.
- **Risks/study notes:** Demo toggles window destroy/restore; no complex state handling.

### `sources/desktop/gtk/demos/gtk-demo/help-overlay.ui`
- **Purpose:** UI definition for keyboard shortcuts overlay (`GtkShortcutsWindow`).
- **Important symbols/config:** Section/group “General”, shortcuts for `F1` and `Ctrl+Q`.
- **Dependencies:** GTK Builder XML and shortcuts widgets.
- **Integration role:** Plug-in help overlay resource for app-level shortcut discovery.
- **Risks/study notes:** Static content only; no platform-conditional accelerator variants.

### `sources/desktop/gtk/demos/gtk-demo/hsla.c`
- **Purpose:** Color space conversion helpers between `GdkRGBA` and custom `GdkHSLA`.
- **Important symbols/config:** `_gdk_hsla_init_from_rgba`, `_gdk_rgba_init_from_hsla`.
- **Dependencies:** GDK color structs, GLib assertions.
- **Integration role:** Utility for demos needing hue/saturation/lightness manipulation.
- **Risks/study notes:** Float equality and branch logic are standard but may accumulate precision error in repeated roundtrips.

### `sources/desktop/gtk/demos/gtk-demo/hsla.h`
- **Purpose:** Struct and function declarations for HSLA utilities.
- **Important symbols/config:** `GdkHSLA {hue,saturation,lightness,alpha}`.
- **Dependencies:** GDK headers.
- **Integration role:** Shared interface for color conversion helpers.
- **Risks/study notes:** Internal-style names (`_gdk_*`) in demo tree could be confused with private library APIs.

### `sources/desktop/gtk/demos/gtk-demo/hypertext.c`
- **Purpose:** Demonstrates hyperlink-like behavior, embedded icons/widgets, and text interactions inside `GtkTextView`.
- **Important symbols/config:** `insert_link`, `show_page`, `follow_if_link`, cursor switching logic, click/key controllers, `say_word` spawning `espeak-ng`.
- **Dependencies:** GTK text buffer/tags/anchors/controllers, GDK key symbols, external `espeak-ng`.
- **Integration role:** Rich-text interaction example beyond styling-only tags.
- **Risks/study notes:** Uses global `hovering_over_link` state (not per-widget); TTS command availability is environment-dependent.

### `sources/desktop/gtk/demos/gtk-demo/iconscroll.c`
- **Purpose:** Scrolling benchmark demo cycling through many heavy content types.
- **Important symbols/config:** `scroll_cb` auto-bounce adjustments, `set_widget_type()`, many `populate_*` content builders, FPS updater.
- **Dependencies:** GTK scrolling/adjustments, builder callbacks, external helper functions (`create_icon_by_id`, `create_weather_view`, etc.), GResource files.
- **Integration role:** Stress/regression surface for scrolling performance across widgets/render paths.
- **Risks/study notes:** Static globals make single-instance assumptions; large model sizes (e.g., 2,097,152 items) are intentionally stressy.

### `sources/desktop/gtk/demos/gtk-demo/iconscroll.ui`
- **Purpose:** Builder UI for iconscroll window/chrome.
- **Important symbols/config:** Header bar prev/next buttons bound to C callbacks; FPS label; `GtkScrolledWindow` with custom adjustments.
- **Dependencies:** GtkBuilder + cscope callback registration.
- **Integration role:** Declarative shell around runtime-populated benchmark content.
- **Risks/study notes:** Callback names must match cscope registration exactly.

### `sources/desktop/gtk/demos/gtk-demo/iconview.c`
- **Purpose:** Deprecated `GtkIconView` basics demo for filesystem browsing.
- **Important symbols/config:** Columns (`COL_PATH`, `COL_DISPLAY_NAME`, etc.), `fill_store`, directory-first `sort_func`, activation navigation, Up/Home controls.
- **Dependencies:** `GtkListStore`, `GtkIconView`, `GDir`, `GdkPixbuf` resource icons.
- **Integration role:** Legacy model/view and icon grid behavior reference.
- **Risks/study notes:** Uses global mutable `parent`; hidden files skipped; starts at `/`, which may vary by permissions/content.

### `sources/desktop/gtk/demos/gtk-demo/iconview_edit.c`
- **Purpose:** Deprecated `GtkIconView` editing + drag-reorder demo.
- **Important symbols/config:** Editable text renderer, custom pixbuf color renderer (`set_cell_color`), reorderable model.
- **Dependencies:** `GtkCellLayout`, `GtkCellRendererText/Pixbuf`, `GdkRGBA` parsing.
- **Integration role:** Demonstrates cell renderer wiring and inline edits.
- **Risks/study notes:** User-entered color names accepted via parser; invalid names produce black/default visualization.

### `sources/desktop/gtk/demos/gtk-demo/image_filtering.c`
- **Purpose:** Demo host for GPU-based image filtering with async image loading.
- **Important symbols/config:** Async `GTask` loader (`open_file_async`), wait cursor handling, builder/CScope wiring, `GtkFilterPaintable` and `ComponentFilter` type ensure.
- **Dependencies:** GTK file dialog, GDK texture loading, custom paintable/filter types, CSS/UI resources.
- **Integration role:** Controller/bootstrap layer for filtering UI.
- **Risks/study notes:** Errors printed to stdout/stderr only; no in-UI error state besides cursor reset path.

### `sources/desktop/gtk/demos/gtk-demo/image_filtering.css`
- **Purpose:** Minimal styling for filtering sidebar.
- **Important symbols/config:** `.sidebar` padding and `border-spacing`.
- **Dependencies:** CSS class application in UI file.
- **Integration role:** Small layout polish.
- **Risks/study notes:** Very limited styling; visual behavior mostly driven by default theme.

### `sources/desktop/gtk/demos/gtk-demo/image_filtering.ui`
- **Purpose:** Full declarative UI for filter controls + picture viewport.
- **Important symbols/config:** Headerbar open/toggle buttons; revealer-bound sidebar; adjustments for brightness/contrast/saturation/etc; `ComponentFilter` controls; bindings into `GtkFilterPaintable`.
- **Dependencies:** Custom widget types (`GtkFilterPaintable`, `ComponentFilter`), resource icons, GtkBuilder binding expressions.
- **Integration role:** Primary dataflow wiring from controls to filter properties.
- **Risks/study notes:** Heavy reliance on property names/types; binding mismatch would silently break filter behavior.

### `sources/desktop/gtk/demos/gtk-demo/image_scaling.c`
- **Purpose:** Demo using custom `ImageView` for zoom/rotate/filter with async file loading and cancellation.
- **Important symbols/config:** `open_file_async`, `rotate()`, scale↔zoom binding transforms (`pow/log2`), Escape shortcut to cancel loading, demo presets.
- **Dependencies:** `ImageView` custom widget, GTK file dialog/shortcuts, `GCancellable`, `GTask`.
- **Integration role:** Shows integration of async IO + custom widget actions.
- **Risks/study notes:** Global `cancellable` tied to window lifecycle; cancellation UX depends on root cursor reset path.

### `sources/desktop/gtk/demos/gtk-demo/images.c`
- **Purpose:** Multi-case image demo (resource image, GIF animation, symbolic icon, stateful/path SVG animation, video, widget paintable).
- **Important symbols/config:** `pixbuf_paintable_new_from_resource`, `gtk_svg_widget_new` resources, `gtk_video_new_for_resource`, sensitivity toggle callback.
- **Dependencies:** GTK image/picture/video APIs, custom paintable widget helpers.
- **Integration role:** Broad showcase of paintable/media sources in GTK.
- **Risks/study notes:** Mixed asset types imply different runtime backends/codecs; video playback depends on media support stack.

### `sources/desktop/gtk/demos/gtk-demo/imageview.c`
- **Purpose:** Custom image widget supporting scale, rotation, scaling filter, gestures, context menu actions, and tooltip diagnostics.
- **Important symbols/config:** GObject properties (`texture`, `scale`, `angle`, `filter`), `snapshot` transform pipeline, gesture callbacks, action callbacks (`zoom.*`, `rotate`), template child `menu`.
- **Dependencies:** GTK snapshot/transforms, GSK scaling filters, gestures/controllers, template resource.
- **Integration role:** Core reusable component for image scaling demo.
- **Risks/study notes:** Tooltip strings contain UTF-8 literals as escapes; angle snapping in rotate gesture is coarse (`90 * round(delta/10deg)`), intentionally demo-like.

### `sources/desktop/gtk/demos/gtk-demo/imageview.h`
- **Purpose:** Public declaration for `ImageView`.
- **Important symbols/config:** `IMAGE_TYPE_VIEW`, final type declaration, `image_view_new(resource)`.
- **Dependencies:** GTK type system.
- **Integration role:** Consumer include for constructing widget.
- **Risks/study notes:** Constructor only accepts resource path (not file/paintable directly).

### `sources/desktop/gtk/demos/gtk-demo/imageview.ui`
- **Purpose:** Template/menu for `ImageView`.
- **Important symbols/config:** `GMenu` model actions (`zoom.in/out/reset`, `rotate 90`), tooltip signal, right-click + touch click, zoom/rotate gestures, popover config.
- **Dependencies:** Template binding to class-installed actions/callbacks.
- **Integration role:** Declarative interaction layer for custom widget.
- **Risks/study notes:** Action names are string-coupled to C class action registration.

### `sources/desktop/gtk/demos/gtk-demo/infobar.c`
- **Purpose:** Demonstrates different `GtkInfoBar` message types and response handling.
- **Important symbols/config:** `on_bar_response`, multiple bars (`INFO/WARNING/QUESTION/ERROR/OTHER`), toggle buttons bound to `revealed`.
- **Dependencies:** GTK infobar APIs, deprecated block for legacy symbols.
- **Integration role:** UX pattern sample for inline notifications.
- **Risks/study notes:** Response dialog is simplistic; demo toggles visibility rather than modeling app state transitions.

### `sources/desktop/gtk/demos/gtk-demo/language-names.c`
- **Purpose:** Maps language codes/tags to localized display names (Windows and non-Windows paths).
- **Important symbols/config:** `language_map` hash table; Windows locale enumeration callback; non-Windows ISO-639 XML parser (`languages_parse_start_tag`), `get_language_name_for_tag()` special cases.
- **Dependencies:** GLib/GIO, gettext domains (`iso_639*`), HarfBuzz (`hb_ot_tag_to_language`), Pango.
- **Integration role:** Utility backend for language label display in text/font-related demos.
- **Risks/study notes:** External data path assumptions (`/usr/share/xml/iso-codes`); parser alloc/free patterns should be reviewed (context free via `g_free(ctx)` looks suspicious vs dedicated free API).

### `sources/desktop/gtk/demos/gtk-demo/language-names.h`
- **Purpose:** Public declarations for language-name lookup helpers.
- **Important symbols/config:** `get_language_name`, `get_language_name_for_tag`.
- **Dependencies:** Pango language type, HarfBuzz tag integration via caller.
- **Integration role:** Header-level contract for lookup utility.
- **Risks/study notes:** Returns internal table pointers (`const char*`); caller should treat as non-owning.

