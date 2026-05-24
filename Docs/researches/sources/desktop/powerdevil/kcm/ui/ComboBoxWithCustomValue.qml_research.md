# Research: sources/desktop/powerdevil/kcm/ui/ComboBoxWithCustomValue.qml

Source group: `group-013227-0f9d4a6071dc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [sources/desktop/powerdevil/kcm/ui/ComboBoxWithCustomValue.qml](/home/sansha/Github/learn_archlinux/sources/desktop/powerdevil/kcm/ui/ComboBoxWithCustomValue.qml)
- **Purpose:** Reusable `QQC2.ComboBox` wrapper for preset options plus a “custom value requester” option, with state-sync to externally configured value.
- **Important symbols/config:** `presetOptions` (required), `configuredValue`, `customRequesterValue`, `customOptions`, `configuredValueOptionMissing`, `regularValueActivated`, `customRequest`, `customRequestCompleted()`.
- **Dependencies:** Qt Quick/Controls and Kirigami imports; relies on ComboBox roles (`valueRole`, `indexOfValue`, `currentValue`) supplied by consumer.
- **Integration role:** Base primitive used by duration and other configurable pickers to bridge stored config values and UI options, including unsupported/non-preset values.
- **Risks:** `configuredValueOptionMissing` can loop if handler mutates state incorrectly; `customRequesterValue` collision with real values can misroute activation; correctness depends on stable `valueRole`.
- **Study notes:** Initialization guard (`priv.initialized`) avoids premature reactive updates; `updateOptions()` forces model refresh by array copy.

## [sources/desktop/powerdevil/kcm/ui/ComboBoxWithIcon.qml](/home/sansha/Github/learn_archlinux/sources/desktop/powerdevil/kcm/ui/ComboBoxWithIcon.qml)
- **Purpose:** ComboBox variant that renders icon + label for each entry and current selection.
- **Important symbols/config:** Required `model`; delegate requires `name` and `iconName`; `textRole`/`valueRole` expected from caller.
- **Dependencies:** `org.kde.kitemmodels` role-name lookup (`model.KItemModels.KRoleNames.role("iconName")`) and Kirigami style hint for icon.
- **Integration role:** Shared dropdown UI for action models in profile/global settings.
- **Risks:** Delegate declares `index` as `string` (Qt usually exposes numeric index), which may be fragile; missing `iconName` role degrades to empty icon.
- **Study notes:** Centralizes icon handling so callers only bind models/roles.

## [sources/desktop/powerdevil/kcm/ui/DurationPromptDialog.qml](/home/sansha/Github/learn_archlinux/sources/desktop/powerdevil/kcm/ui/DurationPromptDialog.qml)
- **Purpose:** Dialog for entering numeric duration with selectable unit.
- **Important symbols/config:** `Unit` enum (ms→years), required `acceptsUnits`, aliases `value/from/to`, `unit`, keyboard handling for accept/navigation.
- **Dependencies:** Kirigami `Dialog`, Qt Quick Layouts/Controls, i18n pluralization (`i18ncp`) and contextualized labels.
- **Integration role:** Prompt backend for custom duration flows in `TimeDurationComboBox`.
- **Risks:** No hard validation that `unit` remains inside `acceptsUnits`; invalid units only warn; unit labels and spin bounds depend on caller-provided consistency.
- **Study notes:** Handles accessibility/mnemonics and focus explicitly; width workaround targets KF/Qt behavior differences.

## [sources/desktop/powerdevil/kcm/ui/GlobalConfig.qml](/home/sansha/Github/learn_archlinux/sources/desktop/powerdevil/kcm/ui/GlobalConfig.qml)
- **Purpose:** “Advanced Power Settings” page for global battery thresholds, charge limits, and misc options.
- **Important symbols/config:** `globalSettings`, `externalSettings`; percent parsing/formatting (`percentageTemplate`, regex extractor, validator); charge threshold lockstep logic; multiple `KCM.SettingStateBinding`s.
- **Dependencies:** KCM settings objects and capability flags (`kcm.isPowerSupplyBatteryPresent`, `kcm.isChargeStopThresholdSupported`, etc.), custom controls (`ComboBoxWithIcon`, `MostUsedItem`).
- **Integration role:** Secondary page launched from main KCM; edits non-profile-wide knobs and links to related KCM pages.
- **Risks:** Locale percent parsing is subtle (`extractPercent` fallback logic is easy to misread); charge start/stop coupling is stateful and regression-prone; many visibility gates can hide unsupported saved values.
- **Study notes:** Rebind-on-edit workaround repeated for Qt 6.6 `SpinBox` binding breakage; includes user guidance/warnings for unsupported actions and battery-health tradeoffs.

## [sources/desktop/powerdevil/kcm/ui/MostUsedItem.qml](/home/sansha/Github/learn_archlinux/sources/desktop/powerdevil/kcm/ui/MostUsedItem.qml)
- **Purpose:** Custom button row (icon + text) for “Related pages” entries.
- **Important symbols/config:** `kcmIcon`/`kcmName` aliases, overridden `contentItem`, explicit padding/implicit size.
- **Dependencies:** QtQuick Controls 2 + Kirigami icon/units.
- **Integration role:** Used by `GlobalConfig.qml` to open related System Settings modules.
- **Risks:** Custom rendering exists to work around qqc2-desktop-style behavior; future style changes could reintroduce duplicate rendering issues.
- **Study notes:** Accessibility name tracks label text; intentionally avoids standard `icon.name` + `text` path.

## [sources/desktop/powerdevil/kcm/ui/ProfileConfig.qml](/home/sansha/Github/learn_archlinux/sources/desktop/powerdevil/kcm/ui/ProfileConfig.qml)
- **Purpose:** Core per-profile power policy form (AC/Battery/LowBattery): suspend, lid/power actions, display behavior, scripts, power profile.
- **Important symbols/config:** Required `profileId/profileLabel`; `profileSettings` lookup; large use of `TimeDurationComboBox` with sentinel values (`-1/-2/-3`); EU compliance warning (`suspendComplianceWarning.showIfNeeded()`); many `SettingStateBinding` conditions.
- **Dependencies:** `PD.PowerDevil` action enums, multiple custom QML components (`ComboBoxWithIcon`, `TimeDurationComboBox`, `RunScriptEdit`, `DurationPromptDialog` enum usage), capability maps from `kcm.supportedActions`.
- **Integration role:** Main editable content embedded by `main.qml`; translates backend support matrix into dynamic UI.
- **Risks:** Sentinel numeric values overlap risk if backend semantics change; many interdependent booleans/timeouts can produce edge-case inconsistencies; unsupported stored values require fallback custom option generation paths.
- **Study notes:** Pattern repeats: bind index on `Component.onCompleted` because `indexOfValue()` invalid earlier; custom-duration missing-option handlers reconstruct display entries from configured raw values.

## [sources/desktop/powerdevil/kcm/ui/RunScriptEdit.qml](/home/sansha/Github/learn_archlinux/sources/desktop/powerdevil/kcm/ui/RunScriptEdit.qml)
- **Purpose:** Command/script input control with clear action and file picker integration.
- **Important symbols/config:** Required `command`; `commandExecutable` parser/normalizer; dynamic `FileDialog` component; `urlToCommand()` quoting logic.
- **Dependencies:** `QtCore.StandardPaths` for executable resolution, `QtQuick.Dialogs.FileDialog`, Kirigami `ActionTextField`.
- **Integration role:** Used in `ProfileConfig.qml` for profile-load/unload/idle script command fields.
- **Risks:** Command parsing is regex-based and may miss complex shell syntax; quoting replacement only handles first quote escape case; platform path handling includes Windows heuristics that could be brittle.
- **Study notes:** Dialog is incubated/destroyed per use to avoid persistent object overhead/state bleed.

## [sources/desktop/powerdevil/kcm/ui/TimeDurationComboBox.qml](/home/sansha/Github/learn_archlinux/sources/desktop/powerdevil/kcm/ui/TimeDurationComboBox.qml)
- **Purpose:** Duration-specialized extension of `ComboBoxWithCustomValue` that opens `DurationPromptDialog` and performs unit conversion.
- **Important symbols/config:** Required `durationPromptAcceptsUnits`, `unitOfValueRole`; `configuredDisplayUnit`; bounds `durationPromptFromValue/toValue`; `customDuration`; `customDurationAccepted`; `valueToUnit()`.
- **Dependencies:** `DurationPromptDialog` and parent combo custom-request protocol.
- **Integration role:** Shared duration selector across many timeout settings in `ProfileConfig`.
- **Risks:** Conversion intentionally excludes months/years as non-constant, so callers must avoid those for conversion paths; numeric rounding (`ceil/floor`) on bounds can shift edge values by unit conversions.
- **Study notes:** Dialog is lazy-loaded (`Loader`) and writes `customDuration` before emitting acceptance so handlers can persist immediately.

## [sources/desktop/powerdevil/kcm/ui/main.qml](/home/sansha/Github/learn_archlinux/sources/desktop/powerdevil/kcm/ui/main.qml)
- **Purpose:** Top-level KCM container, profile tab switching, error placeholder, and manual scrolling shell around `ProfileConfig`.
- **Important symbols/config:** `KCM.AbstractKCM` buttons/actions; advanced-settings action pushes `GlobalConfig.qml`; `profileTabBar.selectedProfile` with “stop auto-switch” behavior; custom `Flickable` + `WheelHandler` + scrollbars.
- **Dependencies:** KCM backend (`kcm.*` status/capabilities/currentProfile), Kirigami navigation and placeholder components, `ProfileConfig`.
- **Integration role:** Entry point wiring global and per-profile pages; handles service-availability gate.
- **Risks:** Manual scrolling stack adds complexity versus `SimpleKCM`; profile auto-switch suppression logic can diverge from backend profile changes by design.
- **Study notes:** Uses background `Rectangle` because `AbstractKCM` chosen specifically to avoid unwanted automatic scrolling behavior.

