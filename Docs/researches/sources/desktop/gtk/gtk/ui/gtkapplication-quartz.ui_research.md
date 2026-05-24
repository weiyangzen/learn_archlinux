# Research: sources/desktop/gtk/gtk/ui/gtkapplication-quartz.ui

Source group: `group-010622-14ec14dd01c0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gtk/gtk/ui/gtkaboutdialog.ui`
- **Purpose:** Template for `GtkAboutDialog`, with multi-page About/Credits/License/System presentation.
- **Important symbols/config:** `stack` + `stack_switcher`, labels (`name_label`, `version_label`, etc.), `license_view`/`system_view`, accessibility labels, page visibility defaults.
- **Dependencies:** GTK widgets (`GtkStack`, `GtkTextView`, `GtkScrolledWindow`, controllers), C handlers (`stack_visible_child_notify`, `emit_activate_link`, `text_view_*`).
- **Integration role:** Base UI skeleton that runtime code fills (app metadata, credits grid, license/system text) and controls page exposure.
- **Risks / study notes:** Many children default hidden; correctness depends on controller code toggling visibility and link/text event handlers for keyboard/mouse accessibility.

## `sources/desktop/gtk/gtk/ui/gtkappchooserdialog.ui`
- **Purpose:** Dialog wrapper (`GtkAppChooserDialog`) for selecting an application.
- **Important symbols/config:** `search_bar`/`search_entry`, action buttons (`cancel_button`, `ok_button`), external helper buttons (`show_more_button`, `software_button`), `GtkSizeGroup` for consistent button widths.
- **Dependencies:** `GtkDialog` internal children (`content_area`, `action_area`), callbacks `show_more_button_clicked_cb` and `software_button_clicked_cb`.
- **Integration role:** Hosts chooser content and standard responses (`cancel`, `ok`) while delegating “view all/find new apps” behavior to code.
- **Risks / study notes:** Search wiring is UI-only here; verify controller binds the search entry to actual filtering and handles software-center absence gracefully.

## `sources/desktop/gtk/gtk/ui/gtkappchooserwidget.ui`
- **Purpose:** Core app list widget with empty-state overlay.
- **Important symbols/config:** `program_list` (`GtkListView`) inside framed scroller, overlay `no_apps` with icon+message.
- **Dependencies:** Model/factory/selection are provided externally by class code.
- **Integration role:** Reusable app list surface used by app chooser dialogs/embedders.
- **Risks / study notes:** Empty-state visibility must be synchronized with model population; otherwise users can see stale “No applications found.”

## `sources/desktop/gtk/gtk/ui/gtkapplication-quartz.ui`
- **Purpose:** macOS/Quartz menu definitions for application/global menus.
- **Important symbols/config:** `app-menu` + `default-menu`, `gtk-macos-special` attributes (`replace-appname`, `services-submenu`, `window-submenu`, hide/show specials), action names (`app.about`, `text.undo`, etc.).
- **Dependencies:** GAction map in app/runtime; Quartz backend support for special attributes.
- **Integration role:** Supplies platform-native menu structure and command mapping.
- **Risks / study notes:** Missing actions will produce dead menu items; platform-conditional behavior should be tested only on macOS backend.

## `sources/desktop/gtk/gtk/ui/gtkassistant.ui`
- **Purpose:** Wizard-style `GtkAssistant` layout with sidebar, content stack, and navigation buttons.
- **Important symbols/config:** Buttons `back/forward/apply/last/cancel/close`, `content` stack, `button_size_group`, signal handlers `on_assistant_*`.
- **Dependencies:** Assistant controller logic decides page state, button visibility/sensitivity, and transitions.
- **Integration role:** Shared scaffold for multi-step flows.
- **Risks / study notes:** Many buttons initially hidden; state machine bugs can strand users without valid navigation path.

## `sources/desktop/gtk/gtk/ui/gtkcolorchooserdialog.ui`
- **Purpose:** Dialog wrapper for `GtkColorChooserWidget`.
- **Important symbols/config:** Embedded chooser (`id=chooser`), propagated signals (`notify::rgba`, `notify::show-editor`), `color-activated` shortcut behavior, action buttons Cancel/Select.
- **Dependencies:** `color_activated_cb`, `propagate_notify` handlers and dialog response mapping.
- **Integration role:** Standard modal shell for color picking in apps.
- **Risks / study notes:** Ensure property propagation avoids feedback loops and that activation semantics match expected “double-click/enter to accept.”

## `sources/desktop/gtk/gtk/ui/gtkcoloreditor.ui`
- **Purpose:** Full-feature color editor (`GtkColorEditor`) with HSV/A controls, text entry, swatch, picker, and channel popups.
- **Important symbols/config:** Adjustments (`h_adj/s_adj/v_adj/a_adj`) all signal `hsv_changed`; widgets `sv_plane`, `h_slider`, `a_slider`, `entry`; popup boxes `a_popup/h_popup/sv_popup`.
- **Dependencies:** Custom GTK widgets (`GtkColorScale`, `GtkColorPlane`, `GtkColorSwatch`), handlers (`pick_color`, `entry_*`, popup positioning/dismissal).
- **Integration role:** Primary editing engine behind color chooser experiences.
- **Risks / study notes:** High coupling between multiple inputs (entry/sliders/plane/popups); guard against recursive updates, precision drift, and focus/popup lifecycle issues.

## `sources/desktop/gtk/gtk/ui/gtkcombobox.ui`
- **Purpose:** Combo box shell with toggle button and popover-based tree menu.
- **Important symbols/config:** `button` toggled handler, `popup_widget` (`GtkTreePopover`) with menu show/hide/activate and key event controller.
- **Dependencies:** Cell area (`GtkCellAreaBox`) and menu/key handlers in class implementation.
- **Integration role:** Legacy model-backed selection control with custom rendering.
- **Risks / study notes:** Keyboard navigation correctness is central; verify key-press/release handling symmetry and popup visibility sync with button state.

## `sources/desktop/gtk/gtk/ui/gtkdialog.ui`
- **Purpose:** Base `GtkDialog` template with headerbar, content area, and action area containers.
- **Important symbols/config:** Internal IDs `content_area`, `action_box`, `action_area`; style classes `dialog-vbox`, `dialog-action-box`, `dialog-action-area`.
- **Dependencies:** Subclasses and builder templates rely on these internal-child names.
- **Integration role:** Foundation for many higher-level dialogs.
- **Risks / study notes:** Internal-child contract is API-like; renaming/breaking IDs would cascade across dialog subclasses.

## `sources/desktop/gtk/gtk/ui/gtkdropdown.ui`
- **Purpose:** Modern `GtkDropDown` with button display, optional search, and popover list.
- **Important symbols/config:** Accessibility states/relations (`has-popup`, `controls`, `expanded`), `button_stack` pages (`empty`/`item`), `popup_list`, search handlers (`search_changed`, `search_stop`).
- **Dependencies:** Model/factory for `GtkListItemWidget`, popover close callback, row activation callback.
- **Integration role:** Standard dropdown selection widget with filtering support.
- **Risks / study notes:** Accessibility state must track popover lifecycle; incorrect expanded/controls relations harm AT behavior.

## `sources/desktop/gtk/gtk/ui/gtkemojichooser.ui`
- **Purpose:** Full emoji picker popover with category sections, search, recent items, and empty-search view.
- **Important symbols/config:** Main `stack` (`list`/`empty`), category `FlowBox` ids (`people.box`, `flags.box`, etc.), toolbar category buttons, search handlers and long/right-click gesture handlers.
- **Dependencies:** Emoji dataset loading/population logic, callbacks (`emoji_activated`, `keynav_failed`, `pressed_cb`, `long_pressed_cb`).
- **Integration role:** Rich input component for emoji insertion workflows.
- **Risks / study notes:** Large widget tree and many repeated handlers; performance and keyboard navigation across many flow boxes need focused testing.

## `sources/desktop/gtk/gtk/ui/gtkemojicompletion.ui`
- **Purpose:** Lightweight popover for emoji autocomplete suggestions.
- **Important symbols/config:** `autohide=0`, `has-arrow=0`, `GtkListBox id=list`, `row_activated` handler.
- **Dependencies:** External completion engine supplies rows and triggers show/hide.
- **Integration role:** Inline text-entry helper distinct from full emoji chooser.
- **Risks / study notes:** Since autohide is off, controller must aggressively manage dismissal to avoid stale popovers.

## `sources/desktop/gtk/gtk/ui/gtkfilechooserdialog.ui`
- **Purpose:** Dialog shell around `GtkFileChooserWidget`.
- **Important symbols/config:** `default-width=600`, response signal `response_cb`, embedded internal `action_area`, size group `buttons`.
- **Dependencies:** File chooser widget internals and dialog response policy.
- **Integration role:** Standard modal file-open/save container.
- **Risks / study notes:** Action button management is delegated; verify external code populates actions consistently for different chooser modes.

## `sources/desktop/gtk/gtk/ui/gtkfilechooserwidget.ui`
- **Purpose:** Main file chooser UI: sidebar, path/search header modes, list/grid views, filters, create/rename popovers, other-locations view.
- **Important symbols/config:** Key IDs `places_sidebar`, `browse_header_stack` (`pathbar/location/search`), `browse_files_stack` (`list/other_locations/empty`), `filter_combo`, `new_folder_popover`, `rename_file_popover`, embedded `GtkBuilderListItemFactory` bytes for grid cell rendering.
- **Dependencies:** Many callbacks (`places_sidebar_*`, `search_entry_*`, `new_folder_*`, `rename_file_*`, `browse_files_view_*`), custom widgets (`GtkFileChooserCell`, `GtkFileThumbnail`, `GtkFileChooserErrorStack`).
- **Integration role:** Central reusable file browsing/selection engine used by file chooser dialogs.
- **Risks / study notes:** Very high state complexity (view mode, search mode, remote mode, empty state, popovers); regression-prone around async search, remote folders, and rename/create validation flows.

## `sources/desktop/gtk/gtk/ui/gtkfontchooserdialog.ui`
- **Purpose:** Dialog wrapper for font chooser.
- **Important symbols/config:** Embedded `fontchooser` widget, `font-activated` handler, action buttons and response mapping, key forwarding controller.
- **Dependencies:** `font_activated_cb`, `dialog_forward_key`, font chooser widget internals.
- **Integration role:** Modal selector surface for font picking.
- **Risks / study notes:** Key forwarding should not conflict with dialog accelerators; ensure Enter/ESC semantics remain intuitive.

## `sources/desktop/gtk/gtk/ui/gtkfontchooserwidget.ui`
- **Purpose:** Advanced font chooser with search/filtering, list selection, preview, size controls, and variable-font tweaks/features.
- **Important symbols/config:** Selection chain (`GtkSingleSelection` -> `GtkFilterListModel` -> `GtkEveryFilter` with `GtkStringFilter`/`GtkCustomFilter`/`GtkFontFilter`), dual pages (`list`, `tweaks`), shared size adjustments, embedded list-item factory bytes for font preview labels.
- **Dependencies:** Numerous closures/handlers (`get_font_name`, `get_font_attributes`, `selection_changed_cb`, `rows_changed_cb`, `size_change_cb`, `output_cb`, etc.), Pango attrs and font backend metadata.
- **Integration role:** Primary font selection + tweak component for dialogs and embedders.
- **Risks / study notes:** Incremental filtering and multiple bidirectional bindings can create latency or sync edge cases; test large font catalogs and variable-font axis population.

## `sources/desktop/gtk/gtk/ui/gtklockbutton.ui`
- **Purpose:** Lock/unlock action button with icon and stacked labels.
- **Important symbols/config:** `image`, `stack` containing `label_lock` and `label_unlock`, default-receiving behavior.
- **Dependencies:** Authorization/polkit state machine in code chooses icon/text and sensitivity.
- **Integration role:** Reusable permission-toggle affordance in settings/admin UIs.
- **Risks / study notes:** UI alone does not enforce policy; verify state reflects real authorization outcome and handles failure paths.

## `sources/desktop/gtk/gtk/ui/gtkmediacontrols.ui`
- **Purpose:** Media transport controls widget (play, seek, time display, volume).
- **Important symbols/config:** `time_adjustment` and `volume_adjustment` signals, `play_button`, `seek_scale`, `GtkVolumeButton`.
- **Dependencies:** `GtkMediaControls` runtime playback backend updates labels/ranges/states.
- **Integration role:** Embedded controls used by higher-level media widgets (e.g., `GtkVideo`).
- **Risks / study notes:** Bidirectional seek updates can jitter if backend emits position changes during user drag; check throttling/guard logic in handlers.

## `sources/desktop/gtk/gtk/ui/gtkmessagedialog.ui`
- **Purpose:** Message dialog structure with primary and optional secondary text.
- **Important symbols/config:** Non-resizable dialog, custom headerbar without title buttons, `label` and hidden `secondary_label`, spacing/margins for icon+text layout.
- **Dependencies:** Runtime code sets message type icon, primary/secondary text visibility and formatting.
- **Integration role:** Common alert/confirmation dialog base.
- **Risks / study notes:** Long text handling relies on wrapping/max-width only; ensure accessibility announcements and focus order remain clear.

## `sources/desktop/gtk/gtk/ui/gtkplacesview.ui`
- **Purpose:** “Other locations / connect to server” view with browse results, recent servers, and protocol-help popover.
- **Important symbols/config:** Popovers `server_adresses_popover` and `recent_servers_popover`, main `stack` (`browse`/`empty-search`), connect bar (`address_entry`, `connect_button`, `server_list_button`).
- **Dependencies:** Handlers for list activation, connect action, address validation/help, recent server row activation.
- **Integration role:** Network and non-local place discovery component used by file chooser flows.
- **Risks / study notes:** Address parsing/validation and async connection feedback are critical; typo in ID (`server_adresses_popover`) is likely intentional legacy and should not be blindly renamed.

## `sources/desktop/gtk/gtk/ui/gtkplacesviewrow.ui`
- **Purpose:** Row renderer for a place/server entry in `GtkPlacesView`.
- **Important symbols/config:** Icon/name/path/space labels, `mount_stack` switching between `eject_button` and `busy_spinner`.
- **Dependencies:** Row controller populates metadata and mount/unmount state.
- **Integration role:** Repeated list row component for places list and similar server entries.
- **Risks / study notes:** Tight width constraints + ellipsization can hide important path detail; ensure tooltips/accessible names include full content.

## `sources/desktop/gtk/gtk/ui/gtkscalebutton.ui`
- **Purpose:** Base scale popover button (icon toggle + +/- + vertical scale).
- **Important symbols/config:** Main `button` (`GtkToggleButton`), external popover `dock`, handlers `cb_popup_mapped`, `cb_button_clicked`, `cb_scale_value_changed`.
- **Dependencies:** Subclasses (e.g., `GtkVolumeButton`) and scale adjustment setup.
- **Integration role:** Generic reusable pattern for compact range controls.
- **Risks / study notes:** Popup-toggle sync and keyboard focus behavior are subtle; verify no stuck-open state when focus changes rapidly.

## `sources/desktop/gtk/gtk/ui/gtksidebarrow.ui`
- **Purpose:** Sidebar row widget with icons/label and optional eject/spinner controls.
- **Important symbols/config:** `revealer` with `notify::child-revealed`, `start_icon_widget`, `label_widget`, `end_icon_widget`, `eject_button`, `busy_spinner`.
- **Dependencies:** Sidebar model/controller toggles reveal and busy/eject states.
- **Integration role:** Shared row primitive for `GtkPlacesSidebar`-like navigation lists.
- **Risks / study notes:** Concurrent use of eject button and row activation can create event conflicts; ensure input handling disambiguates row vs button click.

## `sources/desktop/gtk/gtk/ui/gtkstatusbar.ui`
- **Purpose:** Minimal status bar container with single-line message label.
- **Important symbols/config:** `message_area`, `label` with ellipsize + single-line mode.
- **Dependencies:** Message stack/push-pop API in statusbar class code.
- **Integration role:** Legacy status feedback surface for app windows.
- **Risks / study notes:** Single-line truncation can obscure critical diagnostics; verify tooltip/full-text strategies where needed.

## `sources/desktop/gtk/gtk/ui/gtktooltipwindow.ui`
- **Purpose:** Tooltip content widget supporting optional image + wrapped text.
- **Important symbols/config:** Background style class, `image` default icon placeholder, `label` with wrapping and width cap.
- **Dependencies:** Tooltip manager code sets icon/markup/text visibility.
- **Integration role:** Internal tooltip presentation primitive.
- **Risks / study notes:** Placeholder icon must be replaced/hidden correctly; otherwise users may see `image-missing` artifact.

## `sources/desktop/gtk/gtk/ui/gtkvideo.ui`
- **Purpose:** Video widget composition with picture surface, overlay play icon, and revealable media controls.
- **Important symbols/config:** `GtkGraphicsOffload` wrapper (`black-background`, offload setting), `overlay_icon` click handler, `controls_revealer` with `GtkMediaControls`, motion/touch gesture handlers.
- **Dependencies:** Playback backend, `GtkMediaControls`, handlers (`overlay_clicked_cb`, `gtk_video_motion`, `gtk_video_pressed`).
- **Integration role:** High-level video playback UI combining rendering and transport controls.
- **Risks / study notes:** Overlay visibility/input arbitration (play icon vs controls vs gesture) is easy to regress across pointer/touch devices.

## `sources/desktop/gtk/gtk/ui/gtkvolumebutton.ui`
- **Purpose:** `GtkScaleButton` specialization for audio volume.
- **Important symbols/config:** Internal `GtkAdjustment` range 0..1 with fine increments, icon set order (muted/high/low/medium), handlers `cb_query_tooltip` and `cb_value_changed`.
- **Dependencies:** Inherits behavior and internal children from `GtkScaleButton`.
- **Integration role:** Standard volume control used directly and inside `GtkMediaControls`.
- **Risks / study notes:** Icon-order mapping must match class logic thresholds; mismatches produce incorrect loudness glyphs/tooltips.

