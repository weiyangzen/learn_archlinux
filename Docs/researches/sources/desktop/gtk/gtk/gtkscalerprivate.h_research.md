# Research: sources/desktop/gtk/gtk/gtkscalerprivate.h

Source group: `group-010549-b93592c50770`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/gtk/gtk/gtkscale.c`
- **Purpose:** Implements `GtkScale` (a `GtkRange` subclass) including value label rendering, tick marks, keyboard bindings, formatting, and GtkBuilder `<marks>` parsing.
- **Important symbols/configuration:** `GtkScalePrivate`, `GtkScaleMark`, properties (`digits`, `draw-value`, `has-origin`, `value-pos`), `MAX_DIGITS` (64), mark sort helper `compare_marks()`, formatting path `gtk_scale_format_value()` + optional `GtkScaleFormatValueFunc`.
- **Dependencies:** Core range/adjustment APIs (`GtkRange`, `GtkAdjustment`), private range internals (`_gtk_range_set_stop_values`, `_gtk_range_get_stop_positions`, has-origin helpers), `GtkGizmo` for mark/value subnodes, `GtkBuildable` parser hooks.
- **Integration role:** Bridges user-facing scale API to layout/allocation logic, CSS node/class state (`marks-before/after`, value position classes), accessibility role setup, and keyboard interaction mapping (`move-slider` signal bindings).
- **Risks:** Equality checks on doubles for mark/icon thresholds and range endpoints can be fragile; mark ordering depends on `inverted` sync; custom format callback ownership/lifetime must match destroy notify; large/negative digit settings affect rounding UX and autoscroll smoothness.
- **Study notes:** Follow lifecycle around `draw-value` toggling (`value_widget` create/unparent), then mark pipeline (`add_mark` -> sorted list -> stop values -> gizmo allocation). Builder path (`custom_tag_start/finished`) is key for `.ui`-declared marks and translation context handling.

### FILE: `sources/desktop/gtk/gtk/gtkscale.h`
- **Purpose:** Public API and type declarations for `GtkScale`.
- **Important symbols/configuration:** Type macros, `GtkScaleClass::get_layout_offsets` vfunc, `GtkScaleFormatValueFunc`, exported constructors/getters/setters, mark APIs, format-value callback setter.
- **Dependencies:** `GtkRange` inheritance and GTK public type system macros.
- **Integration role:** Defines stable ABI surface used by apps and other GTK widgets.
- **Risks:** ABI-sensitive class padding and callback contract (returned string must be newly allocated) must be preserved by consumers.
- **Study notes:** Header aligns directly with implementation properties and methods in `gtkscale.c`; good map for API-to-implementation tracing.

### FILE: `sources/desktop/gtk/gtk/gtkscalebutton.c`
- **Purpose:** Implements `GtkScaleButton`, a composite widget with toggle button + popover scale + +/- controls, often used for volume-like controls.
- **Important symbols/configuration:** Private struct fields (`button`, `scale`, `dock`, icon list, autoscroll state), properties (`value`, `adjustment`, `icons`, `active`, `has-frame`, `orientation`), signals (`value-changed`, `popup`, `popdown`), `SCALE_SIZE`.
- **Dependencies:** Template UI resource (`/org/gtk/libgtk/ui/gtkscalebutton.ui`), `GtkScale`/`GtkRange`, popover/toggle/button internals, gesture and scroll controllers, accessible range interface.
- **Integration role:** Wraps a range model (`GtkAdjustment`) into an iconified button UX, syncing icon state, sensitivity of +/- buttons, accessibility value properties, and orientation-dependent layout/inversion.
- **Risks:** Icon selection uses value range partitioning and exact endpoint comparisons; division by tiny range segments can stress index math; autoscroll timeout/state transitions rely on correct cancel/stop sequencing; orientation changes must keep reorder/inversion consistent.
- **Study notes:** Read event flow in order: init/template wiring -> toggle popup/popdown -> scale value changed -> icon/accessibility updates. `apply_orientation()` is the core behavior switch between horizontal and vertical modes.

### FILE: `sources/desktop/gtk/gtk/gtkscalebutton.h`
- **Purpose:** Public API/type declarations for `GtkScaleButton`.
- **Important symbols/configuration:** Type macros, class signal slot `value_changed`, constructors, icon/value/adjustment APIs, popup child accessors, newer APIs for `active` (4.10) and `has-frame` (4.14).
- **Dependencies:** Base `GtkWidget`, `GtkAdjustment`, GTK type system.
- **Integration role:** Exposes composite control APIs while hiding internal template/popover structure.
- **Risks:** Consumers depending on internal child widgets (`get_plus_button`, `get_popup`) are coupled to template structure/styling behavior.
- **Study notes:** Versioned availability macros highlight API evolution points relevant for compatibility checks.

### FILE: `sources/desktop/gtk/gtk/gtkscaler.c`
- **Purpose:** Implements private `GtkScaler`, a `GdkPaintable` wrapper that presents another paintable at scaled coordinates/sizes.
- **Important symbols/configuration:** `GtkScaler` fields (`paintable`, `scale`), `GdkPaintableInterface` methods (`snapshot`, intrinsic size getters, flags passthrough, current-image wrapping), constructor `gtk_scaler_new()`.
- **Dependencies:** `GdkPaintable`, `GtkSnapshot`, invalidation signal forwarding.
- **Integration role:** Utility adapter for rendering assets at a logical scale while preserving paintable semantics and invalidation propagation.
- **Risks:** Intrinsic width/height divide by `scale` and return `int` (precision/truncation concerns); scale must stay `> 0`; invalidation signal connect/disconnect correctness is critical to avoid stale visuals or leaks.
- **Study notes:** Snapshot does inverse transform then paints underlying at multiplied size; this keeps caller-facing dimensions scaled down while source content resolution is preserved.

### FILE: `sources/desktop/gtk/gtk/gtkscalerprivate.h`
- **Purpose:** Private header declaring `GtkScaler` final type and constructor.
- **Important symbols/configuration:** `G_DECLARE_FINAL_TYPE(GtkScaler, ...)`, `gtk_scaler_new(GdkPaintable*, double)`.
- **Dependencies:** `gdk/gdk.h` for `GdkPaintable`.
- **Integration role:** Internal-only contract for GTK subsystems needing paintable scale adaptation.
- **Risks:** Private API, so cross-module usage inside GTK must remain synchronized with implementation details.
- **Study notes:** No public install intent; treat as internal plumbing.

### FILE: `sources/desktop/gtk/gtk/gtkscrollable.c`
- **Purpose:** Implements `GtkScrollable` interface defaults and convenience accessors/mutators for scrolling adjustments/policies.
- **Important symbols/configuration:** Interface properties (`hadjustment`, `vadjustment`, `hscroll-policy`, `vscroll-policy`), optional vfunc `get_border`.
- **Dependencies:** `GtkAdjustment`, `GtkScrollablePolicy`, GObject interface property system.
- **Integration role:** Shared contract used by scrollable widgets and containers (e.g., scrolled windows) to coordinate scroll state and policy.
- **Risks:** Accessors use `g_object_get()` then unref returned object (“horrid hack” comment), so ownership assumptions are subtle; implementors must correctly override properties and keep adjustment values updated during allocation.
- **Study notes:** The top-level doc block is implementation guidance for custom scrollables; it is as important as code for correct behavior.

### FILE: `sources/desktop/gtk/gtk/gtkscrollable.h`
- **Purpose:** Public declaration of `GtkScrollable` interface and helper APIs.
- **Important symbols/configuration:** Interface struct with `get_border` vfunc, standard get/set functions for adjustments and policies, type macros.
- **Dependencies:** GDK/GTK base types (`GtkAdjustment`, `GtkBorder`, enums).
- **Integration role:** Public protocol for “native scrolling” widgets in GTK.
- **Risks:** Mis-implementing interface properties in concrete widgets breaks container coordination; interface casts/macros are legacy-style and require correct runtime typing.
- **Study notes:** Pair with `gtkscrollable.c` docs to understand behavioral obligations beyond signatures.

### FILE: `sources/desktop/gtk/gtk/gtkscrollbar.c`
- **Purpose:** Implements `GtkScrollbar` as a widget wrapper around an internal `GtkRange`, with orientation and adjustment management plus accessibility updates.
- **Important symbols/configuration:** Private fields (`orientation`, `range`), properties (`adjustment`, orientable override), accessible range setter callback, adjustment signal handlers (`changed`, `value-changed`).
- **Dependencies:** `GtkRange`, `GtkAdjustment`, `GtkOrientable`, `GtkBoxLayout`, `GtkAccessibleRange`.
- **Integration role:** Provides standalone scrollbar widget while delegating mechanics to `GtkRange`; synchronizes orientation/layout manager and accessible value/orientation properties.
- **Risks:** Proper disconnection/reconnection when swapping adjustments is essential; wrapper depends on internal child `range` lifecycle; orientation change must keep widget/layout/range in sync.
- **Study notes:** Construction path creates `GtkRange` directly (`g_object_new(GTK_TYPE_RANGE, NULL)`), then configures flippable/expand and uses it as internal engine.

### FILE: `sources/desktop/gtk/gtk/gtkscrollbar.h`
- **Purpose:** Public API/type declaration for `GtkScrollbar`.
- **Important symbols/configuration:** Type macros, constructor, adjustment setter/getter.
- **Dependencies:** `GtkWidget`, `GtkAdjustment`, orientable property inherited via interface override in `.c`.
- **Integration role:** Minimal public surface for apps to instantiate and bind scrollbars to adjustments.
- **Risks:** API is intentionally small; behavior customization mostly depends on CSS and adjustment wiring, not subclass API.
- **Study notes:** Use alongside `GtkAdjustment` semantics (`upper - page_size` for max effective value) when reasoning about thumb position/value bounds.

