# Research: sources/desktop/plasma-desktop/kcms/workspaceoptions/ui/main.qml

Source group: `group-011929-49cb0f9eab0c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/kcms/workspaceoptions/ui/main.qml`

**Purpose**
- Defines the Workspace Options KCM UI in QML (`KCM.SimpleKCM`) for Plasma behavior settings: tooltips/OSD, scrolling, clicking, drag-and-drop defaults, double-click timing, middle-click paste, and tablet mode.
- Presents and edits backing config objects exposed by `kcm` (`plasmaSettings`, `globalsSettings`, `kwinSettings`).

**Important symbols and configuration**
- `KCM.SimpleKCM`: root page container; sets `implicitWidth`, custom header behavior.
- `Kirigami.InlineMessage` (`primarySelectionRebootMessage`): hidden by default; shown when `kcm` emits `primarySelectionOptionSaved`; includes `Restart` action calling `kcm.requestReboot()`.
- `KCM.SettingStateBinding`: used repeatedly to bind UI controls to config keys and dirty-state tracking.
- `KWindowSystem.isPlatformWayland`: gates Wayland-only UI (middle-click paste, tablet-mode disabled option visibility/help text).
- `WorkspaceOptionsGlobalsSettings` enum values: `AlwaysAsk`, `MoveIfSameDevice` for drag-and-drop behavior.
- `SpinBox` for `doubleClickInterval` with ms conversion/parsing and a local test widget (`Timer` + folder icon toggle) to validate user-selected interval.

**Dependencies**
- Qt/QML: `QtQuick`, `QtQuick.Controls`, `QtQuick.Layouts`.
- KDE UI/framework: `org.kde.kirigami`, `org.kde.kcmutils`.
- Platform/system: `org.kde.kwindowsystem` for platform detection.
- Module-specific backend: `org.kde.plasma.workspaceoptions.kcm` (provides `kcm` object, settings objects, enums, reboot hook/signal).

**Integration role**
- Acts as the presentation layer for the workspace-options module in Plasma System Settings.
- Writes directly to settings objects, relying on KCM framework for apply/reset semantics and immutability handling (`isImmutable("dndBehavior")`).
- Bridges user action to system-level effects (e.g., primary selection needing restart; tablet mode policy via KWin settings).

**Risks / edge cases**
- Platform-conditional UX can hide options entirely on non-Wayland, so behavior discoverability differs by session type.
- `onCheckedChanged`/`onToggled` direct writes depend on backend correctness to avoid unintended writes during initialization.
- Double-click interval test is local/illustrative; actual app behavior may still vary (already hinted in UI text).
- Drag-and-drop behavior options shown are limited to two explicit modes here; coverage depends on backend enum support.

**Study notes**
- Good example of Kirigami form composition with grouped system settings and contextual help.
- Reusable pattern: pair each control with `KCM.SettingStateBinding` to keep state tracking consistent.
- Accessibility intent appears via `Accessible.description` on related controls; useful reference for KCM UI quality.


