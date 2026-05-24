# Research: sources/desktop/gnome-shell/subprojects/extensions-app/data/ui/extensions-window.ui

Source group: `group-010329-2dd748e321a8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/gnome-shell/subprojects/extensions-app/data/ui/extension-row.ui`

- **Purpose**: Defines one `ExtensionRow` UI template (inherits `AdwActionRow`) for displaying and controlling a single extension entry.
- **Important symbols/config**:
  - `activatable-widget="switch"` makes row activation target the enable switch.
  - Row `title` bound to `Extension.name` via `ExtensionRow.extension`.
  - Status suffix buttons:
    - `errorButton` visible from `Extension.has-error`, popover label bound to `Extension.error`.
    - `updatesButton` visible from `Extension.has-update`, popover explains update-on-next-login behavior.
  - `switch`:
    - `active` bound to `Extension.enabled`.
    - `sensitive` bound to `Extension.can-change`.
  - Details popover (`detailsPopover`) includes:
    - title bound from row title,
    - `descriptionLabel` bound to `Extension.description`,
    - `versionLabel` visibility bound to `Extension.has-version` (text appears to be filled elsewhere),
    - action buttons with action names: `row.show-url`, `row.show-prefs`, `row.uninstall`.
  - Accessibility hack repeated: labels become `selectable` when popover visibility changes (invert binding) to force screen-reader announcement.
- **Dependencies**: GTK4 widgets (`GtkMenuButton`, `GtkPopover`, `GtkSwitch`, `GtkLabel`, `GtkButton`), libadwaita (`AdwActionRow`, `AdwClamp`), and a GObject type `Extension` exposing bound properties.
- **Integration role**: Row-level building block used by extension list groups; relies on controller code to set `ExtensionRow.extension`, provide action handlers, and populate non-bound fields like version text.
- **Risks**:
  - Many bindings assume `Extension` properties exist and notify correctly; missing properties break UI behavior.
  - `visible <- sensitive` pattern on action buttons can hide actions unexpectedly if sensitivity logic is too strict.
  - Accessibility workaround is non-obvious and fragile if popover/label behavior changes.
- **Study notes**: Cross-check class implementation for `ExtensionRow` template children, action installation (`row.*`), and where `versionLabel` text is assigned.

## `sources/desktop/gnome-shell/subprojects/extensions-app/data/ui/extensions-window.ui`

- **Purpose**: Main `ExtensionsWindow` layout and data-model wiring for menu, search, grouped lists, and empty/error states.
- **Important symbols/config**:
  - Menu model `primary-menu` actions: `app.shortcuts`, `win.show-about`.
  - Data pipeline:
    - `sortModel` (`GtkSortListModel`) sorted by `Extension.name`.
    - `searchFilter` (`GtkStringFilter`) on `Extension.name`, case-insensitive substring matching.
    - `userListModel` / `systemListModel` split by `Extension.is-user` (`GtkBoolFilter`, invert for system).
    - `searchListModel` applies `searchFilter`.
  - Header/search controls:
    - `searchButton` with shortcuts `<Control>f` and `<Control>s` (global scope) to activate toggle.
    - `searchBar.search-mode-enabled` bidirectionally bound to `searchButton.active`.
  - Main content `GtkStack` pages: `main`, `search`, `noresults`, `placeholder`, `noshell`.
  - Global extensions toggle: `enabledSwitch` action `win.user-extensions-enabled`.
  - Banner action for pending updates: `updatesBanner` button triggers `win.logout`.
  - Group visibility bound to list model `n-items` (`userGroup`, `systemGroup`).
- **Dependencies**: GTK4 model/filter/sorter/stack/search widgets; libadwaita window/page/group/status components; `Extension` property expressions; action map on app/window (`app.*`, `win.*`).
- **Integration role**: Orchestrates top-level state transitions and collection views; backend/controller code must provide list model items, bind `sortModel.model`, populate groups with row widgets, and switch `mainStack` pages.
- **Risks**:
  - Keyboard shortcut overlap (`Ctrl+S` used for search toggle) may conflict with platform/app expectations.
  - Visibility bound directly to numeric `n-items`; behavior depends on GTK binding coercion semantics.
  - Multiple stack states require consistent controller logic; stale state could show wrong status page.
- **Study notes**: Verify where `sortModel` base model is assigned, where `searchEntry` text connects to `searchFilter`, and how `mainStack` page selection is computed.

## `sources/desktop/gnome-shell/subprojects/extensions-app/data/ui/shortcuts-dialog.ui`

- **Purpose**: Declares the app shortcuts help dialog (`AdwShortcutsDialog`).
- **Important symbols/config**:
  - One `AdwShortcutsSection` titled “General”.
  - Items:
    - “Open Menu” -> accelerator `F10`.
    - “Toggle Search” -> accelerator `<Control>s`.
    - “Show Shortcuts” -> action `app.shortcuts`.
    - “Quit” -> action `app.quit`.
- **Dependencies**: libadwaita shortcuts dialog widgets and app actions for action-based items.
- **Integration role**: Reference UI for discoverability; depends on app wiring of actions and shortcut controllers in main window.
- **Risks**:
  - Shortcut documentation can drift from real bindings if controllers/actions change.
  - Mixed direct accelerators and action-based entries require both paths to stay synchronized.
- **Study notes**: Validate actual shortcut registration in app/window code to ensure this dialog remains accurate.

