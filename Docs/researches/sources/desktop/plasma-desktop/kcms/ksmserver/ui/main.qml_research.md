# Research: sources/desktop/plasma-desktop/kcms/ksmserver/ui/main.qml

Source group: `group-011886-0d24c00cb4bd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/kcms/ksmserver/ui/main.qml`

### Purpose
QML UI for the KDE Plasma Session/Logout KCM page. It exposes user-facing controls for:
- logout confirmation behavior,
- session restore mode,
- ignored apps during restore,
- optional firmware/UEFI setup-on-next-reboot toggle,
and shows an inline status/error message for firmware restart requests.

### Important symbols and configuration
- `KCM.SimpleKCM` root (`id: root`)
  - Sets panel size (`implicitHeight/Width`), custom header behavior (`headerPaddingEnabled: false`).
- Header `Kirigami.InlineMessage`
  - Visibility: `kcm.restartInSetupScreen || kcm.error.length > 0`.
  - Type switches between info/error based on `kcm.error`.
  - Action button triggers `kcm.reboot()`.
- Settings bindings (through `kcm.settings`):
  - `confirmLogout` via `CheckBox`.
  - `loginMode` via 3 `RadioButton`s (`0`, `1`, `2`) grouped by `ButtonGroup`.
  - `excludeApps` via `TextField` (`onTextEdited` explicitly used so KCM apply/reset state works correctly).
- Firmware section:
  - Only shown if `kcm.canFirmwareSetup`.
  - `Switch` bound to `kcm.restartInSetupScreen`.
  - Label text depends on `kcm.isUefi`.

### Dependencies
- Qt/QML modules: `QtQuick`, `QtQuick.Controls`, `QtQuick.Layouts`, `QtQuick.Dialogs`.
- KDE modules: `org.kde.kirigami`, `org.kde.kcmutils`.
- Backend context object `kcm` (not defined in this file) providing:
  - properties: `settings`, `error`, `isUefi`, `canFirmwareSetup`, `restartInSetupScreen`,
  - method: `reboot()`.

### Integration role
This file is the presentation layer for session-management KCM settings, mapping UI state directly to KConfigXT-backed properties through `KCM.SettingStateBinding`. It relies on backend logic for capability detection (firmware support), persistence, and reboot request execution.

### Risks / caveats
- `onToggled` writes values on both toggle transitions; correctness depends on backend handling and radio exclusivity.
- `excludeApps` parsing rules are tooltip-described only; malformed input handling is backend-dependent.
- Firmware UX depends heavily on backend truthiness (`canFirmwareSetup`, `isUefi`, `error`); inconsistent backend state could produce confusing messaging.
- `QtQuick.Dialogs` is imported but unused in this snippet (possible dead import).

### Study notes
- Review backend implementation of `kcm.settings.loginMode` enum/validation to confirm expected values `0/1/2`.
- Trace `kcm.error` lifecycle to understand when inline error clears.
- Check where `restartInSetupScreen` is persisted/applied (likely systemd/firmware integration path) for failure modes.
- Confirm how `KCM.SettingStateBinding` interacts with `onTextEdited` and Apply/Reset behavior across all controls.

