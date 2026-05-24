# Research: sources/desktop/gtk/gtk/deprecated/gtkcomboboxprivate.h

Source group: `group-010574-ff534430db32`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/gtk/gtk/deprecated/gtkcombobox.c`
- **Purpose:** Full deprecated `GtkComboBox` implementation (`Deprecated: 4.10`, replacement `GtkDropDown`), including widget lifecycle, model binding, popup behavior, entry mode, keyboard/mouse navigation, and builder/cell-editable integration.
- **Important symbols/config:** `GtkComboBoxPrivate` state (model, active row reference, popup widget, entry/text/id columns, flags); signals `activate/changed/move-active/popup/popdown/format-entry-text`; properties like `model`, `active`, `has-entry`, `entry-text-column`, `id-column`, `active-id`, `popup-fixed-width`, `button-sensitivity`, `child`.
- **Dependencies:** Heavy GTK internals (`GtkTreePopover`, `GtkCellArea`, `GtkCellView`, event controllers, buildable/cell-layout/cell-editable interfaces) plus tree model APIs (`GtkTreeModel`, `GtkTreeRowReference`).
- **Integration role:** Core legacy combo widget used by higher-level wrappers (notably `GtkComboBoxText`), supports both cell-view display and embedded-entry mode, integrates with `.ui` template resource (`gtkcombobox.ui`) and CSS/accessibility roles.
- **Risks/edge cases:** Selection/index semantics are root-level-index based for non-flat trees; many operations are linear scans (`tree_next/prev/first/last`, `set_active_id`); runtime type assumptions for `id_column`/`text_column`; subtle signal blocking/unblocking around entry sync; popup width behavior partially legacy/commented code path.
- **Study notes:** Focus on `gtk_combo_box_set_model`, `gtk_combo_box_set_active_internal`, row-change callbacks, and `has-entry` paths (`entry_contents_changed`, `entry_active_changed`, `format_entry_text`) to understand state synchronization.

## FILE: `sources/desktop/gtk/gtk/deprecated/gtkcombobox.h`
- **Purpose:** Public deprecated API/type declaration for `GtkComboBox`.
- **Important symbols/config:** Type macros, `GtkComboBoxClass` vfuncs/signals (`changed`, `format_entry_text`, `activate`), full constructor/selection/model/popup/ID/child APIs.
- **Dependencies:** `GtkWidget`, deprecated tree model/view headers.
- **Integration role:** ABI-facing contract consumed by apps and by `GtkComboBoxText`.
- **Risks/edge cases:** Entire surface is deprecated (`GDK_DEPRECATED_IN_4_10_FOR(GtkDropDown)`), so legacy-only use; include guard enforces inclusion via `<gtk/gtk.h>`.

## FILE: `sources/desktop/gtk/gtk/deprecated/gtkcomboboxprivate.h`
- **Purpose:** Internal-only helper declaration.
- **Important symbols/config:** `gtk_combo_box_get_popup(GtkComboBox*)`.
- **Dependencies:** Includes public `gtkcombobox.h`.
- **Integration role:** Lets internal GTK code access combo popup widget without exposing it publicly.
- **Risks/edge cases:** Private API; external consumers should not depend on it.
- **Study notes:** Use when tracing popup ownership/behavior across internal modules.

## FILE: `sources/desktop/gtk/gtk/deprecated/gtkcomboboxtext.c`
- **Purpose:** Deprecated `GtkComboBoxText` implementation, a text-focused wrapper over `GtkComboBox`.
- **Important symbols/config:** Initializes `GtkListStore` with two `G_TYPE_STRING` columns (text/id); sets text column `0`, id column `1`; optional entry mode; convenience mutators (`append/prepend/insert/remove/remove_all`) and getter `get_active_text`.
- **Dependencies:** `GtkComboBox`, `GtkCellLayout`, `GtkCellRendererText`, `GtkBuilder` parser internals, `GtkListStore`.
- **Integration role:** Simplifies common string-list usage while reusing combo-box core behavior and ID selection APIs.
- **Risks/edge cases:** Assumes model remains `GtkListStore` with expected column types; docs explicitly warn against replacing model or repacking cells; buildable `<items>` parser relies on correct XML/tag nesting.
- **Study notes:** Review custom buildable parser (`<items>/<item>`, translation context/id handling) plus `gtk_combo_box_text_insert` validations for invariants.

## FILE: `sources/desktop/gtk/gtk/deprecated/gtkcomboboxtext.h`
- **Purpose:** Public deprecated API/type declaration for `GtkComboBoxText`.
- **Important symbols/config:** Constructors, text-only and id-capable insertion APIs, removal APIs, `get_active_text`.
- **Dependencies:** Publicly depends on deprecated `gtkcombobox.h`.
- **Integration role:** Consumer-facing convenience layer for string combos.
- **Risks/edge cases:** Deprecated in favor of `GtkDropDown` + `GtkStringList`; legacy compatibility surface only.

## FILE: `sources/desktop/gtk/gtk/deprecated/gtkdialog.c`
- **Purpose:** Deprecated `GtkDialog` implementation (`GtkWindow` subclass) managing content/action areas, response dispatch, headerbar-vs-action-area policy, and GtkBuilder custom tags.
- **Important symbols/config:** `GtkDialogPrivate` (`headerbar`, `action_area`, `content_area`, `size_group`, `use_header_bar` tri-state); `ResponseData` linked list mapping widgets to response IDs; signals `response`, `close`; construct-only property `use-header-bar`.
- **Dependencies:** Window, headerbar, box/button/label, settings, builder internals, size groups, template resource `gtkdialog.ui`.
- **Integration role:** Legacy dialog orchestration layer with convenience constructors/button APIs and builder integration (`<child type="action">`, `<action-widgets>` metadata parsing).
- **Risks/edge cases:** Response mapping is dynamic/object-data-based and easy to desync if widgets are moved/reparented incorrectly; focus heuristic in `map` is nontrivial; close/delete behavior differs from destroy semantics; non-activatable action widgets only warn.
- **Study notes:** Key paths are `gtk_dialog_constructed` (headerbar migration), `add_response_data`/`get_response_data`, and builder custom parsing/finishing for action-widget response wiring.

## FILE: `sources/desktop/gtk/gtk/deprecated/gtkdialog.h`
- **Purpose:** Public deprecated declarations for `GtkDialog`, `GtkDialogFlags`, `GtkResponseType`.
- **Important symbols/config:** Class signals (`response`, `close`), constructors, action widget APIs, response helpers, content/header bar accessors.
- **Dependencies:** `GtkWindow`.
- **Integration role:** Public ABI contract for legacy dialog workflows.
- **Risks/edge cases:** API deprecated in 4.10 (use `GtkWindow`); enums marked deprecated in 4.20 with no replacement, so codebases may need staged migration strategy.

## FILE: `sources/desktop/gtk/gtk/deprecated/gtkdialogprivate.h`
- **Purpose:** Internal dialog helpers.
- **Important symbols/config:** `gtk_dialog_set_use_header_bar_from_setting`, `gtk_dialog_get_action_area`.
- **Dependencies:** `gtkdialog.h`.
- **Integration role:** Supports builtin dialog subclasses and internal layout wiring.
- **Risks/edge cases:** Private API boundary; not stable for external use.
- **Study notes:** Useful when tracing how platform setting `gtk-dialogs-use-header` is applied before construction finalization.

## FILE: `sources/desktop/gtk/gtk/deprecated/gtkentrycompletion.c`
- **Purpose:** Deprecated `GtkEntryCompletion` implementation for entry autocompletion, combining filter-model matching, popup suggestions, inline prefix completion, and keyboard navigation.
- **Important symbols/config:** Signals `insert-prefix`, `match-selected`, `cursor-on-match`, `no-matches`; properties `model`, `minimum-key-length`, `text-column`, `inline/popup` toggles, `cell-area`; constants `COMPLETION_TIMEOUT=100`, `PAGE_STEP=14`.
- **Dependencies:** `GtkEntry` internals (`GtkText` access), `GtkTreeModelFilter`, `GtkTreeView`/selection/column, `GtkPopover`, event controllers (`key`, `focus`, `click`), cell layout internals.
- **Integration role:** Attached to `GtkEntry` via internal connect/disconnect helpers; maintains popup as child of entry, refilters model on text changes, and emits signals so apps can override insertion/selection behavior.
- **Risks/edge cases:** Frequent UTF-8 normalize/casefold and full refilter per cycle can be expensive on large models; complex timeout/idle/signal-blocking logic raises reentrancy/state-ordering risk; requires valid `text_column` for default matching/insert behavior; heavy reliance on deprecated treeview pipeline.
- **Study notes:** Follow flow `changed -> timeout -> complete/refilter -> popup show/hide`, then key handling (`Up/Down/Page*/Enter/Escape`) and child-iter conversion (`GtkTreeModelFilter`) for correct model semantics.

