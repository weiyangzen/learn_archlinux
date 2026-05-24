# Research: sources/desktop/plasma-desktop/kcms/touchpad/ui/main.qml

Source group: `group-011925-75fb65366c9f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-desktop/kcms/touchpad/ui/main.qml`

### Purpose
QML UI for KDE Plasma Touchpad KCM (`KCMUtils.SimpleKCM`), exposing per-device touchpad settings and status messages. It handles no-device fallback, multi-device selection, and capability-driven controls for libinput-style touchpad features.

### Important Symbols and Configuration
- `root.backend`: `Touchpad.TouchpadBackend` from `KCMUtils.ConfigModule.backend`; primary data source.
- `root.device`: active `Touchpad.InputDevice` resolved by `currentDeviceIndex`.
- `header` + `Message` component: shows `saveLoadMessage` and `hotplugMessage` (`Touchpad.message` typed).
- `LayoutMirroring`: RTL support via `Application.layoutDirection`.
- Device chooser: `QQC2.ComboBox` bound to `backend.inputDevices`, updates `currentDeviceIndex`.
- Capability gating pattern: most controls use `enabled/visible` from `root.device?.supports...`.
- Pointer acceleration mapping:
  - Device model range `[-1, 1]` mapped to slider `[1, 11]`.
  - SpinBox displays `[-100, 100]` with locale formatting and 2-decimal display.
- Scroll factor uses discrete lookup table (`values` list from `0.1` to `20`).
- Click/tap behavior modeled via radio groups + checkboxes:
  - Right-click method (`areas` vs `clickfinger`)
  - Middle-click emulation modes
  - Tap-to-click, tap-and-drag, tap-drag-lock, tap button map swap
- Extensive i18n usage via `i18ndc(...)`.

### Dependencies
- Qt: `QtQuick`, `QtQuick.Controls`, `QtQuick.Layouts`.
- KDE frameworks: `org.kde.kcmutils`, `org.kde.kirigami`, `org.kde.config`.
- Touchpad plugin API: `org.kde.plasma.private.kcm_touchpad` (defines backend/device/message types and feature flags).

### Integration Role
Acts as the presentation and interaction layer for touchpad configuration. It reads device capabilities/state from backend-exposed objects and writes updated settings directly back to `root.device` properties on user interaction, relying on KCM infrastructure for load/save/reset lifecycle and messaging.

### Risks
- Binding fragility: explicit SpinBox rebinding workaround indicates known Qt binding breakage on keyboard input.
- State coupling complexity: many `enabled/checked/visible` expressions can produce subtle UI-state inconsistencies when device changes or hotplug occurs.
- Conversion logic sensitivity: pointer acceleration and scroll-factor mapping depend on hardcoded transforms/tables.
- Conditional control visibility could hide active settings when capability flags change dynamically.
- Direct property writes assume backend-side validation; UI does little input guarding beyond range validators.

### Study Notes
- Good reference for capability-driven KCM forms in Kirigami.
- Look for backend definitions of `Touchpad.InputDevice` properties to understand true persistence and side effects.
- If debugging reset/load issues, inspect places using `Qt.binding(...)` restoration and controls with computed `checked` values.
- Right/middle-click and tap sections are the densest logic areas for behavioral regressions.

