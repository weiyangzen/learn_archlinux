# Research: sources/desktop/gtk/gtk/gtkspinbuttonprivate.h

Source group: `group-010554-8fabcb0a033a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gtk/gtkspinbutton.c`
- **Purpose:** Full `GtkSpinButton` implementation: numeric text entry + up/down controls, value clamping/wrapping, keyboard/mouse/touch interactions, formatting/parsing, and accessibility wiring.
- **Important symbols/config:** `GtkSpinButton` fields (`adjustment`, `digits`, `climb_rate`, `update_policy`, `numeric`, `snap_to_ticks`, `wrap`, timers); constants like `MAX_DIGITS`, `EPSILON`, `TIMEOUT_INITIAL/REPEAT`; properties (`value`, `adjustment`, `digits`, `orientation`, etc.); signals (`input`, `output`, `value-changed`, `activate`, `change-value`, `wrapped`).
- **Dependencies:** Deeply tied to `GtkAdjustment`, `GtkEditable`/`GtkText` delegation, event controllers (`key`, `focus`, `scroll`, gestures), `GtkButton`, `GtkBoxLayout`, and accessibility interfaces (`GtkAccessible`, `GtkAccessibleRange`).
- **Integration role:** Acts as a compound widget bridging text editing, adjustment model, UI controls, and external customization via signals/property API; exposes public constructor/configure/set/get methods used by app/UI builder code.
- **Risks:** Locale-sensitive parsing/filtering (`localeconv`, UTF-8 digit fallback) can be subtle; floating-point comparisons around `EPSILON`; timer lifecycle and repeated-spin acceleration logic are stateful; deprecated `GtkCellEditable` path still present and easy to regress.

## `sources/desktop/gtk/gtk/gtkspinbutton.h`
- **Purpose:** Public API contract for `GtkSpinButton`.
- **Important symbols/config:** `GTK_INPUT_ERROR`; enums `GtkSpinButtonUpdatePolicy`, `GtkSpinType`; full constructor/getter/setter/spin/update API; version-gated APIs (`activates-default` in 4.14).
- **Dependencies:** Requires `GtkWidget` and `GtkAdjustment`-based model semantics from implementation.
- **Integration role:** Stable ABI/API surface for applications, language bindings, and introspection consumers.
- **Risks:** API consumers must understand distinction between update policy, snap-to-ticks, and numeric filtering to avoid unexpected behavior.

## `sources/desktop/gtk/gtk/gtkspinbuttonprivate.h`
- **Purpose:** Internal/private header exposing `gtk_spin_button_get_text_widget()`.
- **Important symbols/config:** Internal accessor returning `GtkText*` delegate widget.
- **Dependencies:** Depends on both public `gtkspinbutton.h` and internal text widget type.
- **Integration role:** Lets other GTK internals interact with spin button’s embedded text widget without exposing this in public API.
- **Risks:** Private API coupling; changes to internal composition (`GtkText` child) can ripple across internal callers.

## `sources/desktop/gtk/gtk/gtkspinner.c`
- **Purpose:** Implementation of `GtkSpinner`, an indefinite activity indicator.
- **Important symbols/config:** `spinning` property; map/unmap starts/pauses animation; CSS-driven icon sizing; SVG paintable (`process-working.gpa`) with frame clock hookup; checked state used to style active spinner.
- **Dependencies:** `GtkSvg`, CSS style node internals, snapshot pipeline, widget lifecycle hooks, accessibility state updates (`BUSY`).
- **Integration role:** Lightweight busy indicator widget for async/loading states; controlled via `start/stop` or `set_spinning`.
- **Risks:** Paintable lifecycle must stay aligned with map/unmap/dispose; reliance on resource path and CSS icon style behavior.

## `sources/desktop/gtk/gtk/gtkspinner.h`
- **Purpose:** Public API for `GtkSpinner`.
- **Important symbols/config:** Construction (`gtk_spinner_new`), imperative control (`start`, `stop`), explicit property API (`set/get_spinning`).
- **Dependencies:** Standard `GtkWidget` type system.
- **Integration role:** Minimal, easy-to-bind interface for activity indication in app UIs.
- **Risks:** Using `set_spinning` directly without accessibility semantics from `start/stop` may miss intended busy-state updates depending on caller patterns.

## `sources/desktop/gtk/gtk/gtkstack.c`
- **Purpose:** Core `GtkStack` implementation plus internal `GtkStackPage` and `GtkStackPages` model/selection adapter; handles page ownership, visibility, selection, transitions, and animated sizing.
- **Important symbols/config:**  
  - `GtkStackPrivate`: `children`, `visible_child`, `last_visible_child`, transition type/duration, `GtkProgressTracker`, `interpolate_size`, `pages`.  
  - `GtkStackPage` per-child metadata: `name`, `title`, `icon_name`, `visible`, `needs_attention`, `use_underline`, a11y context.  
  - Transition helpers: direction-dependent normalization, RTL adjustments, snapshot variants (`crossfade`, `slide`, `under`, `cube`), tick scheduling.
- **Dependencies:** `GtkWidget` allocation/snapshot/measure pipeline, buildable interface, `GtkSelectionModel`/`GListModel`, accessibility (`GtkAccessible`, `GtkATContext`), progress tracker internals.
- **Integration role:** Central page container used by higher-level navigators (`GtkStackSwitcher`, `GtkStackSidebar`) and UI builders; exposes both widget-child API and page-object metadata API.
- **Risks:** High state complexity (visible vs last-visible vs selection model); animation/tick cleanup correctness is critical; duplicate page names only warn (not hard fail); focus preservation across transitions can regress subtly.

## `sources/desktop/gtk/gtk/gtkstack.h`
- **Purpose:** Public API for `GtkStack` and `GtkStackPage`.
- **Important symbols/config:** `GtkStackTransitionType` enum; page metadata accessors (`name/title/icon/visible/needs_attention/use_underline`); stack child management, visible-child control, transition and homogeneity settings, pages selection model getter.
- **Dependencies:** Requires `GtkSelectionModel` type and `GtkWidget` integration.
- **Integration role:** Main contract for multi-page UIs and navigation controls.
- **Risks:** Direction-dependent transition types and child visibility rules can surprise API users if page/widget visibility semantics are mixed.

## `sources/desktop/gtk/gtk/gtkstacksidebar.c`
- **Purpose:** `GtkStackSidebar` controller widget: list-based navigation bound to a stack’s page model.
- **Important symbols/config:** Holds `GtkListBox`, bound `GtkStack`, `GtkSelectionModel`, and page→row hash map; property `stack`; rebuild logic on `items-changed` and `selection-changed`.
- **Dependencies:** `GtkScrolledWindow`, `GtkListBox`, `GtkStack` pages model, page notify signals, accessibility label/relation updates.
- **Integration role:** Alternative navigator UI (sidebar) driven from `GtkStackPage` metadata (`title`, `needs-attention`, `visible`).
- **Risks:** Rebuild-on-any-items-change is simple but potentially inefficient for large page sets; row index stored as static data per build, so full repopulation is relied on for consistency.

## `sources/desktop/gtk/gtk/gtkstacksidebar.h`
- **Purpose:** Public API for `GtkStackSidebar`.
- **Important symbols/config:** Constructor and stack association getters/setters.
- **Dependencies:** Depends on `GtkStack` public type.
- **Integration role:** Declares the binding point between sidebar navigator and stack container.
- **Risks:** Behavior is mostly indirect through stack/page model, so callers must ensure page metadata (especially titles/visibility) is set appropriately.

## `sources/desktop/gtk/gtk/gtkstackswitcher.c`
- **Purpose:** `GtkStackSwitcher` implementation: button/tab-like controller for stack pages, with optional orientation support.
- **Important symbols/config:** `stack`, `pages`, page→button hash table; `PROP_STACK` and `PROP_ORIENTATION`; page-driven button content (`icon-name` vs `title`), `needs-attention` CSS class, drag-hover auto-switch timeout (`TIMEOUT_EXPAND`).
- **Dependencies:** `GtkToggleButton`, `GtkSelectionModel`, `GtkBoxLayout` + `GtkOrientable`, drop motion controller, accessibility roles/states/relations.
- **Integration role:** Primary tab-strip style companion to `GtkStack`, synchronizing both ways with selection model.
- **Risks:** Full clear/repopulate on items change may not scale; button child-index data depends on rebuild consistency; timer cleanup during drag enter/leave must remain correct to avoid stale source IDs.

## `sources/desktop/gtk/gtk/gtkstackswitcher.h`
- **Purpose:** Public API for `GtkStackSwitcher`.
- **Important symbols/config:** Constructor plus `set/get_stack` controller binding.
- **Dependencies:** Relies on `GtkStack` type and underlying selection model behavior.
- **Integration role:** Public entry point for tab-like page switching linked to `GtkStack`.
- **Risks:** Minimal API surface, but runtime behavior depends on `GtkStackPage` metadata quality and visibility state.

