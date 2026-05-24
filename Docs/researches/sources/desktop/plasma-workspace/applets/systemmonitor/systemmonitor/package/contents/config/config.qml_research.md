# Research: sources/desktop/plasma-workspace/applets/systemmonitor/systemmonitor/package/contents/config/config.qml

Source group: `group-012475-ff86929bff45`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/applets/systemmonitor/systemmonitor/package/contents/config/config.qml`

### Purpose
Defines the configuration UI category model (`ConfigModel`) for the system monitor plasmoid settings dialog.

### Important symbols / configuration
- `ConfigModel` with three `ConfigCategory` entries:
  - **Appearance** → `source: "config/ConfigAppearance.qml"`
  - **%1 Details** (dynamic from `Plasmoid.faceController.name`) → `source: "config/FaceDetails.qml"`
  - **Sensors Details** → `source: "config/ConfigSensors.qml"`
- Dynamic category behavior:
  - `icon: Plasmoid.faceController.icon`
  - `visible: Plasmoid.faceController.faceConfigUi !== null` (only show details page when face-specific config UI exists)

### Dependencies
- `QtQuick`
- `org.kde.plasma.plasmoid` (for `Plasmoid.faceController`)
- `org.kde.plasma.configuration` (for `ConfigModel`, `ConfigCategory`)
- `org.kde.ksysguard.sensors as Sensors` is imported but not referenced in this file.

### Integration role
Acts as the top-level config navigation wiring for this applet; it links config pages and gates face-specific settings based on runtime face-controller capabilities.

### Risks / edge cases
- Assumes `Plasmoid.faceController` is available and has `name/icon/faceConfigUi`; if lifecycle ordering is unusual, binding failures could occur.
- Unused `Sensors` import may be harmless but adds noise and can hide true dependency usage.
- Dynamic title `%1 Details` depends on face name localization/readability quality.

### Study notes
- Inspect `ConfigAppearance.qml`, `FaceDetails.qml`, and `ConfigSensors.qml` to map actual setting keys and UI-to-config bindings.
- Verify whether `Sensors` import is intentionally kept for side effects or can be removed.

---

## FILE: `sources/desktop/plasma-workspace/applets/systemmonitor/systemmonitor/package/contents/config/main.xml`

### Purpose
Defines the KConfigXT schema (`kcfg`) for persisted applet settings.

### Important symbols / configuration
- Group `Appearance`:
  - `title: String`
  - `chartFace: String` with default `org.kde.ksysguard.piechart`
- Group `Sensors`:
  - `totalSensor: String`
  - `sensorIds: StringList`
  - `sensorColors: StringList`
  - `textOnlySensorIds: StringList`
- `<kcfgfile name=""/>` indicates default/implicit config file handling.

### Dependencies
- KDE KConfigXT schema (`http://www.kde.org/standards/kcfg/1.0`).
- Consumed by config UI/pages and runtime logic that reads/writes these keys.

### Integration role
Provides the canonical persisted key set that config QML pages and runtime face/sensor logic should bind to. `chartFace` default directly influences initial visualization type.

### Risks / edge cases
- Several entries have no default values; code must handle empty strings/lists safely.
- `sensorIds` and `sensorColors` are parallel lists by implication; mismatch handling is not expressed in schema.
- `totalSensor` is typed as `String`; if used numerically elsewhere, conversion/validation risk exists.

### Study notes
- Trace where these keys are read in applet runtime to confirm type expectations and fallback behavior.
- Validate synchronization rules between `sensorIds`, `sensorColors`, and `textOnlySensorIds` in UI/controller code.

