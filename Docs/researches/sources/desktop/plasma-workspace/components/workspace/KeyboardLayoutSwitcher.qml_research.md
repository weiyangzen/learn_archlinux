# Research: sources/desktop/plasma-workspace/components/workspace/KeyboardLayoutSwitcher.qml

Source group: `group-012508-7716d3fa8c84`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/components/workspace/BadgeOverlay.qml`

- **Purpose**: Thin styling wrapper around `Kirigami.Badge` for workspace badge overlays.
- **Important symbols/configuration**:
  - `property Item icon`: marked TODO for Plasma 7 removal; currently unused compatibility surface.
  - `customColor`: `Kirigami.Theme.backgroundColor` at 90% alpha.
  - `padding: 0`, `font.bold: false`, `font.pixelSize: 9`: compact, lightweight badge text styling.
- **Dependencies**:
  - `QtQuick`
  - `org.kde.kirigami` (`Kirigami.Badge`, `Kirigami.Theme`)
- **Integration role**: Exported as part of workspace QML module and reused where a standardized badge look is needed.
- **Risks**:
  - Dead API (`icon`) can mislead callers; eventual removal may break latent consumers.
  - Hardcoded pixel font size may scale poorly across DPI/theme contexts.
- **Study notes**:
  - Track who still binds `icon` before Plasma 7 cleanup.
  - Compare against other badge components for consistency in typography and spacing.

---

## `sources/desktop/plasma-workspace/components/workspace/BatteryIcon.qml`

- **Purpose**: Chooses battery icon names based on charge %, charging state, device type, profile, and symbolic preference.
- **Important symbols/configuration**:
  - Core inputs: `hasBattery`, `percent`, `pluggedIn`, `batteryType`, `isSomehowFullyCharged`, `powerProfileIconName`, `preferSymbolic`, `active`.
  - Main icon path:
    - `fillElement(percent)` maps percentage buckets to `battery-000...battery-100`.
    - Adds `-charging` when plugged in.
    - Adds `-profile-<name>` when power profile exists.
    - Special case: fully charged + profile => profile-only battery icon variant.
  - Alternate icon path:
    - `otherBatteriesIcon.elementForType()` maps types (`Mouse`, `Keyboard`, `Ups`, `Bluetooth`, etc.) to dedicated icon names.
    - If mapped type exists, generic battery icon is hidden.
- **Dependencies**:
  - `QtQuick`
  - `org.kde.kirigami` (`Kirigami.Icon`)
  - External icon theme naming conventions (critical runtime dependency).
- **Integration role**: Shared visual component for battery/power indicators across workspace UI.
- **Risks**:
  - String-based icon-name composition is fragile if theme names diverge.
  - Type mapping is closed list; unknown/new battery types silently fall back.
  - Threshold logic is manual; off-by-one policy changes require careful edits.
- **Study notes**:
  - Verify icon availability for all composed names in supported themes.
  - Check where `percent` is sourced/validated (range assumptions not enforced here).
  - Confirm intended UX for `isSomehowFullyCharged` + profile-only behavior.

---

## `sources/desktop/plasma-workspace/components/workspace/CMakeLists.txt`

- **Purpose**: Declares/builds the QML module `org.kde.plasma.workspace.components` (v2.0).
- **Important symbols/configuration**:
  - `ecm_add_qml_module(workspacecomponents ... GENERATE_PLUGIN_SOURCE)`.
  - `ecm_target_qml_sources(...)` includes:
    - `BatteryIcon.qml`
    - `KeyboardLayoutSwitcher.qml`
    - `BadgeOverlay.qml`
  - `ecm_finalize_qml_module(workspacecomponents)`.
- **Dependencies**:
  - KDE ECM QML module macros/tooling.
- **Integration role**: Packaging and registration layer making these QML components importable via module URI.
- **Risks**:
  - Source list is explicit; missing new QML files causes runtime import gaps.
  - URI/version changes ripple to all importers.
- **Study notes**:
  - Module versioning policy should be checked before API-breaking QML changes.
  - Confirm plugin source generation expectations in downstream packaging.

---

## `sources/desktop/plasma-workspace/components/workspace/KeyboardLayoutSwitcher.qml`

- **Purpose**: Mouse/wheel interaction wrapper to switch keyboard layouts via `KeyboardLayout` backend.
- **Important symbols/configuration**:
  - `property alias keyboardLayout`: exposes backend object.
  - `hasMultipleKeyboardLayouts`: `layoutsList.length > 1`.
  - `layoutNames`: current layout metadata object, fallback empty names.
  - `onClicked`: `switchToNextLayout()`.
  - Wheel handling:
    - Accumulates `wheelDelta`.
    - Uses Qt wheel step constant `120`.
    - Inversion-aware sign handling.
    - Positive delta triggers previous layout; negative triggers next layout.
- **Dependencies**:
  - `QtQuick` (`MouseArea`, wheel/click events)
  - `org.kde.plasma.workspace.keyboardlayout` (`KeyboardLayout` type and switching API)
- **Integration role**: Reusable input controller for UI elements showing current keyboard layout.
- **Risks**:
  - Assumes backend methods and `layoutsList/layout` remain stable.
  - Delta accumulation logic could feel inconsistent across devices with high-resolution scrolling.
  - No explicit guard on single-layout case for click/wheel; relies on backend tolerating no-op switches.
- **Study notes**:
  - Validate direction semantics (wheel up/down vs next/previous) against UX expectations.
  - Check if modern Qt input APIs recommend updated handling beyond the documented 120-step model.

