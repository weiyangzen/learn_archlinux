# Research: sources/desktop/gtk/gtk/gtkfilechooserwidgetprivate.h

Source group: `group-010526-4fba45e4b521`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gtk/gtkfilechooserwidget.c`

- **Purpose:** Full implementation of `GtkFileChooserWidget` (deprecated since GTK 4.10), an embeddable file chooser UI implementing `GtkFileChooserIface` for open/save/select-folder workflows.
- **Core state model:** `GtkFileChooserWidget` struct coordinates UI widgets, models, async cancellables, operation/view/location modes, selection behavior, sorting/filtering state, and persisted settings.
- **Important symbols/configuration:**  
  `LoadState`, `ReloadState`, `LocationMode`, `OperationMode`, `ViewType`, `TypeFormat`, `ClockFormat`; properties `search-mode`, `subtitle`, `show-time`; constants `MODEL_ATTRIBUTES`, `MAX_LOADING_TIME`, `LOCATION_CHANGED_TIMEOUT`, `DEFAULT_RECENT_FILES_LIMIT`; action table `entries[]` (`visit`, `open`, `rename`, `delete`, `trash`, `toggle-*`, `toggle-view`); keybinding signals (`location-popup`, `search-shortcut`, `show-hidden`, etc.).
- **Key subsystems:**  
  Async folder validation/loading (`gtk_file_chooser_widget_update_current_folder` + `update_current_folder_get_info_cb`), browse/search/recent mode switching (`operation_mode_set*`), list/grid switching (`set_view_type`), save-entry validation (`check_save_entry`, `check_valid_child_name`), context popover actions, and response gating (`gtk_file_chooser_widget_should_respond`).
- **Dependencies:** Heavy GTK/GIO stack (`GtkColumnView`, `GtkFilterListModel`, `GtkSortListModel`, `GtkPlacesSidebar`, `GtkSearchEngine`, `GtkRecentManager`, `GFile` async APIs, `GSettings`), plus internal GTK private helpers (`_gtk_file_system_model_*`, `_gtk_path_bar_*`, `_gtk_search_engine_*`, bookmarks manager, chooser entry/error stack).
- **Integration role:** Serves as the behavioral engine behind file chooser dialogs/widgets; bridges template UI (`gtkfilechooserwidget.ui`), keyboard shortcuts, sidebar/pathbar/search UX, model pipelines, and dialog accept/overwrite semantics.
- **Risks/edge cases:**  
  Many async cancellation paths (`GCancellable` fields) and mode transitions can race if lifecycle handling regresses; selection/entry focus logic is complex and action-dependent; save/open/respond logic is subtle (especially overwrite confirmation and folder-vs-file switching); known perf note in `show_and_select_files` (“accidentally quadratic”); correctness depends on private model attributes like `"filechooser::visible"` and `"filechooser::selectable"`.
- **Study notes:**  
  Read in this order for comprehension: `init/class_init` → `operation_mode_set*` → folder loading (`set_list_model`, load callbacks) → selection/entry synchronization (`update_chooser_entry`, `gtk_file_chooser_widget_get_files`) → response decision flow (`gtk_file_chooser_widget_should_respond`) → sorting setup (`setup_sorting`) → search/recent paths.

## `sources/desktop/gtk/gtk/gtkfilechooserwidgetprivate.h`

- **Purpose:** Private API surface for internal consumers of `GtkFileChooserWidget`.
- **Important symbols:**  
  `gtk_file_chooser_widget_set_save_entry`, `gtk_file_chooser_widget_should_respond`, `gtk_file_chooser_widget_initial_focus`, `gtk_file_chooser_widget_get_selected_files`, `gtk_file_chooser_widget_get_selection_model`.
- **Dependencies:** Includes deprecated public chooser widget header plus `gtkselectionmodel.h`; uses GLib/GTK types (`GtkWidget`, `GSList`, `GtkSelectionModel`).
- **Integration role:** Exposes control hooks used by higher-level dialog/container code to wire external save entries, query accept readiness, set initial focus policy, and inspect current selection model/files.
- **Risks:** Private header couples external internal users to widget internals and deprecated type; API changes here can break internal call sites even without public ABI impact.
- **Study notes:** Treat as contract summary for cross-file integration; actual behavior is defined in `gtkfilechooserwidget.c`, especially `should_respond` and save-entry handoff logic.

