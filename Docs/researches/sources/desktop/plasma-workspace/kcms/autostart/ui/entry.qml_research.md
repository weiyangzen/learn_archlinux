# Research: sources/desktop/plasma-workspace/kcms/autostart/ui/entry.qml

Source group: `group-012545-71a1ba60bbbd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-workspace/kcms/autostart/ui/entry.qml`
- **Purpose**
  - Detail page (`KCM.SimpleKCM`) for one autostart-backed `Unit` (systemd unit), showing status metadata and recent logs, with start/stop control.
- **Important symbols / configuration**
  - `property Unit unit`: injected model object driving all fields/actions.
  - `actions: QQC2.Action`: toggles between **Start/Stop** based on `unit.activeState`; calls `unit.start()` / `unit.stop()`.
  - `onBackRequested: kcm.pop()`: integrates with KCM page stack.
  - `Kirigami.InlineMessage` + `Connections.onJournalError(message)`: surfaces log/journal loading errors; sets `journalError` guard.
  - Form fields: `unit.description`, `unit.activeStateValue`, `unit.timeActivated`.
  - Log body label: `textFormat: Text.StyledText`; shows `unit.logs` after theme-color token replacement.
  - Fallback UI: `Kirigami.PlaceholderMessage` when `unit.logs == ''`, with refresh action `unit.reloadLogs()`.
  - Auto-refresh: repeating `Timer` (`Kirigami.Units.humanMoment`) reloads logs unless `journalError` is true.
- **Dependencies**
  - Qt Quick/Controls/Layouts, KDE `KCM`, `Kirigami`, and module `org.kde.plasma.kcm.autostart` (for `Unit` type).
- **Integration role**
  - Pushed from the main list view when an entry has a valid systemd unit; acts as per-entry diagnostics/control surface.
- **Risks / edge cases**
  - `StyledText` rendering from log content can be fragile if unexpected markup appears.
  - `journalError` suppresses periodic reload indefinitely until page state changes; recovery relies on manual refresh.
  - Assumes `unit` is non-null and populated before bindings/actions evaluate.
- **Study notes**
  - Check where `Unit.logs` format is produced (HTML/styled fragments) and whether sanitization/escaping is guaranteed.
  - Verify behavior when unit transitions state while page is open (binding updates vs stale UI).

### `sources/desktop/plasma-workspace/kcms/autostart/ui/main.qml`
- **Purpose**
  - Primary autostart KCM page (`KCM.ScrollViewKCM`) listing user autostart items, grouped by source, with add/edit/remove flows.
- **Important symbols / configuration**
  - `model: kcm.model` in `ListView`; delegates consume roles like `name`, `iconName`, `source`, `systemdUnit`, `targetFileDirPath`, `index`.
  - Header `InlineMessage` listens to model signals:
    - `onError(message)` for generic errors.
    - `onNonExecutableScript(fileName, kind)` exposes warning + `"Make Executable"` action calling `kcm.model.makeFileExecutable(...)`.
  - Top action menu `"Add New"`:
    - Application: `kcm.model.showApplicationDialog(root)`.
    - Login/Logout scripts: activates lazy `FileDialog` loaders.
  - Delegate click behavior:
    - If `noUnit` (non-systemd contexts), no detail navigation.
    - If valid unit exists, navigates via `kcm.push("entry.qml", {"unit": unit})`.
    - If unit invalid, warns “not autostarted yet.”
  - Row controls:
    - Status label with failed-state color (`negativeTextColor`).
    - Edit button for `XdgAutoStart`/`XdgScripts` only (`editApplication`).
    - Remove button (`removeEntry`).
  - Section headers map `AutostartModel.*` enum to UI groups: Applications/Login Scripts/Pre-startup Scripts/Logout Scripts.
  - Empty state placeholder and two file picker dialogs feeding `addScript(...)`.
- **Dependencies**
  - QtCore/Quick/Controls/Layouts/Dialogs; KDE `KCM`, `Kirigami`; `org.kde.plasma.kcm.autostart` (`AutostartModel`, `Unit`, model API).
- **Integration role**
  - Root orchestration UI for autostart management; bridges user actions to backend model methods and launches `entry.qml` for per-unit details.
- **Risks / edge cases**
  - `noUnit` logic mixes systemd boot mode and source types; subtle condition errors could block expected navigation.
  - Error banner state (`actions`, `text`, `type`) is reused across different signal paths; potential stale action/text if not reset consistently.
  - Dialog loaders depend on `Component.onCompleted: open()` and deactivation in both accept/reject; broken lifecycle could leave dialogs stuck active.
- **Study notes**
  - Confirm exact `kcm.model` signal/method contract in C++ backend (`error`, `nonExecutableScript`, `addScript`, etc.).
  - Review enum coverage for section headers and edit visibility (future enum additions may need UI updates).

