# Research: sources/desktop/gtk/gtk/gtklistbaseprivate.h

Source group: `group-010537-734da550b301`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gtk/gtklevelbar.c`

**Purpose**
Implements `GtkLevelBar` widget behavior: value range handling, continuous/discrete rendering, CSS class state, accessibility meter values, and `GtkBuildable` custom `<offsets>` parsing.

**Important symbols / configuration**
- Type/props/signals: `G_DEFINE_TYPE_WITH_CODE`, properties `value/min-value/max-value/mode/inverted/orientation`, signal `offset-changed`.
- Core state: `min_value`, `max_value`, `cur_value`, `bar_mode`, `orientation`, `inverted`, sorted `offsets`, dynamic `block_widget[]`.
- Defaults in `gtk_level_bar_init()`:
  - Range `[0.0, 1.0]`
  - Offsets: `low=0.25`, `high=0.75`, `full=1.0`
  - Mode: `GTK_LEVEL_BAR_MODE_CONTINUOUS`
- Rendering/allocation split:
  - `gtk_level_bar_render_trough()`
  - `gtk_level_bar_allocate_trough_continuous()`
  - `gtk_level_bar_allocate_trough_discrete()`
- Style-class logic:
  - Widget mode classes: `.continuous` / `.discrete`
  - Block classes: `.filled` / `.empty` plus offset class name.

**Dependencies**
- GTK internals: `GtkGizmo`, CSS nodes, widget measurement/allocation internals.
- Interfaces: `GtkOrientable`, `GtkAccessibleRange`, `GtkBuildable`.
- GLib containers/signals (`GList`, `GParamSpec`, `g_signal_*`).

**Integration role**
`GtkLevelBar` is a concrete value-indicator widget in GTK, consumed through public API (`gtklevelbar.h`) and builder XML (`<offsets><offset .../>`). It bridges model-like numeric state to CSS-driven visual states and accessibility value updates.

**Risks / edge cases**
- `gtk_level_bar_set_value()` does not clamp input; API docs imply caller should stay in range.
- `offset_sort_func()` returns boolean-style comparison (`0/1`), not full tri-state; ordering stability may be imperfect for equal/descending cases.
- `set_min_value()` clamps current value upward but does **not** call `gtk_level_bar_ensure_offsets_in_range()` (max setter does), so offset correction can be asymmetric until later updates.
- Discrete block count uses rounded min/max; non-integer ranges may produce surprising block counts.

**Study notes**
- Good file for understanding GTK’s internal “widget as composition of CSS nodes + gizmos.”
- Track interplay of value changes with:
  1. style recomputation,
  2. queue allocate/resize,
  3. accessibility property updates.

---

## `sources/desktop/gtk/gtk/gtklevelbar.h`

**Purpose**
Public API declaration for `GtkLevelBar`.

**Important symbols / configuration**
- Type macros: `GTK_TYPE_LEVEL_BAR`, `GTK_LEVEL_BAR`, `GTK_IS_LEVEL_BAR`.
- Stock offset name constants:
  - `GTK_LEVEL_BAR_OFFSET_LOW`
  - `GTK_LEVEL_BAR_OFFSET_HIGH`
  - `GTK_LEVEL_BAR_OFFSET_FULL`
- Public constructors and mutators/accessors for mode/value/min/max/inverted/offsets.
- Autoptr cleanup macro.

**Dependencies**
- Publicly depends on `gtkwidget.h` and `GtkLevelBarMode` type exposure via GTK headers.

**Integration role**
Defines stable API surface applications use; implementation details (offset list, block widgets, buildable parser) remain private in `.c`.

**Risks / edge cases**
- Header does not enforce value-range semantics at compile time; runtime checks are in implementation.
- Offset names are plain strings: collisions/misspellings are runtime-only issues.

**Study notes**
Use this to map what is ABI/API versus internal behavior in `gtklevelbar.c`.

---

## `sources/desktop/gtk/gtk/gtklinkbutton.c`

**Purpose**
Implements hyperlink-style button (`GtkLinkButton`) with URI storage, click activation, visited-state styling/accessibility, drag source content, and context-menu copy action.

**Important symbols / configuration**
- Type: `G_DEFINE_TYPE(GtkLinkButton, ..., GTK_TYPE_BUTTON)`.
- Properties:
  - `uri` (string)
  - `visited` (boolean, explicit notify)
- Signal:
  - `activate-link` (default handler launches URI; handlers can override by returning `TRUE`).
- Actions/bindings:
  - `clipboard.copy`
  - `menu.popup`
  - keyboard shortcuts for popup menu (`Shift+F10`, `Menu`).
- Launch path:
  - `file:` URIs via `GtkFileLauncher`
  - others via `GtkUriLauncher`
  - async completion handled in `launch_done`.
- UX details:
  - Tooltip shows URI when label differs and no explicit tooltip set.
  - DnD content provider exports URI formats (`text/uri-list`, `_NETSCAPE_URL`, string).

**Dependencies**
- GTK button/action/gesture/popover APIs.
- Launcher APIs (`GtkFileLauncher`, `GtkUriLauncher`).
- Clipboard + DnD content provider (`GdkContentProvider`, formats).

**Integration role**
Provides app-facing clickable link widget with default desktop URI-open behavior while preserving override hooks (`activate-link`) and consistent GTK action/gesture patterns.

**Risks / edge cases**
- `gtk_link_button_activate_link()` assumes `uri` is valid/non-null at activation time.
- Launch failures only log warning; no user-facing error channel.
- Visited state is local widget state, not shared global history.

**Study notes**
Useful reference for GTK action installation + gesture + popover + async launcher integration in one widget.

---

## `sources/desktop/gtk/gtk/gtklinkbutton.h`

**Purpose**
Public API for `GtkLinkButton`.

**Important symbols / configuration**
- Type macros and `gtk_link_button_get_type()`.
- Constructors:
  - `gtk_link_button_new(uri)`
  - `gtk_link_button_new_with_label(uri, label)`
- URI and visited state getters/setters.
- Autoptr cleanup macro.

**Dependencies**
- Publicly depends on `gtkbutton.h`.

**Integration role**
Exposes the minimal contract; implementation details like context menu, DnD, and launcher selection remain private.

**Risks / edge cases**
- Caller must pass valid non-NULL URI for constructors/setters.
- No API-level validation beyond runtime checks.

**Study notes**
Pair with `.c` to understand where public behavior is implicit (e.g., visited reset on URI change).

---

## `sources/desktop/gtk/gtk/gtklistbase.c`

**Purpose**
Core abstract infrastructure for GTK list widgets (e.g., list/grid variants): scrolling/anchor math, selection semantics, focus navigation, keyboard actions, child allocation/virtualization, and rubberband selection with autoscroll.

**Important symbols / configuration**
- Abstract type: `G_DEFINE_ABSTRACT_TYPE_WITH_CODE(GtkListBase, ...)`.
- Private state (`GtkListBasePrivate`):
  - item manager, selection model, orientation
  - horizontal/vertical adjustments + policies
  - anchor/selected/focus trackers
  - tab behavior
  - rubberband drag state
  - autoscroll tick state
- Virtual methods used by subclasses:
  - `split`, `create_list_widget`, `prepare_section`, `create_header_widget`
  - `get_allocation`, `get_position_from_allocation`, `get_items_in_rect`
  - `move_focus_along`, `move_focus_across`
- Installed actions:
  - `list.scroll-to-item`
  - `list.select-item`
  - `list.select-all`
  - `list.unselect-all`
- Keyboard bindings implement navigation + selection modifiers.
- Anchor-based scrolling:
  - `gtk_list_base_set_anchor()`
  - `gtk_list_base_update_adjustments()`
  - keeps a stable item corner in view across model/layout churn.
- Rubberband:
  - start/update/end via `GtkGestureDrag`
  - visual active-state preview + final `GtkSelectionModel` update
  - edge autoscroll via tick callback.

**Dependencies**
- Heavy GTK private subsystems:
  - `GtkListItemManager`, trackers/tiles, list item base/header internals
  - CSS boxes/nodes internals for clipping/allocation
  - adjustments/scrollable/orientable interfaces
  - bitsets for range selection operations.

**Integration role**
Acts as the non-public behavioral engine for GTK’s modern list-family widgets. Subclasses provide geometry/creation logic via vfuncs; `GtkListBase` centralizes interaction, selection, and scrolling consistency.

**Risks / edge cases**
- Complex anchor + adjustment math is correctness-sensitive, especially RTL/horizontal flipping paths.
- Rubberband selection depends on subclass `get_items_in_rect()` quality.
- Focus/selection logic has many modifier-path branches; regressions can surface as subtle keyboard UX issues.
- Autoscroll tick lifecycle must be cleaned correctly to avoid stale callbacks.

**Study notes**
- Read in layers:
  1. vfunc contracts (geometry/focus movement),
  2. anchor/adjustment update flow,
  3. input handling (keyboard + drag).
- This file is central for debugging “list scroll jumps,” focus drift, and selection anomalies.

---

## `sources/desktop/gtk/gtk/gtklistbase.h`

**Purpose**
Public declaration of abstract `GtkListBase` type plus high-level behavior docs (shortcuts/actions).

**Important symbols / configuration**
- Type macros and `gtk_list_base_get_type()`.
- No public operational API beyond type exposure and autoptr cleanup; behavior is mostly internal/subclass-facing.

**Dependencies**
- Publicly includes `gtkwidget.h` and `gtkselectionmodel.h`.

**Integration role**
Documents user-visible interaction model for list widgets and exposes base type identity to GTK consumers.

**Risks / edge cases**
- Since API surface is minimal, most extension/customization occurs through internal/private headers and subclass internals, limiting external stability guarantees.

**Study notes**
Treat this as conceptual contract; implementation details live in `gtklistbase.c` and private headers.

---

## `sources/desktop/gtk/gtk/gtklistbaseprivate.h`

**Purpose**
Private interface for `GtkListBase` subclasses and internals.

**Important symbols / configuration**
- Defines instance/class structs and required vfunc table:
  - layout/tiling (`split`, `get_allocation`, `get_position_from_allocation`)
  - widget creation (`create_list_widget`, `create_header_widget`, `prepare_section`)
  - navigation/selection geometry (`get_items_in_rect`, `move_focus_*`)
- Declares internal helpers for:
  - model attachment
  - anchor management
  - rubberband toggle
  - tab behavior
  - allocation and programmatic scroll (`gtk_list_base_scroll_to`).

**Dependencies**
- Private manager internals: `gtklistitemmanagerprivate.h`
- Internal GTK utilities via `gtkprivate.h`.

**Integration role**
Defines the subclass contract that concrete list widgets must satisfy to plug into `GtkListBase` core logic.

**Risks / edge cases**
- Contract is internal and tightly coupled; vfunc mistakes in subclasses can break focus, selection, and scroll invariants.
- Any signature/behavior shifts here can ripple across multiple internal widgets.

**Study notes**
Start here before implementing/extending a GTK internal list widget; it clarifies exactly which geometry/navigation primitives subclasses own.

