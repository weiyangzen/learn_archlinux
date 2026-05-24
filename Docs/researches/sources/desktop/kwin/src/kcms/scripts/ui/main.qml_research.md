# Research: sources/desktop/kwin/src/kcms/scripts/ui/main.qml

Source group: `group-011274-7e7c51e72a5c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/src/kcms/scripts/ui/main.qml`

### Purpose
QML UI for the KWin Scripts KCM page. It provides:
- Script management actions (install from file, download via GHNS).
- Feedback messaging (error/info).
- Search/filtering over scripts.
- Per-script configuration and delete/undo-delete toggling through a plugin list delegate.

### Important symbols / configuration
- `KCMUtils.ScrollViewKCM`: Root KCM container with implicit sizing via `Kirigami.Units`.
- `actions`:
  - `Kirigami.Action` `"Install from File…"` → `kcm.importScript()`.
  - `NewStuff.Action` `"Get New…"`:
    - gated by `KAuthorized.authorize(KAuthorized.GHNS)`.
    - uses `configFile: "kwinscripts.knsrc"`.
    - reacts to `onEntryEvent` and calls `kcm.onGHNSEntriesChanged()` on `StatusChangedEvent`.
- `header`:
  - `Kirigami.InlineMessage` bound to `kcm.errorMessage || kcm.infoMessage`.
  - `Kirigami.SearchField` (`id: searchField`) used for filtering.
- `view: KCMUtils.PluginSelector`:
  - `sourceModel: kcm.model`.
  - `query: searchField.text`.
  - `delegate: KCMUtils.PluginDelegate`:
    - `onConfigTriggered: kcm.configure(model.config)`.
    - `additionalActions`: delete/undo-delete action:
      - enabled by `kcm.canDeleteEntry(model.metaData)`.
      - icon switches on presence in `kcm.pendingDeletions`.
      - `onTriggered: kcm.togglePendingDeletion(model.metaData)`.

### Dependencies
- Qt modules: `QtQuick`, `QtQuick.Layouts`.
- KDE modules: `org.kde.config`, `org.kde.kirigami`, `org.kde.newstuff`, `org.kde.kcmutils`.
- Strong runtime dependency on injected `kcm` backend object providing model/data/actions:
  - `model`, `errorMessage`, `infoMessage`, `importScript()`, `configure()`,
  - `onGHNSEntriesChanged()`, `canDeleteEntry()`, `pendingDeletions`, `togglePendingDeletion()`.

### Integration role
Acts as the presentation layer for KWin script management KCM:
- Bridges user actions to backend operations (`kcm.*` slots/methods).
- Integrates KDE Store (GHNS) flow and refresh hook after entry status changes.
- Uses generic `PluginSelector/PluginDelegate` KCM infrastructure for plugin listing and configuration UX.

### Risks / edge cases
- Delete action tooltip text is always `"Delete…"` even when icon indicates undo; could be ambiguous UX.
- `pendingDeletions.indexOf(model.metaData)` assumes stable object identity/equality semantics for metadata entries.
- GHNS refresh only on `StatusChangedEvent`; other relevant event types may be ignored.
- Visibility of inline message depends on truthiness of strings; empty/whitespace behavior depends on backend values.

### Study notes
- Trace backend implementation of the `kcm` object to confirm data contract and lifecycle.
- Verify how `PluginSelector` query matching works (fields searched, case sensitivity).
- Check whether delete toggles are committed immediately or deferred until Apply in the KCM framework.


