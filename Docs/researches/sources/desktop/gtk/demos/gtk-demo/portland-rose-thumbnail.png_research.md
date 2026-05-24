# Research: sources/desktop/gtk/demos/gtk-demo/portland-rose-thumbnail.png

Source group: `group-010382-a5a2a074212c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/gtk/demos/gtk-demo/path_explorer_demo.ui`
- **Purpose:** Declares the Path Explorer demo window layout: sidebar controls + drawing/content area.
- **Key symbols/config:** `GtkWindow id="window"`, custom widgets `PathExplorer id="demo"` and `RangeEditor`; many `bind-source="demo"` property bindings (`fill`, `stroke`, `line-cap`, `dashes`, `start/end`, etc.); sidebar visibility bound to `sidebar-toggle.active`.
- **Dependencies:** GTK4 builder XML, custom GObject properties on `PathExplorer` and `RangeEditor`.
- **Integration role:** Pure UI wiring layer for the C demo logic; no algorithmic code here.
- **Risks/notes:** Tight coupling to exact property names/types on `PathExplorer`; enum-like dropdown indices must stay aligned with C enum expectations.
- **Study notes:** Useful example of GTK declarative property binding (`bidirectional|sync-create`) at scale.

### `sources/desktop/gtk/demos/gtk-demo/path_fill.c`
- **Purpose:** Demonstrates filling/stroking `GskPath`, custom `GdkPaintable`, context menu actions, and PDF printing via `GtkPrintDialog` + Cairo.
- **Key symbols/config:** `GtkLogoPaintable` (implements `GdkPaintable`), `gtk_logo_paintable_snapshot`, hardcoded SVG-like path strings, `print_ready` async callback, action group `widget.print`.
- **Dependencies:** GTK4/GSK, Cairo PDF, GIO streams, `paintable.h`.
- **Integration role:** Standalone demo entry `do_path_fill()`; exposes path rendering and printing pattern for other demos.
- **Risks/notes:** Fixed 100x100 print snapshot; error handling logs to stdout only; behavior depends on valid print destination stream.
- **Study notes:** Good reference for `gtk_snapshot_push_fill/push_stroke` and rendering a `GskRenderNode` into Cairo.

### `sources/desktop/gtk/demos/gtk-demo/path_maze.c`
- **Purpose:** Builds a random maze path and checks pointer stays on it using closest-point distance.
- **Key symbols/config:** `GtkMaze` widget, constants (`MAZE_WIDTH/HEIGHT`, stroke sizes), `add_point_to_maze` recursive generation, `pointer_motion` fail logic with `celebrate(FALSE)`.
- **Dependencies:** GTK4 widget subclassing, `GskPathBuilder/Measure`, `GtkBitset`, media stream playback.
- **Integration role:** Demo entry `do_path_maze()` instantiates maze with animated background paintable.
- **Risks/notes:** Recursive maze generation depth could be heavy if dimensions grow; active/inactive state toggling is pointer-leave based and game-loop minimal.
- **Study notes:** Strong example of geometry hit-testing with `gsk_path_get_closest_point()`.

### `sources/desktop/gtk/demos/gtk-demo/path_spinner.c`
- **Purpose:** Animated spinner drawn from circular path segments.
- **Key symbols/config:** `GtkSpinnerPaintable`, `update_path()`, animated `angle` from tick callback, animated `completion` from timeout.
- **Dependencies:** GTK4 paintable API, GSK path operations, frame clock/timers.
- **Integration role:** `do_path_spinner()` creates picture + animation loop (tick + timeout).
- **Risks/notes:** Uses both frame tick and periodic timeout; animation state is mutable and timer cleanup depends on widget lifecycle data hook.
- **Study notes:** Clear recipe for procedural path regeneration plus `gdk_paintable_invalidate_contents()`.

### `sources/desktop/gtk/demos/gtk-demo/path_sweep.c`
- **Purpose:** Visualizes intersections between a large map path and a moving horizontal sweep line.
- **Key symbols/config:** `GtkPathSweep` widget/property `path`, `get_intersection_path()`, motion controller sets `y_pos` and `in` state.
- **Dependencies:** GTK4 custom widget, `gsk_path_foreach_intersection`, resource file `/path_sweep/path_world.txt`.
- **Integration role:** `do_path_sweep()` loads UI and ensures custom type is registered.
- **Risks/notes:** Intersection computation may be expensive on large paths during frequent pointer motion.
- **Study notes:** Good pattern for property-backed custom widgets with explicit notify.

### `sources/desktop/gtk/demos/gtk-demo/path_sweep.ui`
- **Purpose:** Window definition for sweep demo with scrolled custom view.
- **Key symbols/config:** `GtkPathSweep id="view"`, large default window size, wrapped in `GtkScrolledWindow`.
- **Dependencies:** Requires registered `GtkPathSweep` type.
- **Integration role:** Builder resource consumed by `do_path_sweep()`.
- **Risks/notes:** Large default dimensions may stress low-resolution displays.
- **Study notes:** Minimal example of builder integration for custom widget type.

### `sources/desktop/gtk/demos/gtk-demo/path_text.c`
- **Purpose:** Maps text outlines onto a guide path (text-along-path transformation) with optional control-point editing.
- **Key symbols/config:** `GtkPathWidget` properties `text`/`editable`; `gtk_path_transform_*` pipeline; drag gestures for 4 cubic control points; frosted/embossed snapshot effects.
- **Dependencies:** GTK4 widget API, Pango layout-to-path, GSK path iteration/measure, texture resource.
- **Integration role:** Main implementation behind `path_text.ui` interactive demo.
- **Risks/notes:** Rebuilds transformed paths often (drag/motion), can be CPU-heavy; assumes path measure queries succeed for transformed points.
- **Study notes:** High-value reference for custom path geometry transforms and interactive path editing.

### `sources/desktop/gtk/demos/gtk-demo/path_text.ui`
- **Purpose:** UI shell for text-along-path demo with edit toggle.
- **Key symbols/config:** `edit-toggle` controls `GtkRevealer` and binds `editable` on `GtkPathWidget`; entry text bound to widget `text`.
- **Dependencies:** `GtkPathWidget` custom type.
- **Integration role:** Declarative control wiring for `path_text.c`.
- **Risks/notes:** Binding-only design means property contract changes break UI immediately.
- **Study notes:** Compact example of a mode toggle driving both controls visibility and editability.

### `sources/desktop/gtk/demos/gtk-demo/path_walk.c`
- **Purpose:** Animates many arrow markers moving along a world-map path.
- **Key symbols/config:** `GtkPathWalk` with properties `n-points` and `path`; per-frame draw uses `gdk_frame_clock_get_frame_time`; HSLA→RGBA helper for color spread.
- **Dependencies:** GTK4 custom widget, GSK path measure/point APIs, resource `/path_walk/path_world.txt`.
- **Integration role:** Core renderer for UI-driven particle count in `path_walk.ui`.
- **Risks/notes:** `n_points` up to 5000 can heavily impact snapshot cost each frame.
- **Study notes:** Strong example of path-parameterized animation + transform stack (`translate`/`rotate`).

### `sources/desktop/gtk/demos/gtk-demo/path_walk.ui`
- **Purpose:** Window + spinbutton control for path-walk demo.
- **Key symbols/config:** `GtkAdjustment upper=5000`, `GtkPathWalk n-points` bound to adjustment value.
- **Dependencies:** `GtkPathWalk` type and numeric property conversion.
- **Integration role:** User control surface for simulation density.
- **Risks/notes:** High values can degrade frame rate quickly.
- **Study notes:** Straightforward property binding from adjustment to custom widget.

### `sources/desktop/gtk/demos/gtk-demo/path_world.txt`
- **Purpose:** Large serialized path data (SVG path commands) representing a world map.
- **Key symbols/config:** Single huge `m/c/l/...` command stream; used by path sweep/walk demos.
- **Dependencies:** `gsk_path_parse()` consumers.
- **Integration role:** Shared geometry asset for multiple path demos.
- **Risks/notes:** Parsing/alloc cost at startup; malformed edits would break both demos.
- **Study notes:** Treat as immutable data asset; edits should be generated/validated, not hand-modified.

### `sources/desktop/gtk/demos/gtk-demo/peg_solitaire.c`
- **Purpose:** Peg solitaire game implemented with GTK drag-and-drop.
- **Key symbols/config:** `SolitairePeg` paintable object with board coords; DnD callbacks (`drag_prepare/begin/end`, `drop_accept/drop_drop`); move legality and win/loss checks.
- **Dependencies:** GTK4 DnD controllers, `GtkGrid`, media playback for feedback.
- **Integration role:** Self-contained gameplay demo (`do_peg_solitaire()`).
- **Risks/notes:** Game state inferred from grid widgets/paintables (UI == model), which is simple but tightly coupled and harder to extend.
- **Study notes:** Excellent practical DnD example with move validation.

### `sources/desktop/gtk/demos/gtk-demo/pickers.c`
- **Purpose:** Demonstrates color/font/file/URI pickers and launchers, including print-file flow.
- **Key symbols/config:** Global widgets (`app_picker`, `open_folder_button`, `print_button`); async callbacks for file open/launch/print; language dropdown modifies `GtkFontDialog` language.
- **Dependencies:** GTK dialog/launcher APIs, GIO file info/content type, cancellables/timeouts.
- **Integration role:** Utility-style demo combining multiple modern GTK async APIs.
- **Risks/notes:** `set_file()` uses `g_file_query_info` without NULL-error guard; content-type assumptions may crash on query failure.
- **Study notes:** Good reference for async finish-patterns and tying cancellable timeouts to operations.

### `sources/desktop/gtk/demos/gtk-demo/pixbufpaintable.c`
- **Purpose:** Adapter turning `GdkPixbufAnimation` resources into a `GdkPaintable`.
- **Key symbols/config:** `PixbufPaintable` object/property `resource-path`; `snapshot` pulls current frame; timeout loop schedules frame invalidation by iterator delay.
- **Dependencies:** GTK4 paintable API + deprecated `GdkPixbuf` animation APIs (explicitly suppressed warnings).
- **Integration role:** Compatibility helper for animated image resources where native textures aren’t directly used.
- **Risks/notes:** Uses deprecated time API (`GTimeVal`, `g_get_current_time`) and relies on timeout churn; potential timing drift.
- **Study notes:** Useful for understanding legacy pixbuf interop in GTK4 codebases.

### `sources/desktop/gtk/demos/gtk-demo/pixbufpaintable.h`
- **Purpose:** Public type declaration + constructor for `PixbufPaintable`.
- **Key symbols/config:** `PIXBUF_TYPE_PAINTABLE`, `pixbuf_paintable_new_from_resource`.
- **Dependencies:** GTK/GObject macros.
- **Integration role:** Header contract consumed by demos needing animated resource paintables.
- **Risks/notes:** Minimal API; behavior details are all in `.c`.
- **Study notes:** Standard GTK final-type header structure.

### `sources/desktop/gtk/demos/gtk-demo/portland-rose-thumbnail.png`
- **Purpose:** PNG image asset (thumbnail) used by demos/resources.
- **Key symbols/config:** Binary PNG with embedded metadata/EXIF timestamps/device tags.
- **Dependencies:** Loaded as texture/resource by image-related demos.
- **Integration role:** Visual asset, not code.
- **Risks/notes:** Binary asset changes are hard to review textually; preserve via tooling.
- **Study notes:** Keep under resource management discipline (size/compression/license provenance).

### `sources/desktop/gtk/demos/gtk-demo/printing.c`
- **Purpose:** Classic `GtkPrintOperation` example printing a resource text file with header/footer.
- **Key symbols/config:** `PrintData` struct; lifecycle callbacks `begin_print/draw_page/end_print`; page metrics from print context; resource `/sources/printing.c`.
- **Dependencies:** GTK print API, Cairo, Pango.
- **Integration role:** Demonstrates paginated text rendering and print dialog execution.
- **Risks/notes:** Assumes resource exists and split succeeds; error only handled at operation run level.
- **Study notes:** Clear reference for mapping text lines to pages and drawing custom header bands.

### `sources/desktop/gtk/demos/gtk-demo/puzzlepiece.c`
- **Purpose:** `GdkPaintable` that exposes a clipped tile region of a larger paintable puzzle.
- **Key symbols/config:** `GtkPuzzlePiece` fields (`puzzle`, tile coords/grid dims); snapshot uses clip + translate; intrinsic size/aspect derived from source puzzle.
- **Dependencies:** GTK4 paintable interface and invalidate signal propagation.
- **Integration role:** Reusable helper for puzzle-style demos/components.
- **Risks/notes:** Depends on stable source paintable semantics; invalid x/y/width/height guarded by runtime checks.
- **Study notes:** Strong minimal example of derived paintable composition.

### `sources/desktop/gtk/demos/gtk-demo/puzzlepiece.h`
- **Purpose:** Public API for `GtkPuzzlePiece`.
- **Key symbols/config:** constructor + getters for source puzzle and tile coordinates.
- **Dependencies:** GTK/GObject declarations.
- **Integration role:** Enables other demos to manipulate/inspect tile paintables.
- **Risks/notes:** No setters; immutable after construction by design.
- **Study notes:** Clean, narrow API surface.

### `sources/desktop/gtk/demos/gtk-demo/range-editor.c`
- **Purpose:** Custom dual-handle range selector widget (`RangeEditor`) with draggable endpoints.
- **Key symbols/config:** Internal `Gizmo` helper widget type; properties `lower/upper/value1/value2`; custom measurement/allocation/snapshot; drag gesture hit-picks slider widgets.
- **Dependencies:** GTK4 subclassing/controllers/CSS names; GObject property notifications.
- **Integration role:** Shared control used by path explorer UI to edit normalized start/end ranges.
- **Risks/notes:** `upper == lower` can make allocation math divide by zero in trough positioning; callers should configure valid non-degenerate ranges.
- **Study notes:** Advanced example of composited custom controls with explicit child layout math.

### `sources/desktop/gtk/demos/gtk-demo/range-editor.h`
- **Purpose:** Public API for `RangeEditor`.
- **Key symbols/config:** type macro, constructor, getters, `range_editor_configure`.
- **Dependencies:** GTK final-type macros.
- **Integration role:** External entry point for embedding/configuring the custom range widget.
- **Risks/notes:** API allows invalid logical combinations only through misuse; implementation enforces constraints.
- **Study notes:** Straightforward companion to complex implementation.

### `sources/desktop/gtk/demos/gtk-demo/read_more.c`
- **Purpose:** Custom widget that toggles between full text and truncated preview + “Read More”.
- **Key symbols/config:** `ReadMore` holds full `GtkLabel` and preview `GtkInscription`+button; `show_more` state controls measurement/allocation path.
- **Dependencies:** GTK custom widget APIs, inscription widget.
- **Integration role:** Demonstrates height-for-width and adaptive content reveal behavior.
- **Risks/notes:** Baseline handling marked FIXME; layout decisions rely on dynamic measure checks that may be subtle under extreme constraints.
- **Study notes:** Good case study for conditional child visibility during `size_allocate`.

### `sources/desktop/gtk/demos/gtk-demo/reset.css`
- **Purpose:** CSS reset stylesheet for GTK demo testing.
- **Key symbols/config:** `window.demo * { all: unset; }`.
- **Dependencies:** GTK CSS engine.
- **Integration role:** Used for theme-independent style experiments/tests.
- **Risks/notes:** Intentionally nukes all styling; can make widgets unusable/ugly if applied unintentionally.
- **Study notes:** Useful baseline for isolating style property effects.

### `sources/desktop/gtk/demos/gtk-demo/revealer.c`
- **Purpose:** Demonstrates staggered reveal animations using multiple `GtkRevealer` widgets.
- **Key symbols/config:** global `count`, `timeout`, `reveal_one()` timer chain, `change_direction()` toggles reveal state after transitions.
- **Dependencies:** GTK builder resource `/revealer/revealer.ui`, timeout sources, revealer properties/signals.
- **Integration role:** Runtime orchestrator for the UI-defined revealer grid.
- **Risks/notes:** Uses globals/static window; lifecycle cleanup handled but pattern is not thread-safe/reentrant.
- **Study notes:** Good example of sequencing animation start via timed callbacks.

### `sources/desktop/gtk/demos/gtk-demo/revealer.ui`
- **Purpose:** Layout for revealer animation demo (3x3-ish icon reveal pattern).
- **Key symbols/config:** `revealer0..revealer8`, varied `transition-type`, uniform `transition-duration=2000`.
- **Dependencies:** GTK revealer/image widgets.
- **Integration role:** Declarative animation topology consumed by `revealer.c`.
- **Risks/notes:** Transition tuning is static; responsiveness depends on fixed grid layout.
- **Study notes:** Handy quick reference for different revealer transition modes.

### `sources/desktop/gtk/demos/gtk-demo/rotated_text.c`
- **Purpose:** Pango+Cairo demo for rotated text and custom glyph shaping.
- **Key symbols/config:** custom shape renderer draws heart path for `♥`; attribute list injection with `pango_attr_shape_new_with_data`; drawing area circular text loop.
- **Dependencies:** GTK drawing area, Pango layout/attrs, Cairo transforms.
- **Integration role:** Showcases low-level text rendering customization and transformed layouts.
- **Risks/notes:** Hardcoded font/text constants; custom shape logic only handles U+2665.
- **Study notes:** Valuable for advanced typography pipelines (custom inline glyph rendering).

### `sources/desktop/gtk/demos/gtk-demo/scale.c`
- **Purpose:** Loader for scale demo UI.
- **Key symbols/config:** `do_scale()` creates builder from `/scale/scale.ui`, toggles window visibility.
- **Dependencies:** GTK builder resource.
- **Integration role:** Thin controller; all behavior in UI definitions.
- **Risks/notes:** Minimal logic, low risk.
- **Study notes:** Standard demo bootstrap pattern.

### `sources/desktop/gtk/demos/gtk-demo/scale.ui`
- **Purpose:** Defines three scale variants: plain, marked, and discrete.
- **Key symbols/config:** three `GtkAdjustment`s; `GtkScale` properties (`draw-value`, `round-digits`, marks); fixed non-resizable window and grid spacing.
- **Dependencies:** GTK scale/adjustment widgets.
- **Integration role:** Demonstrates range selection UX variants without C logic.
- **Risks/notes:** Uses fixed sizing and `resizable=0`; less adaptable for localization/extreme DPI.
- **Study notes:** Good side-by-side reference for scale configuration patterns.

