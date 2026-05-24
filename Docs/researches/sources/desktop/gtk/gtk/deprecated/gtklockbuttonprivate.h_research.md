# Research: sources/desktop/gtk/gtk/deprecated/gtklockbuttonprivate.h

Source group: `group-010577-4c184abc0d38`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gtk/deprecated/gtkinfobar.c`
- **Purpose:** Implements deprecated `GtkInfoBar` as a `GtkWidget` with content area, action area, optional close button, and reveal animation.
- **Important symbols/config:** `GtkInfoBar` struct fields (`content_area`, `action_area`, `close_button`, `revealer`), properties (`message-type`, `show-close-button`, `revealed`), signals (`response`, action `close` bound to `Escape`), `ResponseData` metadata on action widgets.
- **Dependencies:** Core GTK widget APIs (`GtkBox`, `GtkButton`, `GtkRevealer`, `GtkGestureClick`), `GtkBuildable` custom parsing for `<action-widgets>`, GLib object data/signals.
- **Integration role:** Bridges Dialog-like response patterns into inline UI; integrates with Builder XML (`<child type="action">` and `<action-widgets>` mapping IDs to response IDs).
- **Risks:** Mixed ways of adding action widgets can bypass response metadata; `clear_response_data()` assumes metadata exists; default-response setup depends on a window ancestor; heavily deprecated (4.10), migration expected.
- **Study notes:** `set_message_type()` mutates CSS classes (`info/warning/question/error`); revealed state is animation state, not `visible`; click gesture can trigger default response from primary click on the bar.

## `sources/desktop/gtk/gtk/deprecated/gtkinfobar.h`
- **Purpose:** Public API surface for `GtkInfoBar`.
- **Important symbols/config:** Type macros, constructors, action/content management, response helpers, and state setters/getters.
- **Dependencies:** `GtkWidget`, `GtkMessageType`, deprecated dialog-like response model.
- **Integration role:** Header contracts used by applications and Builder-generated code.
- **Risks:** Entire API marked deprecated in 4.10; keeping usage extends migration debt.
- **Study notes:** API shape closely mirrors `GtkDialog` patterns but for inline bars.

## `sources/desktop/gtk/gtk/deprecated/gtkliststore.c`
- **Purpose:** Implements deprecated `GtkListStore` model with `GtkTreeModel`, `GtkTreeSortable`, drag source/dest, and `GtkBuildable`.
- **Important symbols/config:** Private state (`seq`, `column_headers`, `sort_list`, `stamp`, `sort_column_id`), iterator validation via `stamp`, row mutation APIs, atomic insert APIs (`insert_with_values*`), builder parsers for `<columns>` and `<data>`.
- **Dependencies:** GLib `GSequence`, GTK tree model/sort/drag interfaces, internal tree-data helpers (`_gtk_tree_data_list_*`), Builder parser utilities.
- **Integration role:** Legacy backbone for `GtkTreeView` data, sorting, reordering, and DnD semantics.
- **Risks:** Deprecated since 4.10; many mutation APIs emit multiple signals unless atomic forms are used; `iter` validity is fragile across clears/stamp changes; Builder `<data>` with zero columns triggers `g_error()` (fatal).
- **Study notes:** Sorting/reordering logic computes old/new position maps for `rows-reordered`; type conversion paths are permissive but warn/fail at runtime.

## `sources/desktop/gtk/gtk/deprecated/gtkliststore.h`
- **Purpose:** Public API for `GtkListStore`.
- **Important symbols/config:** Type/class structs, creation/type configuration, mutation/reorder/move/sort-related entry points.
- **Dependencies:** Deprecated tree model/sortable headers.
- **Integration role:** Contract for legacy tree-view model usage.
- **Risks:** Most APIs explicitly deprecated in favor of `GListStore`.
- **Study notes:** Header exposes broad mutable surface; consumers must handle signaling semantics carefully.

## `sources/desktop/gtk/gtk/deprecated/gtklockbutton.c`
- **Purpose:** Implements deprecated `GtkLockButton`, a permission-gated button for acquiring/releasing `GPermission`.
- **Important symbols/config:** Properties (`permission`, text/tooltip variants), async handlers (`acquire_cb`, `release_cb`), state machine in `update_state()`, template children from `/org/gtk/libgtk/ui/gtklockbutton.ui`.
- **Dependencies:** `GPermission`, `GCancellable`, GTK template machinery, `GtkStack` + `GtkImage` + labels.
- **Integration role:** UI wrapper around authorization frameworks (e.g., PolicyKit-backed permissions).
- **Risks:** Async operation lifecycle is subtle if `permission` changes while request is in-flight; widget is deprecated and planned removal in GTK 5.
- **Study notes:** Visibility/sensitivity are computed from `(allowed, can_acquire, can_release)`; button hides when allowed-but-not-releasable.

## `sources/desktop/gtk/gtk/deprecated/gtklockbutton.h`
- **Purpose:** Public API for `GtkLockButton`.
- **Important symbols/config:** Type macros, constructor, permission getter/setter.
- **Dependencies:** `GtkButton`, `GPermission`.
- **Integration role:** Minimal external contract for permission-bound lock/unlock UI.
- **Risks:** Deprecated in 4.10, with explicit GTK 5 removal note.
- **Study notes:** Very small API; behavior mostly configured by permission object state.

## `sources/desktop/gtk/gtk/deprecated/gtklockbuttonprivate.h`
- **Purpose:** Internal helper declaration.
- **Important symbols/config:** `_gtk_lock_button_get_current_text()`.
- **Dependencies:** Internal use of `GtkLockButton`.
- **Integration role:** Lets internal code inspect currently visible lock/unlock label text.
- **Risks:** Private API; unstable for external consumers.
- **Study notes:** Indicates test/introspection-style internal coupling.

## `sources/desktop/gtk/gtk/deprecated/gtkmessagedialog.h`
- **Purpose:** Public header for deprecated `GtkMessageDialog`.
- **Important symbols/config:** `GtkButtonsType` enum and constructors/formatting helpers (`new`, `new_with_markup`, secondary text/markup setters, `get_message_area`).
- **Dependencies:** `GtkDialog`, `GtkMessageType`, `GtkDialogFlags`.
- **Integration role:** Legacy modal message UX API with canned button sets.
- **Risks:** Deprecated in 4.10; continued use conflicts with modern GTK guidance and migration.
- **Study notes:** Header documents HIG discouragement of some canned button combinations.

## `sources/desktop/gtk/gtk/deprecated/gtkrender.c`
- **Purpose:** Implements deprecated style-context-to-Cairo rendering helpers and snapshot rendering bridges.
- **Important symbols/config:** `gtk_render_*` family (check, option, arrow, background, frame, focus, layout, etc.) and `gtk_snapshot_render_*` helpers.
- **Dependencies:** `GtkStyleContext`, `GtkSnapshot`, `GskRenderNode`, Cairo, internal CSS snapshot APIs.
- **Integration role:** Compatibility layer from old immediate-mode rendering to GTK4 snapshot/style internals.
- **Risks:** Deprecated in 4.10; repeated snapshot/node creation has overhead; `gtk_render_icon()` in this snippet does not unref the render node after draw (leak risk).
- **Study notes:** Most helpers are thin wrappers: build snapshot node, draw with Cairo, then clean up.

## `sources/desktop/gtk/gtk/deprecated/gtkrender.h`
- **Purpose:** Public declarations for deprecated rendering helpers.
- **Important symbols/config:** Function prototypes for `gtk_render_*` and `gtk_snapshot_render_*`.
- **Dependencies:** Cairo, Pango, GDK, `GtkStyleContext`, `GtkSnapshot`.
- **Integration role:** API boundary for legacy drawing codepaths.
- **Risks:** All entries deprecated; migration should target direct snapshot/render-node approaches.
- **Study notes:** Header still central when auditing older widgets/themes for rendering debt.

## `sources/desktop/gtk/gtk/deprecated/gtkshortcutlabel.c`
- **Purpose:** Implements `GtkShortcutLabel`, rendering accelerator strings into keycap-like visual tokens.
- **Important symbols/config:** Properties (`accelerator`, `disabled-text`), parser pipeline (`parse_range`/`parse_sequence`/`parse_combination`), label generation (`get_labels`, modifier/key symbol mapping), a11y relation rebuild.
- **Dependencies:** GDK keyval/modifier APIs, GTK label/widget parenting, i18n translation contexts.
- **Integration role:** UI component used by shortcuts UI (`GtkShortcutsWindow` ecosystem).
- **Risks:** Parsing failures only warn and may leave partial render; uses markup and special Unicode glyphs that depend on font/rendering support; deprecated for GTK 5 removal.
- **Study notes:** Supports complex accelerator grammar (`&`, `+`, `...`, space-separated alternatives) and enforces LTR layout for consistent modifier ordering.

## `sources/desktop/gtk/gtk/deprecated/gtkshortcutlabel.h`
- **Purpose:** Public API for `GtkShortcutLabel`.
- **Important symbols/config:** Constructor plus accelerator/disabled-text getters/setters.
- **Dependencies:** `GtkWidget`.
- **Integration role:** External contract for shortcut token display widgets.
- **Risks:** Header says available, but implementation is deprecated (4.18) and slated for GTK 5 removal.
- **Study notes:** Small API; behavior is mostly string-driven.

## `sources/desktop/gtk/gtk/deprecated/gtkshortcutsgroup.c`
- **Purpose:** Implements `GtkShortcutsGroup`, a titled set of shortcut rows, usually inside a section/window.
- **Important symbols/config:** Properties (`title`, `view`, internal size-group props, computed `height`), `GtkBuildable` child handling, `add_shortcut()` API.
- **Dependencies:** `GtkBox`, `GtkShortcutsShortcut`, `GtkSizeGroup`, accessibility relations.
- **Integration role:** Intermediate layout/filter unit for shortcuts pages; shares size groups so shortcut columns align.
- **Risks:** Deprecated in 4.18; internal-only properties (`accel-size-group`, `title-size-group`, `height`) can be misused if treated as public knobs.
- **Study notes:** `height` is a semantic line-count metric used by section reflow, not pixel height.

## `sources/desktop/gtk/gtk/deprecated/gtkshortcutsgroup.h`
- **Purpose:** Public header for `GtkShortcutsGroup`.
- **Important symbols/config:** Type macros and `gtk_shortcuts_group_add_shortcut()`.
- **Dependencies:** `GtkShortcutsShortcut`.
- **Integration role:** Programmatic addition entry point complementing Builder child tags.
- **Risks:** API deprecated in 4.18.
- **Study notes:** Intentionally narrow API; container internals are managed by GTK.

## `sources/desktop/gtk/gtk/deprecated/gtkshortcutssection.c`
- **Purpose:** Implements `GtkShortcutsSection`, which paginates and filters groups for a major app mode in shortcuts UI.
- **Important symbols/config:** Properties (`section-name`, `view-name`, `title`, `max-height`), signal/action `change-current-page`, stack/switcher/footer UI, pan gesture navigation, core algorithms `filter_groups()` and `reflow_groups()`.
- **Dependencies:** `GtkBox`, `GtkStack`, `GtkStackSwitcher`, `GtkShortcutsGroup`, `GtkGesturePan`, accessibility and key bindings.
- **Integration role:** Orchestrates group visibility and two-column page layout within `GtkShortcutsWindow`.
- **Risks:** Reflow is structurally complex (collect/reparent/rebuild pages), making maintenance/error diagnosis harder; hardcoded layout heuristics (`max_height`, balancing rule, pan threshold) may produce surprising pagination; deprecated in 4.18.
- **Study notes:** Builder integration only accepts `GtkShortcutsGroup` children; keybindings (`PgUp/PgDn` with/without Ctrl) and horizontal pan both drive page switching.

## `sources/desktop/gtk/gtk/deprecated/gtkshortcutssection.h`
- **Purpose:** Public API for `GtkShortcutsSection`.
- **Important symbols/config:** Type macros and `gtk_shortcuts_section_add_group()`.
- **Dependencies:** `GtkShortcutsGroup`.
- **Integration role:** External hook for assembling section content programmatically.
- **Risks:** Deprecated in 4.18, GTK 5 removal path implied by related widgets.
- **Study notes:** Most behavior is property/signal-driven from the `.c` implementation rather than exposed methods.

