# Research: sources/desktop/gtk/demos/gtk-demo/four_point_transform.h

Source group: `group-010378-d95a13343f02`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/demos/gtk-demo/entry_completion.c`
- **Purpose:** Demo of `GtkEntryCompletion` on a plain `GtkEntry`.
- **Important symbols/config:** `create_completion_model()` builds a `GtkListStore` of sample strings; `do_entry_completion()` wires completion, sets text column `0`, enables inline completion/selection, and accessibility autocomplete metadata.
- **Dependencies:** GTK widgets/models (`GtkEntry`, `GtkEntryCompletion`, `GtkListStore`), accessibility APIs.
- **Integration role:** Standalone gtk-demo entry in the “Entry/Completion” category.
- **Risks/study notes:** Uses static window toggle pattern common across demos; model is hardcoded/localized only by source text.

## FILE: `sources/desktop/gtk/demos/gtk-demo/entry_undo.c`
- **Purpose:** Shows enabling undo/redo in an entry.
- **Important symbols/config:** `gtk_editable_set_enable_undo(GTK_EDITABLE(entry), TRUE)`; UI hint text mentions `Ctrl+Z`, `Ctrl+Shift+Z`, `Ctrl+Y`.
- **Dependencies:** GTK editable/entry APIs and basic accessibility relation to label.
- **Integration role:** Minimal reference for opt-in undo behavior in `GtkEditable`.
- **Risks/study notes:** Behavior depends on platform key handling; demo is intentionally simple (no custom undo stack).

## FILE: `sources/desktop/gtk/demos/gtk-demo/errorstates.c`
- **Purpose:** Demonstrates error-state UX using CSS class `.error` plus accessibility invalid/error-message states.
- **Important symbols/config:** `validate_more_details`, `mode_switch_state_set`, `level_scale_value_changed`; dynamic `GTK_ACCESSIBLE_STATE_INVALID` and `GTK_ACCESSIBLE_RELATION_ERROR_MESSAGE`; uses `GtkBuilderCScope` callbacks.
- **Dependencies:** GTK builder/resource loading (`/errorstates/errorstates.ui`), accessible state APIs.
- **Integration role:** C logic backing the declarative UI in `errorstates.ui`.
- **Risks/study notes:** Validation logic uses direct `strlen` checks; signal flow around switch state/scale threshold is subtle and worth stepping through in debugger.

## FILE: `sources/desktop/gtk/demos/gtk-demo/errorstates.ui`
- **Purpose:** Dialog layout for error-state demo with entries, scale, switch, and inline error label.
- **Important symbols/config:** Signal wiring to C callbacks; `hide-on-close=1`; switch keyboard shortcut (`Ctrl+M`) via `GtkShortcutController`; `error_label` styled with class `error`.
- **Dependencies:** Must match callback/object names in `errorstates.c` and resource packaging path.
- **Integration role:** Declarative view; C file injects top-level transient parent and post-build object links.
- **Risks/study notes:** Callback `swapped` usage is intentional and easy to misread; mnemonic bindings and accessibility labels are part of the behavior contract.

## FILE: `sources/desktop/gtk/demos/gtk-demo/expander.c`
- **Purpose:** Shows `GtkExpander` as progressive disclosure and toggles dialog resizability based on expansion.
- **Important symbols/config:** `expander_cb` sets `gtk_window_set_resizable`; detail area is a `GtkTextView` in framed `GtkScrolledWindow`; embeds a resource texture at buffer end with tag styling.
- **Dependencies:** GTK text APIs, `GdkTexture` resource `/cursors/images/gtk_logo_cursor.png`.
- **Integration role:** UX pattern demo for error/detail dialogs.
- **Risks/study notes:** Global static `window` lifecycle is manually managed via `close-request`; resource availability is required for paintable insert.

## FILE: `sources/desktop/gtk/demos/gtk-demo/filter_paintable.c`
- **Purpose:** Custom `GObject` implementing `GdkPaintable` that applies image filters (color matrices, component transfer, blur).
- **Important symbols/config:** Type `GtkFilterPaintable`; properties for `texture`, `brightness`, `contrast`, `saturation`, `sepia`, `invert`, `rotate`, `blur`, and RGBA component-transfer structs; snapshot pipeline stacks effects with `gtk_snapshot_push_*`.
- **Dependencies:** GTK/GDK/GSK/Graphene, math (`cosf/sinf`), resource texture `/image_filtering/portland-rose.jpg`.
- **Integration role:** Reusable rendering primitive for image-filtering demos.
- **Risks/study notes:** Pop order in snapshot stack is suspicious versus push order (can produce wrong effect nesting); property defaults vs init values are inconsistent for some fields (`sepia`, `blur`) and should be validated.

## FILE: `sources/desktop/gtk/demos/gtk-demo/filter_paintable.h`
- **Purpose:** Public type declaration for `GtkFilterPaintable`.
- **Important symbols/config:** `GTK_TYPE_FILTER_PAINTABLE` and `G_DECLARE_FINAL_TYPE(...)`.
- **Dependencies:** GObject type system.
- **Integration role:** Header used by demo code constructing/controlling filter paintables.
- **Risks/study notes:** Minimal API; all behavior is property-driven in C implementation.

## FILE: `sources/desktop/gtk/demos/gtk-demo/filtermodel.c`
- **Purpose:** Demonstrates `GtkTreeModelFilter` for both computed columns and row filtering.
- **Important symbols/config:** `filter_modify_func()` computes `AREA_COLUMN` and `SQUARE_COLUMN`; `visible_func()` filters `width < 10`; editable spin renderers update base `GtkListStore` via `cell_edited`.
- **Dependencies:** Deprecated `GtkTreeView`/`GtkTreeModelFilter` APIs (explicitly ignored deprecations), builder resource `/filtermodel/filtermodel.ui`.
- **Integration role:** Shows model-layer transformation patterns without altering source model schema.
- **Risks/study notes:** Uses `atoi` without validation; computed model correctness depends on iter conversion between filter and child models.

## FILE: `sources/desktop/gtk/demos/gtk-demo/filtermodel.ui`
- **Purpose:** Defines source liststore, adjustments, and three treeviews (original/computed/filtered).
- **Important symbols/config:** `liststore1` seed data; spin-cell renderers bound to `adj`; icon column (`object-select-symbolic`) for square indicator.
- **Dependencies:** Callback hookup and data funcs are installed in `filtermodel.c`, not in XML.
- **Integration role:** Static UI scaffold for model demo.
- **Risks/study notes:** TreeView column IDs are tightly coupled to C object lookups.

## FILE: `sources/desktop/gtk/demos/gtk-demo/fishbowl.c`
- **Purpose:** Benchmark-style demo that repeatedly instantiates widgets inside custom `GtkFishbowl`.
- **Important symbols/config:** Widget factory table `widget_types[]`; navigation callbacks (`prev/next`), benchmark toggle icon swap, header formatter (`count`, `framerate` binding), CSS provider for `.blurred-button`.
- **Dependencies:** Custom local types (`gtkfishbowl.h`, `gtkgears.h`, `nodewidget.h`, `graphwidget.h`), icon theme, builder UI `/fishbowl/fishbowl.ui`.
- **Integration role:** Central performance demo for varied widget workloads.
- **Risks/study notes:** Global icon-name cache lifetime is process-wide; unsupported widget types can be skipped via optional `check` hook.

## FILE: `sources/desktop/gtk/demos/gtk-demo/fishbowl.ui`
- **Purpose:** Window/header controls and `GtkFishbowl` object for fishbowl benchmark.
- **Important symbols/config:** Prev/next buttons call exported callbacks; header label uses closure binding `format_header_cb`; benchmark mode bound to `changes_allow` with invert-boolean.
- **Dependencies:** Requires callbacks exported in `fishbowl.c` and custom `GtkFishbowl` type registration.
- **Integration role:** Declarative control surface for runtime benchmark switching.
- **Risks/study notes:** Uses resource icons from GTK internal theme paths; those paths must exist in runtime resources.

## FILE: `sources/desktop/gtk/demos/gtk-demo/fixed.c`
- **Purpose:** Builds a 3D-looking cube by transforming six `GtkFrame` children in `GtkFixed`.
- **Important symbols/config:** `faces[]` maps enum faces to CSS classes; per-face `GskTransform` chain uses perspective + 3D rotations/translations; CSS loaded from `/fixed/fixed.css`.
- **Dependencies:** GTK fixed layout manager, GSK transforms, CSS provider API.
- **Integration role:** Demonstrates manual child transform control with `GtkFixed`.
- **Risks/study notes:** Global face pointers/provider reset on destroy; transform order is critical and nontrivial to modify safely.

## FILE: `sources/desktop/gtk/demos/gtk-demo/fixed.css`
- **Purpose:** Colors cube faces by class (`front/back/right/left/top/bottom`).
- **Important symbols/config:** Semi-transparent RGBA backgrounds plus white borders.
- **Dependencies:** Face class names assigned in `fixed.c`.
- **Integration role:** Visual differentiation of transformed cube faces.
- **Risks/study notes:** Pure styling file; breakage occurs if class names drift from C mapping.

## FILE: `sources/desktop/gtk/demos/gtk-demo/fixed2.c`
- **Purpose:** Animates a single child in `GtkFixed` with rotation+scaling over time.
- **Important symbols/config:** `tick_cb` computes `angle` and sinusoidal `scale`; transform centered on container and child dimensions; `start_time` reset when demo opened.
- **Dependencies:** Frame clock tick callback, GSK 2D transforms.
- **Integration role:** Simpler counterpart to `fixed.c`, focused on time-based transforms.
- **Risks/study notes:** No explicit tick callback removal; relies on widget lifecycle cleanup.

## FILE: `sources/desktop/gtk/demos/gtk-demo/floppybuddy.gif`
- **Purpose:** Binary GIF asset (animated) included in demo resources.
- **Important symbols/config:** GIF89a with embedded comment blocks from GIF Construction Set.
- **Dependencies:** Any demo referencing this resource path in bundled resources.
- **Integration role:** Static media artifact, not executable logic.
- **Risks/study notes:** Binary blob should be handled as asset; textual diffing is not meaningful.

## FILE: `sources/desktop/gtk/demos/gtk-demo/flowbox.c`
- **Purpose:** Demonstrates responsive `GtkFlowBox` grid by rendering many color swatches.
- **Important symbols/config:** Large hardcoded color-name array; `color_swatch_new()` creates button + `GtkDrawingArea`; `draw_color()` parses color names and paints with Cairo.
- **Dependencies:** GTK FlowBox/ScrolledWindow, GDK color parser.
- **Integration role:** Showcase for reflow behavior with large child counts.
- **Risks/study notes:** Dataset size (665 items) is intentional for stress; invalid color names silently paint nothing.

## FILE: `sources/desktop/gtk/demos/gtk-demo/font_features.c`
- **Purpose:** Full-featured OpenType explorer (features, language systems, variable font axes, sample rendering modes).
- **Important symbols/config:** Core state `FontFeaturesDemo`; custom `ScriptLang` object; feature UI builders (`add_check_group`, `add_radio_group`); dynamic attribute application in `update_display`; HarfBuzz introspection (`hb_ot_layout_*`, `hb_ot_var_*`); axis animation and named instance support.
- **Dependencies:** GTK, Pango, HarfBuzz, helper tables (`open-type-layout.h`, script/language name mapping), custom `fontplane`.
- **Integration role:** One of the most complex demos; bridges UI controls to live typographic shaping/rendering settings.
- **Risks/study notes:** Very stateful; selection-range-based styling and cached `ranges` require careful consistency; multiple dynamic lists/hash tables mean lifecycle and signal ordering are key.

## FILE: `sources/desktop/gtk/demos/gtk-demo/font_features.ui`
- **Purpose:** Declarative UI for Font Explorer controls and preview panes.
- **Important symbols/config:** Adjustments for size/letterspacing/line-height; `GtkFontDialogButton`; expanders for OpenType features and variation axes; preview `GtkStack` toggling label/edit modes; reset and sample-text buttons.
- **Dependencies:** Many callback names bound to C functions in `font_features.c`.
- **Integration role:** Main view layer for the typography demo.
- **Risks/study notes:** Large callback surface; IDs and signal names must stay synchronized with C-side object lookups.

## FILE: `sources/desktop/gtk/demos/gtk-demo/fontify.c`
- **Purpose:** Asynchronous syntax-highlighting bridge from plain text to styled `GtkTextBuffer` via external `highlight` CLI output in Pango markup.
- **Important symbols/config:** `fontify()` launches subprocess with theme based on `gtk-interface-color-scheme`; incremental parsing/insertion via idle handlers (`parse_markup_idle`, `insert_markup_idle`) to avoid blocking UI; `insert_tags_for_attributes()` maps Pango attrs to `GtkTextTag`s.
- **Dependencies:** GLib subprocess/bytes APIs, Pango markup parser, optional `gio-unix` workaround for nonblocking stdin.
- **Integration role:** Utility module for demos needing syntax-colored text.
- **Risks/study notes:** Requires external `highlight` binary; parser/tag mapping intentionally skips some Pango attrs; long markup is chunked (4096 bytes) and time-sliced (~1ms budget loops).

## FILE: `sources/desktop/gtk/demos/gtk-demo/fontify.h`
- **Purpose:** Public declaration for `fontify()`.
- **Important symbols/config:** `void fontify(const char *format, GtkTextBuffer *buffer);`
- **Dependencies:** GTK headers.
- **Integration role:** Small API surface used by other demo modules.
- **Risks/study notes:** Contract implies async side effects on passed buffer.

## FILE: `sources/desktop/gtk/demos/gtk-demo/fontplane.c`
- **Purpose:** Custom widget visualizing 2D variable-font parameter plane (weight vs width) with draggable crosshair.
- **Important symbols/config:** `GtkFontPlane` type; construct-only properties for `weight-adjustment` and `width-adjustment`; snapshot draws crosshair; drag gesture updates normalized adjustment values.
- **Dependencies:** GTK widget subclassing, gestures, Cairo snapshot rendering.
- **Integration role:** Embedded in font variations UI (`font_features.c`) when both `wght` and `wdth` axes exist.
- **Risks/study notes:** Normalization assumes nonzero adjustment range; cursor/focus feedback wired to drag lifecycle.

## FILE: `sources/desktop/gtk/demos/gtk-demo/fontplane.h`
- **Purpose:** Public struct/macros/type declarations for `GtkFontPlane`.
- **Important symbols/config:** Legacy-style type macros and `gtk_font_plane_new()`.
- **Dependencies:** GTK type system headers.
- **Integration role:** Consumer-facing header for custom widget.
- **Risks/study notes:** `GTK_IS_FONT_PLANE` and `GTK_IS_FONT_PLANE_CLASS` macros reference `GTK_TYPE_COLOR_PLANE`, which appears inconsistent and likely a typo-risk.

## FILE: `sources/desktop/gtk/demos/gtk-demo/fontrendering.c`
- **Purpose:** Interactive microscope for font rendering settings (hinting, antialiasing, metrics rounding, outlines/pixels/grid/extents).
- **Important symbols/config:** `update_image()` builds cairo surface from Pango layout, scales nearest-neighbor, overlays diagnostics; supports “Text” and “Grid” modes; alpha blending transitions via tick callback (`start_alpha_fade`, `change_alpha`).
- **Dependencies:** GTK, Pango+Cairo integration, GdkPixbuf/GdkTexture conversion.
- **Integration role:** Diagnostic/educational rendering demo.
- **Risks/study notes:** CPU-heavy path on frequent updates; global static widget pointers/context make state singleton.

## FILE: `sources/desktop/gtk/demos/gtk-demo/fontrendering.ui`
- **Purpose:** UI definition for fontrendering controls and large preview area.
- **Important symbols/config:** Toggle pair for Text/Grid, controls for hinting/AA/metrics/extents/grid, zoom buttons with keyboard shortcuts, preview `GtkPicture` in scroller.
- **Dependencies:** Signal hookups done in `fontrendering.c`.
- **Integration role:** Control panel layout for rendering experiment.
- **Risks/study notes:** No direct callback tags in XML for many controls; C side relies on object IDs and manual signal connections.

## FILE: `sources/desktop/gtk/demos/gtk-demo/four_point_transform.c`
- **Purpose:** Computes projective transform matrix mapping one coplanar 4-point set to another.
- **Important symbols/config:** `unit_to()` constructs mapping from basis-like points using SVD solve; `perspective_3d()` computes `m = inverse(a) * b`.
- **Dependencies:** Graphene math types and local SVD helper (`singular_value_decomposition.h`).
- **Integration role:** Math utility likely used by demos requiring perspective warps.
- **Risks/study notes:** Assumes solvable/non-degenerate point configurations; comments include a probable typo in basis mapping text (`e2/e3` lines).

## FILE: `sources/desktop/gtk/demos/gtk-demo/four_point_transform.h`
- **Purpose:** Declaration of `perspective_3d(...)`.
- **Important symbols/config:** Exposes matrix mapping API over `graphene_point3d_t` and `graphene_matrix_t`.
- **Dependencies:** Graphene.
- **Integration role:** Shared helper interface for transform consumers.
- **Risks/study notes:** API has no explicit error/degeneracy reporting.

## FILE: `sources/desktop/gtk/demos/gtk-demo/frames.c`
- **Purpose:** Minimal frame-rate benchmark by animating full-window color interpolation.
- **Important symbols/config:** Custom `ColorWidget` subclass with tick callback `change_color`; `update_fps_label()` polls `gdk_frame_clock_get_fps`; UI from `/frames/frames.ui`.
- **Dependencies:** GTK snapshot API and frame clock.
- **Integration role:** Baseline compositor/window-system throughput probe.
- **Risks/study notes:** Continuous redraw by design; timer source is attached to label data for cleanup.

## FILE: `sources/desktop/gtk/demos/gtk-demo/frames.ui`
- **Purpose:** Simple window with header FPS label and content box.
- **Important symbols/config:** Header label uses tabular numerals (`font-features "tnum=1"`).
- **Dependencies:** `frames.c` appends `ColorWidget` at runtime.
- **Integration role:** Shell UI for frames benchmark.
- **Risks/study notes:** Intentionally minimal; behavior is mostly code-driven.

## FILE: `sources/desktop/gtk/demos/gtk-demo/gears.c`
- **Purpose:** Hosts classic OpenGL gears demo widget and axis controls.
- **Important symbols/config:** `create_axis_slider()` binds `GtkAdjustment` to `gtk_gears_set_axis`; overlay frame shows FPS label managed by `GtkGears`.
- **Dependencies:** Custom `GtkGears` widget (`gtkgears.h`), GTK layout widgets.
- **Integration role:** Interactive container for GL gears rendering demo.
- **Risks/study notes:** Relies on GL-capable backend via `GtkGears`; control logic straightforward.

## FILE: `sources/desktop/gtk/demos/gtk-demo/geninclude.py`
- **Purpose:** Code generation script that scans demo C files and emits a C include containing demo metadata arrays.
- **Important symbols/config:** Extracts title/keywords from top block comment; infers function names `do_<demo>`; creates parent/child groupings from title prefixes before `/`; outputs `DemoData gtk_demos[]`.
- **Dependencies:** Python stdlib only.
- **Integration role:** Build-time metadata assembler for demo index/navigation.
- **Risks/study notes:** Parsing is convention-based (first comment block format); malformed headers break keyword extraction/grouping.

## FILE: `sources/desktop/gtk/demos/gtk-demo/gestures.c`
- **Purpose:** Demonstrates multiple gesture controllers: swipe (touch + touchpad 3-finger), long press, rotate, zoom.
- **Important symbols/config:** Global gesture refs `rotate`/`zoom`; touchpad swipe begin handler rejects touchscreen sequences; drawing area renders swipe vector, rotate+zoom transformed rectangle, and long-press circle.
- **Dependencies:** GTK gesture/event-controller APIs and Cairo drawing.
- **Integration role:** Input/gesture behavior demo across device classes.
- **Risks/study notes:** Uses global static state (`swipe_x/y`, `long_pressed`), so behavior is singleton per process instance.

## FILE: `sources/desktop/gtk/demos/gtk-demo/glarea-gl.fs.glsl`
- **Purpose:** OpenGL (desktop GL 3.30) fragment shader passing interpolated color to output.
- **Important symbols/config:** `in vec4 color; out vec4 outputColor;`.
- **Dependencies:** Paired with GL vertex shader and GLArea program setup elsewhere.
- **Integration role:** Shader asset for non-GLES GLArea path.
- **Risks/study notes:** Minimal shader, mostly for pipeline sanity/per-vertex coloring.

## FILE: `sources/desktop/gtk/demos/gtk-demo/glarea-gl.vs.glsl`
- **Purpose:** OpenGL 3.30 vertex shader applying MVP transform.
- **Important symbols/config:** Inputs `in_position`, `in_color`; uniform `mat4 mvp`; passes `color`.
- **Dependencies:** Host code must bind attribute/uniform names consistently.
- **Integration role:** Desktop GL counterpart to GLES shader.
- **Risks/study notes:** Assumes modern core profile semantics (`in`/`out`).

## FILE: `sources/desktop/gtk/demos/gtk-demo/glarea-gles.fs.glsl`
- **Purpose:** GLES fragment shader variant.
- **Important symbols/config:** `precision highp float; varying vec4 color; gl_FragColor = color;`.
- **Dependencies:** GLES pipeline with matching vertex shader varying.
- **Integration role:** Compatibility shader for GLES contexts.
- **Risks/study notes:** Uses older GLSL ES style (`varying`, `gl_FragColor`), intentionally distinct from GL 3.30.

## FILE: `sources/desktop/gtk/demos/gtk-demo/glarea-gles.vs.glsl`
- **Purpose:** GLES vertex shader variant with MVP transform.
- **Important symbols/config:** `attribute` inputs and `varying` output `color`; uniform `mvp`.
- **Dependencies:** GLES attribute bindings in host code.
- **Integration role:** Mobile/ES shader path complementing desktop GL shaders.
- **Risks/study notes:** API/version-specific syntax; cannot be mixed with GL 3.30 shaders.

