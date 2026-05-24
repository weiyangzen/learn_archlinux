# Research: sources/desktop/plasma-workspace/kcms/nighttime/ui/NumberField.qml

Source group: `group-012588-28be19b3df42`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/kcms/nighttime/ui/NumberField.qml`

**Purpose**
- Locale-aware numeric text input used for manual latitude/longitude editing.

**Important symbols / config**
- `property double value`
- `property alias from`, `to` mapped to `DoubleValidator.bottom/top`
- `signal valueEdited(value: double)`
- `onTextEdited`: emits parsed numeric value via `Number.fromLocaleString(...)` (or `0` when empty).
- `apply(value)`: writes localized string via `toLocaleString`.

**Dependencies**
- `QtQuick`, `QtQuick.Controls` (`QQC2.TextField`, `DoubleValidator`).

**Integration role**
- Embedded in `main.qml` for `manualLatitude` and `manualLongitude`.
- Keeps display formatting locale-correct while upstream settings store numeric values.

**Risks**
- Empty text maps to `0`, which can unintentionally overwrite a prior value during partial edits.
- `valueChanged` + focus logic rewrites text when unfocused; can hide parse/rounding differences.

**Study notes**
- Good example of separating internal numeric state from localized presentation text.

---

## `sources/desktop/plasma-workspace/kcms/nighttime/ui/SunPath.qml`

**Purpose**
- Visual/UX preview of daylight window plus fallback warnings when sunrise/sunset are unreliable.

**Important symbols / config**
- `required property Private.DarkLightSchedulePreview schedule`
- `Private.SunPathChart` bound to:
  - `sunriseDateTime: schedule.endSunriseDateTime`
  - `sunsetDateTime: schedule.startSunsetDateTime`
- Tooltip text for full start/end ranges.
- `Kirigami.InlineMessage` chooses text by `fallbackReason` enum (`None`, `PolarDay`, `PolarNight`, default fallback).

**Dependencies**
- `QtQuick`, `QtQuick.Controls`, `QtQuick.Layouts`
- `org.kde.kirigami`
- `org.kde.private.kcms.nighttime` (`DashedBackground`, `SunPathChart`, preview enums).

**Integration role**
- Placed near top of `main.qml` to provide immediate feedback for chosen source/location/times.

**Risks**
- Layout margins depend on `sunPathChart.daylightSpan`; unusual sizes could misalign labels.
- Assumes schedule object always provides valid date fields.

**Study notes**
- Strong fallback UX: visual warning layer + explanatory inline message.

---

## `sources/desktop/plasma-workspace/kcms/nighttime/ui/TimeField.qml`

**Purpose**
- Time picker component with 24h/12h locale adaptation.

**Important symbols / config**
- `property date value`, `signal activated(value: date)`
- `isAmPm` derived from locale `timeFormat().toUpperCase().includes("AP")`
- Spin boxes for hours/minutes (+ AM/PM box when needed).
- AM/PM validator built from localized `amText`/`pmText` using `kcm.escapeRegExp`.
- `notify()`: normalizes to 24h and emits new `Date`.
- `refresh()`: pushes `value` into spinbox UI.

**Dependencies**
- `QtQuick`, `QtQuick.Controls`, `QtQuick.Layouts`
- External helper: `kcm.escapeRegExp`.

**Integration role**
- Used in `main.qml` for custom `sunriseStart` and `sunsetStart`.

**Risks**
- `new Date()` in `notify()` uses current day; caller must treat it as time-of-day.
- Locale detection via `"AP"` heuristic may not cover all locale format variations.

**Study notes**
- Clean separation of display conversion (`refresh`) vs outbound canonicalization (`notify`).

---

## `sources/desktop/plasma-workspace/kcms/nighttime/ui/WorldMap.qml`

**Purpose**
- Interactive map for manual coordinate picking with zoom/flick controls.

**Important symbols / config**
- Conversion helpers:
  - `longitudeToX`, `latitudeToY`, `xToLongitude`, `yToLatitude`
  - Explicit equirectangular projection assumption.
- `signal accepted(latitude, longitude)` on tap.
- Zoom model:
  - `mapRect.currentScale` with `zoomFactor`
  - Buttons + Ctrl+wheel zoom
  - `Flickable` content size bound to scaled map image.
- Marker icon tracks `root.latitude/root.longitude`.

**Dependencies**
- `QtQuick`, `QtQuick.Layouts`, `QtQuick.Controls`
- `org.kde.kirigami`
- Raster asset `worldmap.png`.

**Integration role**
- Used in `main.qml` when source is location-based; updates manual lat/long and disables auto-location on map click.

**Risks**
- Projection math is tightly coupled to map asset projection; replacing image style/projection breaks coordinate correctness.
- `Component.onCompleted` sets image width/height once; later layout changes may desync coordinate mapping unless bindings also update.
- Zoom logic has repeated constants (`1`..`5`) in multiple places.

**Study notes**
- Includes attribution UI and external link handling, indicating licensing-aware asset usage.

---

## `sources/desktop/plasma-workspace/kcms/nighttime/ui/main.qml`

**Purpose**
- Primary KCM UI for configuring day/night schedule source and related inputs.

**Important symbols / config**
- `KCM.SimpleKCM` root.
- Source selector (`Location` vs `Times`) via `kcm.settings.source`.
- Custom-time controls:
  - `TimeField` for sunrise/sunset
  - `SpinBox` for `transitionDuration` (60..36000 sec, step 300)
  - Validation via `Private.DarkLightScheduleValidator.validate(...)`.
- Location controls:
  - Auto/manual radio options
  - Manual `NumberField` for latitude/longitude
  - `WorldMap` picker.
- `PositionSource` (`QtPositioning`) active only when location+automatic enabled.
- `Private.DarkLightSchedulePreview schedulePreview` driven by chosen source and settings.
- `KCM.SettingStateBinding` across settings for change tracking.

**Dependencies**
- `QtPositioning`, `QtQuick`, `QtQuick.Controls`, `QtQuick.Layouts`
- KDE modules: `Kirigami`, `KCM`, `org.kde.private.kcms.nighttime`.

**Integration role**
- Orchestrates all helper components (`SunPath`, `TimeField`, `NumberField`, `WorldMap`) and binds to backend settings/state.

**Risks**
- Multiple interdependent fields (sunrise/sunset/duration) rely on validator ordering; edge cases depend on backend validator behavior.
- Auto-location explanation text branches on provider name; unknown providers get generic bug-report message (intentional but less user-informative).

**Study notes**
- Good reference for KCM settings plumbing plus hybrid automatic/manual location UX.

---

## `sources/desktop/plasma-workspace/kcms/nighttime/ui/worldmap.png`

**Purpose**
- Raster world map asset used by `WorldMap.qml` as clickable coordinate surface.

**Important symbols / config**
- PNG binary with standard chunks visible (`IHDR`, `gAMA`, ICC profile metadata).
- Loaded in QML through `Qt.resolvedUrl("./worldmap.png")`.

**Dependencies**
- Consumed directly by `Image` in `WorldMap.qml`.

**Integration role**
- Visual basis for equirectangular coordinate transform math and map marker placement.

**Risks**
- Any asset replacement that changes projection/aspect/alignment invalidates conversion functions in `WorldMap.qml`.
- Being raster, scaling quality and click precision are bounded by image resolution.

**Study notes**
- Attribution/licensing context is not in the PNG itself; it is provided by `WorldMap.qml` text block.

