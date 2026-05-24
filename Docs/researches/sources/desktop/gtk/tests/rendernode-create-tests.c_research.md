# Research: sources/desktop/gtk/tests/rendernode-create-tests.c

Source group: `group-010715-b6b7fef41f14`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/gtk/tests/animated-resizing.c`
- **Purpose:** Stress-test frame pacing while animating both heavy drawing and window size changes.
- **Important symbols/config:** `RADIUS/DIAMETER`, `WIDTH/HEIGHT`, `WINDOW_SIZE_JITTER`, `CYCLE_TIME`, CLI options `--factor` and `--no-resize`; `on_draw`, `on_frame`, tick-driven `resize_idle`.
- **Dependencies:** GTK4 draw/tick APIs, Cairo, `frame-stats` helper.
- **Integration role:** One of the performance microbench tests in `meson.build` (linked with `frame-stats.c` + `variable.c`).
- **Risks/study notes:** `destroy` is connected with `NULL` user data but `quit_cb` dereferences it (`gboolean *done`) -> likely crash/invalid access on close. RNG is recreated every frame with fixed seed, so visual pattern is deterministic each frame.

### FILE: `sources/desktop/gtk/tests/animated-revealing.c`
- **Purpose:** Benchmark/observe `GtkRevealer` transition behavior under continuous reveal/hide toggling.
- **Important symbols/config:** Global `reveal_time`; CLI `--time`; `toggle_reveal` connected to `map` and `notify::child-revealed`; CSS with `text-shadow`.
- **Dependencies:** GTK4 widgets/layout/CSS, `frame-stats`.
- **Integration role:** Companion performance test for animation smoothness and frame stats.
- **Risks/study notes:** Creates a tight perpetual toggle loop; useful for stress, not normal UX behavior.

### FILE: `sources/desktop/gtk/tests/apple-red.png`
- **Purpose:** Test image asset fixture (used by app chooser tests as default file target).
- **Important symbols/config:** PNG RGBA, 48x48 (from IHDR).
- **Dependencies:** Loaded via GDK/GTK texture or file APIs by tests.
- **Integration role:** Runtime resource for file-based test scenarios.
- **Risks/study notes:** Binary fixture only; no code logic.

### FILE: `sources/desktop/gtk/tests/bigfont.c`
- **Purpose:** Custom widget that scales text to fill available widget space.
- **Important symbols/config:** `DemoWidget` subclass of `GtkWidget`; custom `snapshot`; Pango font scaling via measured layout size; CSS sets `Cantarell` weight 520.
- **Dependencies:** GTK snapshot pipeline, Pango layout/font APIs.
- **Integration role:** Typography/rendering behavior demo.
- **Risks/study notes:** Scale heuristic uses `size * scale * 0.5`; visually tuned, not typography-accurate. No custom measure func, so parent sizing defaults may be surprising.

### FILE: `sources/desktop/gtk/tests/callbackcursor.c`
- **Purpose:** Demonstrate dynamic cursor generation via `gdk_cursor_new_from_callback`.
- **Important symbols/config:** `cursor_callback` loads/scales an SVG (`gtk-logo.svg`) per cursor size/scale and reports hotspot/size.
- **Dependencies:** GTK/GDK cursor APIs, `GdkPixbuf` file loader, texture creation.
- **Integration role:** Cursor pipeline test for callback-backed cursors and scale-factor handling.
- **Risks/study notes:** Main loop uses `done` but never wires a destroy handler, so process does not terminate naturally via window close in current code.

### FILE: `sources/desktop/gtk/tests/devicepixels.c`
- **Purpose:** Explore precise device-pixel alignment when rendering textures under scale/transforms.
- **Important symbols/config:** `DemoImage` widget with custom `measure`/`snapshot`; listens to `notify::scale`; converts coordinates widget->native->surface->device and rounds.
- **Dependencies:** GTK native/surface APIs, `GdkTexture`, `GdkMemoryTexture`, Graphene.
- **Integration role:** Diagnostic tool for HiDPI crispness and transform correctness.
- **Risks/study notes:** Very verbose `g_print` tracing; assumes transform math remains valid across backends. Rounding strategy (`ceil`) may bias placement.

### FILE: `sources/desktop/gtk/tests/dialog.ui`
- **Purpose:** Builder UI definition for a “Join Chat Room” dialog with header bar and stacked content.
- **Important symbols/config:** `GtkDialog` with `use_header_bar`, custom action widgets (`cancel_button`, `confirm_button`), `GtkEntryCompletion`, `GtkStack` page `main`.
- **Dependencies:** GTK Builder XML, runtime code that loads ids/actions.
- **Integration role:** Fixture for dialog and template tests.
- **Risks/study notes:** Relies on external controller code for actions/state transitions; XML itself is static layout.

### FILE: `sources/desktop/gtk/tests/frame-stats.c`
- **Purpose:** Shared frame timing statistics collector (frame rate + latency estimate).
- **Important symbols/config:** CLI opts `--max-statistics`, `--machine-readable`, `--statistics-time`; `FrameStats` struct with `Variable latency`; `on_frame_clock_after_paint`.
- **Dependencies:** GTK/GDK frame clock/timings, `variable.h` math helper.
- **Integration role:** Reused by multiple perf tests (`animated-*`, `scrolling-performance`, etc.).
- **Risks/study notes:** Uses `exit(0)` when max stats reached (hard process exit). Latency formula depends on timing availability and assumptions about presentation interval midpoint.

### FILE: `sources/desktop/gtk/tests/frame-stats.h`
- **Purpose:** Public API for frame stats helper.
- **Important symbols/config:** `frame_stats_add_options`, `frame_stats_ensure`.
- **Dependencies:** GTK types.
- **Integration role:** Included by performance test programs.
- **Risks/study notes:** Thin interface; behavior details are in `frame-stats.c`.

### FILE: `sources/desktop/gtk/tests/gnome-textfile.png`
- **Purpose:** PNG fixture asset.
- **Important symbols/config:** PNG RGBA, 48x52 (from IHDR).
- **Dependencies:** Used by image/texture tests when referenced.
- **Integration role:** Test data.
- **Risks/study notes:** Binary data only.

### FILE: `sources/desktop/gtk/tests/gradient1.png`
- **Purpose:** Gradient PNG test fixture.
- **Important symbols/config:** PNG RGB, 100x100 (from IHDR), tagged as gnome-screenshot output.
- **Dependencies:** Loaded by image-related tests.
- **Integration role:** Visual baseline/fixture.
- **Risks/study notes:** Binary asset only.

### FILE: `sources/desktop/gtk/tests/gtkgears.c`
- **Purpose:** GL rendering demo/widget (classic gears) for `GtkGLArea`, including shader setup and FPS tracking.
- **Important symbols/config:** `GtkGears` private state (`vao`, `program`, VBOs, uniforms, `view_rot`, `angle`, `fps_label`), mesh generation (`create_gear`), matrix math helpers, GLES vs GL shader strings, tick-based animation.
- **Dependencies:** GTK GLArea lifecycle, Epoxy OpenGL, GDK frame clock.
- **Integration role:** Reused by GL tests (e.g., `testglblending` extra source).
- **Risks/study notes:** Manual GL resource management is correct but sensitive; matrix helpers assume translation+rotation inversion path. Debug shader logs always printed.

### FILE: `sources/desktop/gtk/tests/gtkgears.h`
- **Purpose:** Public interface for `GtkGears`.
- **Important symbols/config:** Axis enum (`GTK_GEARS_X/Y/Z_AXIS`), constructors/getters/setters, fps label setter.
- **Dependencies:** GTK type system (`GtkGLArea` subclass exposure).
- **Integration role:** Consumed by tests embedding gears widget.
- **Risks/study notes:** Classic manual cast macros (not `G_DECLARE_*`), but straightforward.

### FILE: `sources/desktop/gtk/tests/imagednd.c`
- **Purpose:** Async drag-and-drop receiver for image MIME types; saves dropped data to disk and displays it.
- **Important symbols/config:** Accepted MIME list (`svg/png/jpeg/tiff`), `DropData` lifetime struct, async chain: `gdk_drop_read_async` -> `drop_done` -> `g_output_stream_splice_async` -> `save_finish`.
- **Dependencies:** GTK DnD controller APIs, GIO streams/files.
- **Integration role:** DnD I/O behavior test.
- **Risks/study notes:** Saves into fixed filenames in cwd (`dropped.*`), potential overwrite. Like some tests here, no destroy signal to set `done`, so loop may not exit on close.

### FILE: `sources/desktop/gtk/tests/input.c`
- **Purpose:** Example wiring of `GtkIMContext` into a custom widget.
- **Important symbols/config:** `DemoWidget` stores `GtkIMContext` + `PangoLayout`; `commit` and `preedit-changed` callbacks update rendered text/attrs; key controller attached with IM context.
- **Dependencies:** GTK input method APIs, Pango.
- **Integration role:** IME integration reference test.
- **Risks/study notes:** Backspace handling is custom and simplistic (clears full text); deprecated APIs intentionally allowed.

### FILE: `sources/desktop/gtk/tests/listmodel.c`
- **Purpose:** Demonstrate one `GListStore` bound simultaneously to `GtkListBox` and `GtkFlowBox`.
- **Important symbols/config:** Custom `MyObject` (`label`, `id` properties), `create_widget`, `compare_items`, mutation actions `add_some`/`remove_some`.
- **Dependencies:** GObject properties, list model binding APIs.
- **Integration role:** Model-view synchronization test under frequent insert/remove.
- **Risks/study notes:** Infinite main loop (`while (TRUE)`); intended as interactive stress test.

### FILE: `sources/desktop/gtk/tests/merge-1.ui`
- **Purpose:** UIManager-style menu/toolbar merge fixture (legacy XML format).
- **Important symbols/config:** `menubar`, `toolbar`, placeholders (`TestPlaceholder`, `ToolbarPlaceholder`), action names.
- **Dependencies:** Legacy merge logic in corresponding tests.
- **Integration role:** Baseline layer in merge scenario.
- **Risks/study notes:** Legacy format; only meaningful with old merge test harness.

### FILE: `sources/desktop/gtk/tests/merge-2.ui`
- **Purpose:** Second merge fragment adding menu items/separators/popups to same action tree.
- **Important symbols/config:** `position="top"`, repeated separators, popup definition for `FileMenu`.
- **Dependencies:** Same merge test harness.
- **Integration role:** Tests conflict/ordering behavior in merged UI trees.
- **Risks/study notes:** Behavior depends on deterministic merge rules.

### FILE: `sources/desktop/gtk/tests/merge-3.ui`
- **Purpose:** Third merge fragment, adds alternate `New` action and justify-related menu/tool items.
- **Important symbols/config:** `JustifyMenu`, `JustifyToolItems` placeholder population.
- **Dependencies:** Legacy UI merge engine.
- **Integration role:** Extended merge case including placeholders and toolbar action binding.
- **Risks/study notes:** Uses string action ids (`justify-left`, etc.) that must exist in runtime action group.

### FILE: `sources/desktop/gtk/tests/meson.build`
- **Purpose:** Build manifest for GTK test executables in this directory.
- **Important symbols/config:** `gtk_tests` list with optional extra sources/libs; platform conditionals (`os_unix`, `os_linux`, `x11_enabled`); runtime define `-DGTK_SRCDIR=...`.
- **Dependencies:** Meson, `libgtk_dep`, `libm`, optional `librsvg-2.0`.
- **Integration role:** Central wiring for compiling all test binaries.
- **Risks/study notes:** Runtime file-loading tests depend on `GTK_SRCDIR`; missing optional deps silently skip related tests.

### FILE: `sources/desktop/gtk/tests/motion-compression.c`
- **Purpose:** Visualize pointer-motion event handling under artificial processing delay.
- **Important symbols/config:** Global `GtkAdjustment` controls per-event `g_usleep`; motion callback updates cursor position; drawing area renders marker.
- **Dependencies:** GTK event controllers, Cairo draw function.
- **Integration role:** Demonstrates event compression/latency tradeoffs.
- **Risks/study notes:** Intentional blocking sleep in UI thread; useful for stress, not production pattern.

### FILE: `sources/desktop/gtk/tests/movingtext.c`
- **Purpose:** Animated text transform demo (rotation + scale) with pause/resume on space key.
- **Important symbols/config:** Tick callback computes `angle` and large oscillating `scale`; `pressed_cb` toggles tick callback; custom snapshot transforms and layout draw.
- **Dependencies:** GTK frame clock/tick APIs, Pango, Graphene transforms.
- **Integration role:** Rendering/timing demo for text transforms.
- **Risks/study notes:** Scale formula can produce very large values; chosen for stress/visibility, not subtle animation.

### FILE: `sources/desktop/gtk/tests/mydialog.ui`
- **Purpose:** GtkBuilder template for `MyDialog` with custom action buttons.
- **Important symbols/config:** Template class `MyDialog`, action widgets mapping cancel/apply responses, default action on `go_button`.
- **Dependencies:** Runtime class `MyDialog` expected elsewhere.
- **Integration role:** Template fixture for dialog subclass tests.
- **Risks/study notes:** Only defines actions area; no content area here.

### FILE: `sources/desktop/gtk/tests/mydialog2.ui`
- **Purpose:** Template for `MyDialog2` with custom content area.
- **Important symbols/config:** `internal-child="content_area"` containing label `content`.
- **Dependencies:** Matching runtime class binding.
- **Integration role:** Fixture for dialog template/content injection tests.
- **Risks/study notes:** Minimal structure, intended for template mechanics.

### FILE: `sources/desktop/gtk/tests/overlayscroll.c`
- **Purpose:** Compare traditional vs overlay scrolling behavior in `GtkScrolledWindow`.
- **Important symbols/config:** `mode_changed` toggles `gtk_scrolled_window_set_overlay_scrolling`; text content generator; external scrollbar bound to same adjustment.
- **Dependencies:** GTK scrolled window/text view/combobox.
- **Integration role:** Interaction and styling behavior test for overlay scrollbars.
- **Risks/study notes:** Uses deprecated API block intentionally; interactive-only benchmark.

### FILE: `sources/desktop/gtk/tests/parallel.c`
- **Purpose:** Microbenchmark for `gdk_memory_convert` across image sizes.
- **Important symbols/config:** Converts `GDK_MEMORY_A8R8G8B8_PREMULTIPLIED` -> `GDK_MEMORY_R16G16B16A16`; size sweep `2..498`; averages over `rounds`.
- **Dependencies:** GTK init + GDK private memory format API (`gdkmemoryformatprivate.h`).
- **Integration role:** Low-level pixel conversion performance probe.
- **Risks/study notes:** Uses private header/API (non-stable). Outputs CSV-like timing rows.

### FILE: `sources/desktop/gtk/tests/popover.ui`
- **Purpose:** Declarative `GMenuModel` definition for nested popover menus/actions.
- **Important symbols/config:** Multiple sections/submenus, action targets, `display-hint` horizontal-buttons, icons and symbolic verb-icons.
- **Dependencies:** GTK menu model/action machinery.
- **Integration role:** Fixture for popover/menu rendering and action wiring tests.
- **Risks/study notes:** Requires matching `GAction` namespaces (`top.*`) in runtime test.

### FILE: `sources/desktop/gtk/tests/popover2.ui`
- **Purpose:** Explicit widget-tree version of popover menus (manual `GtkPopoverMenu` + `GtkModelButton` hierarchy).
- **Important symbols/config:** Objects `popover`, `submenu1`, `submenu2`, `subsubmenu`; themed icon objects; shared `GtkAdjustment`.
- **Dependencies:** GTK Builder object graph + action names.
- **Integration role:** Comparison fixture against `popover.ui` model-driven approach.
- **Risks/study notes:** More verbose and brittle than model-based menu definition.

### FILE: `sources/desktop/gtk/tests/rendernode-create-tests.c`
- **Purpose:** Generate randomized `.node` render-node fixtures for renderer/deserializer testing.
- **Important symbols/config:** Node generators (`colors`, `linear_gradient`, `text`, `box_shadows`, etc.); pattern filter via CLI; default `n=100000`.
- **Dependencies:** GTK/GSK render-node APIs, Pango/Cairo for text shaping, GLib random/utils.
- **Integration role:** Produces corpus consumed by `rendernode.c` / `showrendernode.c`.
- **Risks/study notes:** High default volume can be expensive; text generator optionally reads `/usr/share/dict/words`.

### FILE: `sources/desktop/gtk/tests/rendernode.c`
- **Purpose:** CLI tool to deserialize `.node` files, render to texture/fallback Cairo, benchmark, and optionally save PNG.
- **Important symbols/config:** Options `--benchmark`, `--dump-variant`, `--fallback`, `--runs`; parse-error callback with line/column reporting.
- **Dependencies:** GTK/GSK renderer APIs, Cairo fallback path, GVariant parsing.
- **Integration role:** Core validator/perf tool for serialized render-node format.
- **Risks/study notes:** Assumes serialized variant type `(suuv)` for dump path; fallback rendering clears between runs manually.

### FILE: `sources/desktop/gtk/tests/scrolling-performance.c`
- **Purpose:** Automated scrolling performance test over large widget-factory content.
- **Important symbols/config:** Stub `MyTextView` type to satisfy builder file, sinusoidal `scroll_viewport` over `hadjustment`/`vadjustment`, `frame_stats_ensure`.
- **Dependencies:** GTK Builder (external UI file), `frame-stats`.
- **Integration role:** Reproducible scrolling stress scenario.
- **Risks/study notes:** Hardcoded builder path `./testsuite/gtk/focus-chain/widget-factory.ui`; fragile if run outside expected tree layout.

### FILE: `sources/desktop/gtk/tests/selectionmode.ui`
- **Purpose:** UI definition for selection-mode window with header stack toggling title vs selection controls.
- **Important symbols/config:** `selectionmenu`, `titlestack` pages (`title`, `selection`), list box with `selection-mode="none"`.
- **Dependencies:** Runtime controller code to switch stack pages and actions.
- **Integration role:** Fixture for selection-mode UX test.
- **Risks/study notes:** Static UI only; behavior depends on external signal/action wiring.

### FILE: `sources/desktop/gtk/tests/service-login.oga`
- **Purpose:** Ogg/Vorbis sound fixture (login event sound).
- **Important symbols/config:** Binary `.oga` asset.
- **Dependencies:** Likely consumed by `testsounds`-style runtime test.
- **Integration role:** Media resource for audio playback tests.
- **Risks/study notes:** No source-level logic.

### FILE: `sources/desktop/gtk/tests/service-logout.oga`
- **Purpose:** Ogg/Vorbis sound fixture (logout event sound).
- **Important symbols/config:** Binary `.oga` asset.
- **Dependencies:** GTK/GStreamer/portal-related sound tests depending on harness.
- **Integration role:** Companion media resource.
- **Risks/study notes:** Asset-only.

### FILE: `sources/desktop/gtk/tests/showrendernode.c`
- **Purpose:** Interactive viewer for `.node` files, with optional PNG export and compare mode.
- **Important symbols/config:** Custom `GtkNodeView` widget (`node`, `file_monitor`), hot-reload via `GFileMonitor`, options `--write`, `--compare`.
- **Dependencies:** GTK snapshot API, GSK deserialize/render texture.
- **Integration role:** Developer inspection tool for render-node content.
- **Risks/study notes:** `load_file_contents` overwrites `self->node` without unref of previous node (leak on reload). In compare/write flows it assumes deserialization succeeded.

### FILE: `sources/desktop/gtk/tests/simple.c`
- **Purpose:** Minimal “hello world” GTK window/button test.
- **Important symbols/config:** Click handler prints message; explicit margins and non-resizable window.
- **Dependencies:** Base GTK widgets/signals.
- **Integration role:** Sanity smoke test.
- **Risks/study notes:** None beyond intentional simplicity.

### FILE: `sources/desktop/gtk/tests/svg-compare.c`
- **Purpose:** Visual comparison tool: librsvg vs GTK SVG renderer vs symbolic icon paintable vs PNG reference.
- **Important symbols/config:** Options to hide columns (`--no-rsvg`, `--no-gtk`, etc.), `--allow-shrink`, `--size`; enumerates `.svg`/`.gpa`.
- **Dependencies:** GTK image/paintable APIs, custom `SvgPaintable`, optional librsvg-backed path.
- **Integration role:** Regression triage for SVG rendering differences.
- **Risks/study notes:** PNG reference path derived by extension substitution; missing references silently show empty cell.

### FILE: `sources/desktop/gtk/tests/svg-view.c`
- **Purpose:** Viewer for `GtkSvgWidget` with parse-error diagnostics and link activation callback.
- **Important symbols/config:** `error_cb` prints structured location/element/attribute info for `GTK_SVG_ERROR`; `activate_cb` shows `GtkAlertDialog`.
- **Dependencies:** New GTK SVG APIs (`GtkSvg`, `GtkSvgWidget`).
- **Integration role:** Manual testbed for SVG parsing/interaction.
- **Risks/study notes:** Exits early with message if no file; straightforward harness.

### FILE: `sources/desktop/gtk/tests/svgpaintable.c`
- **Purpose:** `GdkPaintable` implementation rendering SVG files through librsvg into a cached `GskRenderNode`.
- **Important symbols/config:** `SvgPaintable` fields (`file`, `node`, `width`, `height`), property `file`, `render_node_from_svg`, aspect-preserving `snapshot`.
- **Dependencies:** librsvg, GTK/GSK/Cairo, GObject property system.
- **Integration role:** Used by `svg-compare.c` as librsvg-backed baseline paintable.
- **Risks/study notes:** On load/render failures, snapshot paints magenta fallback block; no lazy re-render beyond property set.

### FILE: `sources/desktop/gtk/tests/svgpaintable.h`
- **Purpose:** Public declaration for `SvgPaintable`.
- **Important symbols/config:** `SVG_TYPE_PAINTABLE`, `svg_paintable_new(GFile*)`.
- **Dependencies:** GTK headers, GObject type macros.
- **Integration role:** Interface consumed by tests that need the custom paintable.
- **Risks/study notes:** Minimal wrapper header.

### FILE: `sources/desktop/gtk/tests/syncscroll.c`
- **Purpose:** Demonstrates synchronized vertical scrolling across three `GtkTextView`s using shared adjustment.
- **Important symbols/config:** `fill_text_view`, shared `GtkAdjustment` passed into multiple `GtkScrolledWindow`s, external scrollbar bound to same adjustment.
- **Dependencies:** GTK text/scrolled-window APIs.
- **Integration role:** Behavior test for externally-managed scrollbars/adjustments.
- **Risks/study notes:** Infinite loop (`while TRUE`), no explicit quit wiring.

### FILE: `sources/desktop/gtk/tests/test.xpm`
- **Purpose:** Inline XPM icon data fixture (`openfile[]`).
- **Important symbols/config:** 20x19, 66 colors, 2 chars per pixel.
- **Dependencies:** Consumed by legacy icon/pixmap tests.
- **Integration role:** Static embedded image resource.
- **Risks/study notes:** Legacy format; useful for compatibility tests.

### FILE: `sources/desktop/gtk/tests/testaccel.c`
- **Purpose:** Test editing/clearing keyboard accelerators in tree cell renderer.
- **Important symbols/config:** `GtkCellRendererAccel` in editable mode, callbacks `accel_edited_callback` / `accel_cleared_callback`, model columns for mods/key/keycode.
- **Dependencies:** Deprecated tree/cell APIs, GDK key symbols.
- **Integration role:** Accelerator editor behavior validation.
- **Risks/study notes:** Infinite loop main; deprecated API intentionally used for legacy coverage.

### FILE: `sources/desktop/gtk/tests/testadjustsize.c`
- **Purpose:** Multi-window harness for exploring size-request, alignment, margin, and label wrapping interactions.
- **Important symbols/config:** windows: Tests, Controls, Alignment, Margin, Valigned Label; toggles forcing small/large size requests; helper overlays with colored borders.
- **Dependencies:** Core GTK layout/alignment APIs, CSS provider.
- **Integration role:** Manual layout behavior lab.
- **Risks/study notes:** Possible bug: in `open_valigned_label_window`, destroy signal is connected using `test_window` instead of local `window`, so quit handling there is suspect.

### FILE: `sources/desktop/gtk/tests/testappchooser.c`
- **Purpose:** Interactive test for `GtkAppChooserDialog` created from file or content type.
- **Important symbols/config:** Toggles `show-default/recommended/fallback/other/all` bound to chooser widget properties; file picker updates selected file.
- **Dependencies:** GTK app chooser APIs, GIO `GFile`/content-type query.
- **Integration role:** App chooser behavior/visibility option testbed.
- **Risks/study notes:** Holds global `dialog` and reuses it; must ensure state refresh when inputs change.

### FILE: `sources/desktop/gtk/tests/testappchooserbutton.c`
- **Purpose:** Test `GtkAppChooserButton` including custom items and selected-app preview.
- **Important symbols/config:** custom id `CUSTOM_ITEM`, signals `changed`, `custom-item-activated`, heading/dialog/default item toggles.
- **Dependencies:** GTK app chooser/button APIs, GAppInfo/GIcon.
- **Integration role:** Widget-level chooser interaction test.
- **Risks/study notes:** Intentionally adds duplicate custom item to trigger warning; useful for validation of duplicate handling.

### FILE: `sources/desktop/gtk/tests/testapplication.desktop`
- **Purpose:** Desktop entry fixture for test application integration.
- **Important symbols/config:** `Type=Application`, localized `Name[de]`, `Exec=./testapplication`, icon key.
- **Dependencies:** Desktop entry parsers / app-info tests.
- **Integration role:** Metadata sample for launcher/app-info behavior tests.
- **Risks/study notes:** Relative `Exec` path may only work in controlled test runtime.

