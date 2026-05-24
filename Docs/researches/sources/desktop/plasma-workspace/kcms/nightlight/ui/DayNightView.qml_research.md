# Research: sources/desktop/plasma-workspace/kcms/nightlight/ui/DayNightView.qml

Source group: `group-012586-81873e3eda8c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/kcms/nightlight/ui/DayNightView.qml`

**Purpose**
- Reusable visualization/control surface for Night Light’s 24-hour cycle.
- Renders day/night temperature phases as a timeline with gradient, state icons, current-time marker, and tooltip descriptions.

**Important symbols / configuration**
- Required inputs: `dayTransitionOn`, `dayTransitionOff`, `nightTransitionOn`, `nightTransitionOff` (minutes in day).
- Mode/state properties: `alwaysOn`, `dayTemperature`, `nightTemperature`, `singleColor` (`alwaysOn || !enabled`).
- `Gradient` logic:
  - `dayColor` / `nightColor` from `colorForTemp(...)`.
  - `edgeBlendFactor` handles wrap-around transitions across midnight.
  - Edge `GradientStop`s at `0` and `1` force seamless boundaries.
- Segment `Repeater` builds 1 or 3 timeline regions and conditionally shows icons (`redshift-status-*`, `weather-clear*`).
- `Timer now` updates current minute and positions a triangle marker.
- Utility functions: `minutesForDate`, `isThemeDark` (unused), `colorForTemp` (1000K–6500K lookup table from KWin/redshift source).

**Dependencies**
- QML modules: `QtQuick`, `QtQuick.Layouts`, `QtQuick.Controls`, `Kirigami`.
- Uses `Kirigami.ColorUtils.linearInterpolation`, theme colors, icon names, and i18n strings.

**Integration role**
- Consumed by the Night Light KCM main page as a visual summary of active schedule + temperatures.
- Expects host to provide transition times and enable/disable state bindings.

**Risks / edge cases**
- `Timer.interval: 60` is in milliseconds in QML; this causes very frequent updates (likely unintended for minute-level updates).
- `colorForTemp(temp)` has no bounds/step validation; out-of-range or non-100-step values can index undefined.
- Segment math is dense; invalid transition ordering can produce hidden/overflow segments (`overflow` guard mitigates display issues but not data validity).
- `show24h` is hardcoded `true` (`TODO` indicates missing user-preference integration).

**Study notes**
- This file is mostly UI math and rendering logic; behavior correctness depends on upstream transition values.
- The midnight wrap handling (`edgeBlendFactor`) is the key algorithmic part worth unit-style reasoning/tests.

---

## FILE: `sources/desktop/plasma-workspace/kcms/nightlight/ui/main.qml`

**Purpose**
- Main Night Light KCM page (settings UI): mode selection, day/night temperature sliders, preview behavior, and embedded schedule visualization.

**Important symbols / configuration**
- Root: `KCM.SimpleKCM` with fixed implicit size and `defaultRequested` flag.
- `modeSwitcher` `ComboBox` maps UI states:
  - index `0`: “Always off” (not a backend mode, disables `active`)
  - index `1`: “Always on” (`mode = Constant`)
  - index `2`: “Sunrise and sunset” (`mode = DarkLight`)
- “Configure…” button launches `kcm_nighttime` via `KCM.KCMLauncher.open(...)` when authorized and relevant mode is active.
- `DayNightView` binding:
  - `enabled`, `dayTemperature`, `nightTemperature`, `alwaysOn`.
  - Transition minutes derived from `Private.DayNightTimings` (`morningStart/end`, `eveningStart/end`).
- Two sliders (`tempSliderDay`, `tempSliderNight`) with reverse ranges (`from` max to `to` min, `stepSize: -100`) and live preview.
- `KCM.SettingStateBinding` wires slider edits to change-tracking state.

**Dependencies**
- QML modules: `QtQuick`, `QtQuick.Layouts`, `QtQuick.Controls`.
- KDE modules: `KConfig`, `Kirigami`, `KCM`, `org.kde.private.kcms.nightlight`.
- Backend context object `kcm` (settings, limits, preview/stopPreview methods).
- Child components: local `DayNightView`, `Private.DayNightTimings`.

**Integration role**
- Primary bridge between user input and persisted Night Light settings.
- Delegates schedule computation to `Private.DayNightTimings` and rendering to `DayNightView`.
- Uses `KCM` infrastructure for permissions, setting dirty-state, and auxiliary KCM launch.

**Risks / edge cases**
- `function minutesForFixed(...)` appears unused while bindings call `minutesForDate(...)`; likely dead code or naming drift that can confuse maintenance.
- `onCurrentIndexChanged` mutates both `mode` and `active`; incorrect index assumptions could desync if model entries change.
- Slider preview lifecycle relies on `onMoved`/`onPressedChanged`; non-pointer interactions are partially handled via timer but still complexity-prone.

**Study notes**
- This file is orchestration-heavy: mode/state gating and binding hygiene matter more than algorithmic complexity.
- Verify backend enum/value contracts (`Private.NightLightMode.*`) before refactors, since UI index mapping is manual.

