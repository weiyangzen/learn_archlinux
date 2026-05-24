# Research: sources/desktop/gtk/examples/bp/gtk/help-overlay.ui

Source group: `group-010448-323828c3617e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/gtk/examples/bp/gtk/help-overlay.ui`

**Purpose**
Defines a `GtkShortcutsWindow` (`id="help_overlay"`) for Bloatpad’s keyboard-shortcut help dialog, organized into user-facing shortcut groups.

**Important symbols / configuration**
- Root object: `GtkShortcutsWindow` with `modal=1` (blocks interaction with parent while open).
- One `GtkShortcutsSection`:
  - `section-name="shortcuts"` (named section for lookup/routing in GTK shortcut UI).
  - `max-height=12` (layout constraint for visible rows before scrolling/paging behavior).
- Two `GtkShortcutsGroup`s:
  - **General**: `app.new`, `app.quit`, `win.fullscreen`, `win.show-help-overlay`.
  - **Text**: `win.copy`, `win.paste`, `win.justify::left|center|right`.
- Titles use `translatable="yes"` for i18n.

**Dependencies**
- GTK UI template/builder loader for `.ui` XML.
- Runtime `GAction` registrations matching action names:
  - Application scope: `app.*`
  - Window scope: `win.*`
  - Stateful/targeted action form: `win.justify::...` (string target variants).

**Integration role**
- Paired with menu/action system so users can discover shortcuts advertised by the same action identifiers.
- Likely invoked via `win.show-help-overlay` from menus or accelerators.

**Risks**
- Any missing action ID causes stale or nonfunctional shortcut entries.
- `win.justify::...` entries depend on correct action parameter typing/targets; mismatches silently break behavior.
- Hardcoded `max-height` may affect usability on small or high-DPI displays.

**Study notes**
- Verify where `help_overlay` is loaded and bound to a window.
- Trace all listed action names to confirm registration + accelerator mapping consistency.
- Check translation domain/context for shortcut titles.


### FILE: `sources/desktop/gtk/examples/bp/gtk/menus.ui`

**Purpose**
Declares app menu and menubar structure (Edit/View/Icons/Time), mapping visible menu items to `GAction` names and GTK visibility rules.

**Important symbols / configuration**
- Menu IDs:
  - `app-menu` (app/global menu entries).
  - `menubar` (window menubar).
  - Placeholder submenus: `icon-menu`, `time-menu`.
- Key action bindings:
  - App-level: `app.new`, `app.about`, `app.quit`, `app.edit-accels`, `app.time-active`.
  - Window-level: `win.copy`, `win.paste`, `win.clear`, `win.show-help-overlay`, `win.fullscreen`, `win.busy`.
- Platform/availability controls via `hidden-when`:
  - `macos-menubar` for About/Quit in app-menu.
  - `action-missing` and `action-disabled` examples around `win.clear` and `win.spell-check`.
- `submenu-action="app.time-active"` on `time-menu` indicates submenu activation/state tied to an action.
- Labels frequently marked `translatable="yes"`.

**Dependencies**
- GTK `GMenuModel` parsing from XML.
- Registered `GAction`s with correct scope (`app` vs `win`), enabled-state handling, and optional state.
- Platform integration for `macos-menubar` behavior.

**Integration role**
- Central command surface wiring UI menu entries to action system.
- Demonstrates dynamic menu visibility based on action existence/enabled state.
- Connects to shortcut overlay through `win.show-help-overlay` and to accelerator editing via `app.edit-accels`.

**Risks**
- Mismatched action scope/name leads to inert or hidden entries.
- `hidden-when` behavior can make commands disappear unexpectedly if action lifecycle is inconsistent.
- `time-menu`/`icon-menu` appear to rely on runtime population; if not populated, user sees empty submenus.

**Study notes**
- Cross-check each referenced action implementation and enable/disable logic.
- Confirm runtime code that populates `icon-menu` and `time-menu`.
- Validate macOS behavior parity and fallback UX when items are hidden.

