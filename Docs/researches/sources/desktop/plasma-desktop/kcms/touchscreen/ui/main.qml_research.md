# Research: sources/desktop/plasma-desktop/kcms/touchscreen/ui/main.qml

Source group: `group-011927-f9b67b6df93f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-desktop/kcms/touchscreen/ui/main.qml`

### Purpose
QML UI for the Plasma Touchscreen KCM page. It provides:
- Device selection when multiple touchscreens exist.
- Per-device enable/disable toggle.
- Mapping of touchscreen input to a target display.
- Empty-state placeholder when no touchscreens are detected.

### Important symbols and configuration
- `KCMUtils.SimpleKCM` root:
  - `property TouchScreenKCM.InputDevice device`: currently selected device object.
  - `KCMUtils.ConfigModule.buttons`: enables `Default` and `Apply`.
  - `implicitWidth/implicitHeight`: fixed sizing via `Kirigami.Units.gridUnit`.
- `QQC2.ComboBox id: combo`:
  - `model: kcm.touchscreensModel`.
  - `onCountChanged`: auto-select first item when model becomes non-empty.
  - `onCurrentIndexChanged`: updates `root.device` using `deviceAt(currentIndex)`.
- `QQC2.CheckBox`:
  - `checked: root.device?.enabled ?? false`.
  - `onToggled`: writes back `root.device.enabled`.
- `QQC2.ComboBox id: outputsCombo`:
  - `model: TouchScreenKCM.OutputsModel`.
  - `currentIndex` derived from `outputsModel.rowForOutputName(root.device.outputName)`.
  - `onActivated`: sets `root.device.outputName` from selected output.
- `Kirigami.PlaceholderMessage`:
  - Visible when `combo.count === 0` (“No touchscreens found”).

### Dependencies
- Qt/QML UI stack: `QtQuick`, `QtQuick.Layouts`, `QtQuick.Controls`.
- KDE UI/config framework: `Kirigami`, `KCMUtils`.
- KCM backend module: `org.kde.plasma.touchscreen.kcm` (`InputDevice`, `OutputsModel`, `kcm.touchscreensModel` interface).

### Integration role
This file is the presentation layer for touchscreen configuration in Plasma System Settings. It binds directly to backend-exposed models/objects (`kcm.touchscreensModel`, `InputDevice`, `OutputsModel`) and mutates device state immediately through property writes, while KCM apply/default handling is managed by `SimpleKCM` + config buttons.

### Risks / edge cases
- `enabled: count > 2` on `outputsCombo` appears inconsistent with comment (“more than 1 screen”); likely should be `> 1`. Current logic requires at least 3 entries.
- `onToggled: root.device.enabled = checked` has no null guard; if toggled while `root.device` is unset, this may throw (depends on control availability timing).
- `onCurrentIndexChanged` does not guard negative index; if `currentIndex` becomes `-1`, backend `deviceAt(-1)` behavior must be safe.
- UI relies on backend model semantics (`count`, `deviceAt`, row mapping) with no local fallback.

### Study notes
- Verify backend API contracts for:
  - `touchscreensModel.deviceAt(index)` out-of-range handling.
  - `OutputsModel` row/output name mapping stability.
- Confirm KCM dirty-state behavior: whether direct property writes are buffered until `Apply` or applied live.
- Recheck output-selection enable condition against intended UX for dual-monitor setups.

