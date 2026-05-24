# Research: sources/desktop/gtk/demos/gtk-demo/demotaggedentry.h

Source group: `group-010376-9de452bc4e29`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/gtk/demos/gtk-demo/demo4widget.c`
- **Purpose**: Custom `GtkWidget` demo that renders animated gradient text masking effects; `progress` controls split position between two masked render passes.
- **Important symbols/config**:
  - `Demo4Widget` fields: `layout` (`PangoLayout` for `"123"`), `stops[8]` gradient stops, `progress` (`0..1`), `tick` callback id.
  - Property: `"progress"` (`double`, default `0.5`).
  - `rotate_colors()` tick callback rotates hue each frame via HSLA conversion helpers.
  - `demo4_widget_snapshot()` composes two mask modes (`INVERTED_*` and non-inverted) around `progress`.
- **Dependencies**: GTK4 snapshot/mask APIs, Pango text layout, Graphene geometry types, internal HSLA helpers from `hsla.h` (`_gdk_hsla_init_from_rgba`, `_gdk_rgba_init_from_hsla`).
- **Integration role**: Standalone demo widget instantiated by `demo4_widget_new()`; designed to be property-driven by external UI controls/animations.
- **Risks**:
  - Uses private-style `_gdk_*` HSLA helpers (portability/API stability risk outside this tree).
  - Several divisions by widget/layout width (`5.0 / width`, scaling) assume non-zero dimensions.
- **Study notes**: Good example of GTK4 render-node composition (`push_mask`/`pop`) and layered masking to create wipe-like text effects.

### FILE: `sources/desktop/gtk/demos/gtk-demo/demo4widget.h`
- **Purpose**: Public type/new-constructor declaration for `Demo4Widget`.
- **Important symbols/config**: `DEMO4_TYPE_WIDGET`, `G_DECLARE_FINAL_TYPE`, `demo4_widget_new()`.
- **Dependencies**: GTK type system (`GtkWidget` subclassing macros).
- **Integration role**: Consumed by demo registration/creation code.
- **Risks**: None beyond standard GObject type linkage.
- **Study notes**: Minimal modern GTK header pattern.

### FILE: `sources/desktop/gtk/demos/gtk-demo/demochild.c`
- **Purpose**: Minimal custom child widget that draws a solid color block and reports fixed size.
- **Important symbols/config**:
  - `DemoChild.color` parsed from constructor string.
  - `demo_child_snapshot()` fills full allocation with `gtk_snapshot_append_color`.
  - `demo_child_measure()` returns `32x32` for min/natural.
- **Dependencies**: GTK snapshot + measure virtuals, `gdk_rgba_parse`.
- **Integration role**: Utility/demo child for layout/container demonstrations.
- **Risks**: `gdk_rgba_parse` return value ignored; invalid color strings silently fallback to default-initialized color.
- **Study notes**: Clear reference for implementing only `measure` + `snapshot` in a small `GtkWidget` subclass.

### FILE: `sources/desktop/gtk/demos/gtk-demo/demochild.h`
- **Purpose**: Type and constructor declaration for `DemoChild`.
- **Important symbols/config**: `DEMO_TYPE_CHILD`, `demo_child_new(const char *color)`.
- **Dependencies**: GTK GObject macros.
- **Integration role**: API surface for code that populates custom-layout demos.
- **Risks**: None specific.
- **Study notes**: Straightforward final-type header.

### FILE: `sources/desktop/gtk/demos/gtk-demo/demoimage.c`
- **Purpose**: Composite widget wrapping `GtkImage` with drag/drop and clipboard copy/paste for paintables/textures plus context popover actions.
- **Important symbols/config**:
  - Internal children: `image`, `popover`.
  - Property: `"icon-name"` proxies to inner `GtkImage`.
  - Drag source: `prepare_drag`, `drag_begin` with custom drag icon.
  - Drop target accepts `GDK_TYPE_PAINTABLE`.
  - Widget actions: `clipboard.copy`, `clipboard.paste`.
- **Dependencies**: GTK DnD controllers, `GdkClipboard` async read, icon theme lookup, `glib/gi18n` for mnemonics.
- **Integration role**: Reusable demo component for image transfer semantics in GTK4.
- **Risks**:
  - Unhandled storage types (`GICON`, `EMPTY`) log warnings and may degrade behavior.
  - `prepare_drag()` may create provider with `NULL` paintable if source extraction fails.
- **Study notes**: Shows practical distinction between `GDK_TYPE_TEXTURE` (serializable) and generic `GDK_TYPE_PAINTABLE`.

### FILE: `sources/desktop/gtk/demos/gtk-demo/demoimage.h`
- **Purpose**: Type/constructor declaration for `DemoImage`.
- **Important symbols/config**: `DEMO_TYPE_IMAGE`, `demo_image_new(icon_name)`.
- **Dependencies**: GTK declarations + `G_BEGIN_DECLS`.
- **Integration role**: Public entry for building demo UI with icon-backed images.
- **Risks**: None specific.
- **Study notes**: Standard C ABI-safe header style.

### FILE: `sources/desktop/gtk/demos/gtk-demo/demolayout.c`
- **Purpose**: Custom `GtkLayoutManager` interpolating child positions between 4x4 grid and circle arrangement; supports shuffle for circle ordering.
- **Important symbols/config**:
  - State: `position` (`0..1` blend), `pos[16]` permutation.
  - `measure()`: reserves size via rough circle formula.
  - `allocate()`: computes grid coords (`gx/gy`) and circle coords (`cx/cy`), then lerps by `position`.
  - `demo_layout_shuffle()` randomizes `pos`.
- **Dependencies**: GTK layout manager APIs, math (`sin/cos`, `G_PI`), GLib RNG.
- **Integration role**: Used by `DemoWidget` to animate layout transitions on click.
- **Risks**:
  - Hardcoded `16` slots; more than 16 laid-out children can overrun `pos[]`.
  - Assumes roughly uniform child sizes/alignment; unusual margins/alignment can visually drift.
- **Study notes**: Useful template for custom layout animation via external state + repeated `queue_allocate`.

### FILE: `sources/desktop/gtk/demos/gtk-demo/demolayout.h`
- **Purpose**: Exposes `DemoLayout` type and control API.
- **Important symbols/config**: `demo_layout_new`, `demo_layout_set_position`, `demo_layout_shuffle`.
- **Dependencies**: GTK type macros.
- **Integration role**: Called by parent widget/controller (`demowidget.c`) during animation.
- **Risks**: No range checks in API (`position` caller-managed).
- **Study notes**: Clean separation of layout engine vs animation driver.

### FILE: `sources/desktop/gtk/demos/gtk-demo/demotaggedentry.c`
- **Purpose**: Two custom widgets:
  - `DemoTaggedEntry`: editable entry-like container delegating text editing to internal `GtkText`.
  - `DemoTaggedEntryTag`: tag chip widget with optional close button and click signals.
- **Important symbols/config**:
  - `G_DEFINE_TYPE_WITH_CODE(... GTK_TYPE_EDITABLE ...)` + delegate methods.
  - Tagged entry installs editable properties via `gtk_editable_install_properties(object_class, 1)`.
  - Loads CSS resource `/tagged_entry/tagstyle.css` at display priority `800`; adds CSS class `"tagged"`.
  - Tag properties: `"label"`, `"has-close-button"` (`EXPLICIT_NOTIFY`).
  - Tag signals: `"clicked"`, `"button-clicked"`.
- **Dependencies**: GTK Editable delegation APIs, widget parenting APIs, CSS provider/resource loading, accessibility property/role APIs.
- **Integration role**: Demonstrates advanced composite editable control and reusable tag subcomponent for tokenized-input UIs.
- **Risks**:
  - CSS provider installed globally per display in each instance init; repeated instances may duplicate providers.
  - `style` field exists but is unused here (dead state / incomplete feature cue).
- **Study notes**: Good pattern for wrapping editable internals while exposing standard `GtkEditable` behavior externally.

### FILE: `sources/desktop/gtk/demos/gtk-demo/demotaggedentry.h`
- **Purpose**: Public API for `DemoTaggedEntry` and `DemoTaggedEntryTag`.
- **Important symbols/config**:
  - Type macros for both widgets.
  - Tag management APIs (`add`, `insert_tag_after`, `remove`).
  - Tag value APIs (`get/set_label`, `get/set_has_close_button`).
- **Dependencies**: GTK + C linkage guards.
- **Integration role**: External demo/application code can compose tokenized entry behavior.
- **Risks**: API allows arbitrary tag widgets in add/insert, so caller must ensure compatible sizing/behavior.
- **Study notes**: Clear split between container control and chip-like tag object API.

### FILE: `sources/desktop/gtk/demos/gtk-demo/demowidget.c`
- **Purpose**: Parent widget that animates transitions of children using `DemoLayout` between grid and circle.
- **Important symbols/config**:
  - State: `backward`, `start_time`, `tick_id`.
  - Tick callback `transition()` updates layout `position` over `DURATION` (0.5s), then toggles direction.
  - On forward restart, calls `demo_layout_shuffle()` to vary arrangement.
  - Click gesture starts animation if idle.
- **Dependencies**: `demolayout.h`, frame clock timing, tick callback APIs.
- **Integration role**: Interaction controller for `DemoLayout`; owns children and sets layout manager type to `DEMO_TYPE_LAYOUT`.
- **Risks**:
  - Animation start depends on non-null frame clock (normally mapped widgets); unusual lifecycle states could affect timing.
  - Dispose unparents children but does not explicitly remove running tick callback (usually safe via widget destruction lifecycle, but lifecycle-coupled).
- **Study notes**: Compact example of input-driven layout animation without separate animation framework.

### FILE: `sources/desktop/gtk/demos/gtk-demo/demowidget.h`
- **Purpose**: Type/constructor plus child-attachment API for `DemoWidget`.
- **Important symbols/config**: `demo_widget_new`, `demo_widget_add_child`.
- **Dependencies**: GTK type macros.
- **Integration role**: Container API used by demo setup code to add animatable children.
- **Risks**: No defensive checks in `add_child`; caller must pass valid widget and ownership expectations.
- **Study notes**: Minimal API over a custom layout-backed container.

### FILE: `sources/desktop/gtk/demos/gtk-demo/dialog.c`
- **Purpose**: Dialog demo showing both simple message dialog and interactive dialog that edits/copied values back to main window entries.
- **Important symbols/config**:
  - Global singleton `window`, with global entries `entry1/entry2`.
  - `message_dialog_clicked()`: deprecated `GtkMessageDialog` usage (guarded by ignore deprecation macro), count-based secondary text via `ngettext`.
  - `interactive_dialog_clicked()`: builds modal dialog with local entries, copies back on `GTK_RESPONSE_OK`.
  - `ResponseData` passed via `g_signal_connect_data` and freed with closure notify.
- **Dependencies**: GTK dialog/window/widgets, gettext i18n utilities.
- **Integration role**: Classic transient-dialog behavior demo for gtk-demo launcher.
- **Risks**:
  - Uses static globals, so not reusable/reentrant as a general component.
  - Includes deprecated API path intentionally for demonstration.
- **Study notes**: Useful for comparing one-shot message dialogs vs custom content dialogs with response handling.

### FILE: `sources/desktop/gtk/demos/gtk-demo/dnd.c`
- **Purpose**: Full drag-and-drop playground demo: movable/rotatable canvas items, color/style drops, context menu actions, and trash-drop deletion with animated SVG.
- **Important symbols/config**:
  - `CanvasItem` custom widget with label in `GtkFixed`, transform state (`angle`, `delta`, radius), optional inline editor.
  - Two DnD domains:
    - Canvas-item move (`GTK_TYPE_WIDGET`, action `MOVE`).
    - Styling drops on item label (`GDK_TYPE_RGBA` or CSS-class string).
  - Gesture controllers: rotate, click-to-front, click/release editing/context-menu logic.
  - Helper swatch widget `ColorSwatch` exports RGBA on drag.
  - Dynamic CSS generation for named color classes + resource CSS `/dnd/dnd.css`.
- **Dependencies**: GTK controllers (drag source/drop target/gestures), GSK transforms, GtkSvg paintable state API, CSS providers/resources.
- **Integration role**: Demonstrates advanced interaction composition (editing + DnD + theming + popovers) in one demo window.
- **Risks**:
  - Significant lifetime coupling via `g_object_set_data` keys (`dragged-item`, `hotspot`, `trash`) and raw pointers.
  - Assumes `gtk_widget_pick` ancestry paths remain stable; unexpected widget hierarchy changes can break item resolution.
  - Theme darkness detection heuristic (`GTK_THEME` suffix / prefer-dark) may misclassify custom themes.
- **Study notes**: Rich reference for GTK4 multi-controller orchestration and custom drag icons/hotspots.

### FILE: `sources/desktop/gtk/demos/gtk-demo/dnd.css`
- **Purpose**: Styling/animations for canvas items and draggable image swatches (`rainbow1/2/3`).
- **Important symbols/config**:
  - Base padding/margin for `label.canvasitem`.
  - `rainbow1`: static gradient.
  - `rainbow2`/`rainbow3`: `@keyframes` animated gradient direction/color order.
- **Dependencies**: Consumed by `dnd.c` via `/dnd/dnd.css` resource load.
- **Integration role**: Provides visual effect classes that can be drag-dropped onto canvas items.
- **Risks**: Infinite 1s animations can increase CPU/GPU usage on low-end systems if many items are animated.
- **Study notes**: Demonstrates class-based style transfer by dropping class names as string content.

### FILE: `sources/desktop/gtk/demos/gtk-demo/drawingarea.c`
- **Purpose**: DrawingArea demo with two examples:
  - Cairo compositing/group effects (“Knockout groups”).
  - Interactive scribble painting with drag gestures and persistent backing surface.
- **Important symbols/config**:
  - Global `surface` (`cairo_surface_t*`) as scribble backing store.
  - `create_surface()` rebuilds ARGB32 surface on resize/mismatch.
  - Scribble input via `GtkGestureDrag` (`drag-begin/update/end`) calling `draw_brush`.
  - `groups_draw()` creates intermediate Cairo surfaces (`overlay`, `punch`, `circles`) to demonstrate blend operators (`DEST_OUT`, `ADD`).
- **Dependencies**: GTK DrawingArea APIs, Cairo drawing/compositing, gesture controllers.
- **Integration role**: Educational demo for immediate-mode custom drawing + stateful painting.
- **Risks**:
  - Global `surface`/`window` make this non-reentrant and single-instance.
  - `fill_checks()` logic assumes call at origin and power-of-two check size; less general than utility-style code.
- **Study notes**: Good contrast between stateless redraw (`groups_draw`) and stateful canvas (`scribble`).

