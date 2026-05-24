# Research: sources/desktop/kwin/src/kcms/desktop/ui/main.qml

Source group: `group-011266-ed7f2a9e571e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/src/kcms/desktop/ui/main.qml`

### Purpose
UI definition for KWin’s Virtual Desktops KCM page. It provides desktop grid management (rows, add/remove/rename desktops), status/error messaging, and related behavior settings (navigation wrapping, per-output desktops, switch animation, OSD behavior).

### Important Symbols / Configuration
- `KCM.ScrollViewKCM { id: root }`: root config module view with implicit size and action bar.
- Top `actions`:
  - Rows editor (`QQC2.SpinBox`) bound to `kcm.desktopsModel.rows`.
  - “Add Desktop” action calling `kcm.desktopsModel.createDesktop()`.
- `desktopsListItemComponent` (`QQC2.ItemDelegate`):
  - F2 rename shortcut (`Keys.onPressed` + `renameAction`).
  - Rename flow (`renameLayout`, `renameField`, apply/cancel buttons).
  - Remove action guarded by `!model.IsMissing`, not last desktop, and not during rename.
- `header` messages (`Kirigami.InlineMessage`):
  - Error from `kcm.desktopsModel.error`.
  - External-modification warning via `kcm.desktopsModel.serverModified`.
- `view: ListView`:
  - Uses `kcm.desktopsModel` only when `ready`.
  - Groups by `section.property: "DesktopRow"` with “Row %1” headers.
- Footer settings form:
  - `rollOverDesktops`, `perOutputVirtualDesktops`.
  - Animation toggle/index/config/about via `kcm.animationsModel`.
  - OSD enable + duration (`popupHideDelay`) + layout indicators (`textOnly` inverse mapping).
- State/change tracking:
  - `KCM.SettingStateBinding` for config-backed settings.
  - `KCM.SettingHighlighter` for non-default highlighting.

### Dependencies
- QML modules: `QtQuick`, `QtQuick.Controls`, `QtQuick.Layouts`.
- KDE modules: `org.kde.kcmutils` (KCM helpers/state bindings), `org.kde.kirigami` (layout/actions/messages).
- Backend context object `kcm` exposing:
  - `desktopsModel`
  - `virtualDesktopsSettings`
  - `animationsModel`
  - methods like `configureAnimation()`, `showAboutAnimation()`.

### Integration Role
Acts as the presentation layer for desktop KCM backend models/settings. User interactions mutate backend objects directly through bindings and handlers; KCM helper components surface modified/default/immutable state consistently with KDE settings UX.

### Risks / Edge Cases
- Rename apply uses `Qt.callLater(...)`; async timing may hide immediate backend validation failures.
- `textOnly` is inverted in UI (`checked: !textOnly`), which is easy to misread during maintenance.
- Row/value syncing relies on `Connections` (`onReadyChanged`, `onRowsChanged`); model signal contract is critical.
- OSD duration remains editable in UI regardless of enable checkbox unless constrained externally; logical applicability handled via `extraEnabledConditions`.

### Study Notes
- Good reference for KDE KCM patterns: `SettingStateBinding`, immutability checks, and default highlighting.
- Demonstrates mixed direct binding and explicit event handlers for model writes (`onToggled`, `onValueModified`, `onActivated`).
- Sectioned `ListView` with `reuseItems: true` indicates attention to large-list rendering behavior.

