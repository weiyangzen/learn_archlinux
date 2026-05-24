# Research: sources/desktop/gtk/gtk/gtknoselection.c

Source group: `group-010542-9355acf9dba1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gtk/gtknoselection.c`
- **Purpose:** Implements `GtkNoSelection`, a thin adapter that wraps a `GListModel` and exposes `GtkSelectionModel` behavior with immutable “no item selected” semantics.
- **Important symbols/config:**  
  - Type: `GtkNoSelection` (`GObject`) implementing `GListModel`, `GtkSectionModel`, `GtkSelectionModel`.  
  - Core property: `model` (`GListModel`, readwrite, explicit notify).  
  - Read-only mirrors: `item-type` (always `G_TYPE_OBJECT`), `n-items`.  
  - Selection vfuncs: `is_selected()` always `FALSE`; `get_selection_in_range()` returns empty `GtkBitset`.
- **Dependencies:** GLib/GObject property/signal system, `GListModel`, `GtkSelectionModel`, `GtkSectionModel`, `GtkBitset`.
- **Integration role:** Used where APIs require a `GtkSelectionModel` but caller wants plain list behavior without selection state; forwards `items-changed` and (if supported) `sections-changed` from wrapped model.
- **Risks/edge cases:**  
  - `gtk_no_selection_get_section()` unconditionally dereferences `self->model`; if section APIs are invoked while `model == NULL`, this would be unsafe.  
  - `item-type` is fixed to `G_TYPE_OBJECT` rather than wrapped model’s type; consumers expecting stricter typing may need to handle this explicitly.
- **Study notes:** Track how callers obtain this model (often via widget page/list APIs) and verify assumptions around nullable `model` when section queries happen.

## `sources/desktop/gtk/gtk/gtknoselection.h`
- **Purpose:** Public API declaration for `GtkNoSelection`.
- **Important symbols/config:**  
  - `GTK_TYPE_NO_SELECTION`, `G_DECLARE_FINAL_TYPE(...)`.  
  - Constructor: `gtk_no_selection_new(GListModel *model)`.  
  - Accessors: `gtk_no_selection_get_model()`, `gtk_no_selection_set_model()`.
- **Dependencies:** `gtktypes.h`, GObject type system, `GListModel` ABI.
- **Integration role:** Defines stable interface for creating and swapping the wrapped list model while preserving no-selection behavior.
- **Risks:** API is intentionally minimal; behavior details (signal forwarding, item-type behavior) are only visible from `.c`, so misuse risk is mostly semantic, not ABI-level.
- **Study notes:** Pair with `GtkSelectionModel` docs to understand when this wrapper is preferable to single/multi selection models.

## `sources/desktop/gtk/gtk/gtknotebook.c`
- **Purpose:** Full `GtkNotebook` implementation: tabbed page container with keyboard navigation, focus management, optional popup menu, scrollable tabs, tab reordering, detachable tabs, cross-notebook DnD, accessibility, and `GtkBuildable` support.
- **Important symbols/config:**  
  - Core structs: `GtkNotebook`, `GtkNotebookPage`, internal `GtkNotebookPages` (`GListModel` + `GtkSelectionModel` view of pages), and `GtkNotebookRootContent` (DnD MIME marker for root-window detach).  
  - Key properties: `page`, `tab-pos`, `show-tabs`, `show-border`, `scrollable`, `enable-popup`, `group-name`, `pages`.  
  - Key signals: `switch-page`, `focus-tab`, `select-page`, `change-current-page`, `move-focus-out`, `reorder-tab`, `page-reordered`, `page-removed`, `page-added`, `create-window`.  
  - Constants/state machine knobs: drag/scroll thresholds (`SCROLL_THRESHOLD`, `DND_THRESHOLD_MULTIPLIER`) and timers (`TIMEOUT_INITIAL`, `TIMEOUT_REPEAT`, `TIMEOUT_EXPAND`).
- **Dependencies:** Broad GTK internals (`GtkWidget`, `GtkStack`, `GtkBox`, event controllers/gestures, drop target/drag source, accessible APIs, CSS node conventions), GLib lists/signals, GDK DnD/content provider.
- **Integration role:**  
  - Widget-level UI container used by applications and builders (`GtkBuildable` child types: page, tab, action widgets).  
  - Exposes pages as a model via `gtk_notebook_get_pages()` for model-driven integrations.  
  - DnD grouping via `group-name` enables tab transfer between notebooks and optional window detachment through `create-window`.
- **Risks/edge cases:**  
  - Complex mutable state (`children`, `first_tab`, `focus_tab`, `cur_page`, drag operation/timers) is error-prone; reordering/removal paths must keep all pointers synchronized.  
  - Focus behavior is highly conditional (tab position, RTL remapping, action widgets, child visibility); regressions here are easy.  
  - Historical constraint remains: page switching refuses invisible children.  
  - DnD detach/reorder relies on timer cleanup and parent restoration of tab labels; missed cleanup can cause UI/state inconsistencies.
- **Study notes:**  
  - Follow lifecycle-critical paths first: insert/remove/reorder (`gtk_notebook_insert_notebook_page`, `gtk_notebook_real_remove`, `gtk_notebook_child_reordered`).  
  - Then trace interaction flows: keyboard actions/signals, `gtk_notebook_focus`, and DnD (`gtk_notebook_motion`, `gtk_notebook_drag_drop`, `do_detach_tab`).  
  - For model integration, inspect `GtkNotebookPages` selection mapping to `cur_page`.

## `sources/desktop/gtk/gtk/gtknotebook.h`
- **Purpose:** Public API surface for `GtkNotebook` and `GtkNotebookPage`.
- **Important symbols/config:**  
  - Types/macros: `GTK_TYPE_NOTEBOOK`, `GTK_TYPE_NOTEBOOK_PAGE`, cast/check macros, `GtkNotebookTab` enum.  
  - Public API groups: page insertion/removal, current-page navigation, tab layout (`tab-pos`, `scrollable`, `show-tabs`, `show-border`), popup enable/disable, per-page tab/menu labels, reorderable/detachable flags, action widgets, page/model access (`gtk_notebook_get_page`, `gtk_notebook_get_pages`).
- **Dependencies:** `gtkwidget.h` and GTK exported types (`GtkWidget`, `GtkPackType`, `GtkPositionType`, `GListModel`).
- **Integration role:** Contract consumed by apps, UI builders, and language bindings; exposes both traditional imperative notebook API and model-oriented page view.
- **Risks:** Header presents many mutating calls that interact in nontrivial ways (visibility, reorderability, detach/group behavior); consumers need ordering discipline.
- **Study notes:** Keep this header as the map of supported operations, then validate nuanced behavior in `.c` (especially visibility/focus/DnD semantics).

