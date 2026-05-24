# Research: sources/desktop/powerdevil/kcm_mobile/ui/BatteryPage.qml

Source group: `group-013229-f0d8e22cd9ba`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/powerdevil/kcm_mobile/ui/BatteryPage.qml`

**Purpose**
- Detail page for one battery device in the mobile PowerDevil KCM.
- Shows a 24h charge-history graph plus static battery metadata.

**Important symbols / configuration**
- Root `FormCard.FormCardPage` with inputs: `battery`, `vendor`, `product`, `currentUdi`.
- `HistoryModel` (`org.kde.kcm.power.mobile.private`) configured with:
  - `duration: 86400` (seconds, last 24h)
  - `device: currentUdi`
  - `type: HistoryModel.ChargeType`
- Graph wiring:
  - `data: history.points`
  - X-axis range from `history.firstDataPointTime` to `history.lastDataPointTime`
  - Fixed Y-axis `0..100`, `yStep: 20`
  - Tick strategy via `xTicksAt: graph.xTicksAtFullSecondHour` and `xDivisionWidths[...]`.
- Info delegates map enum states (`Battery.*`) to translated user strings.

**Dependencies**
- QtQuick/Controls/Layouts.
- Kirigami + `formcard` UI components.
- `org.kde.kcm.power.mobile.private` for `HistoryModel` and battery enum usage.
- Local `Graph.qml`.

**Integration role**
- Opened from `main.qml` via `kcm.push("BatteryPage.qml", {...})`.
- Consumes per-device model data passed by the battery list delegate.

**Risks**
- Assumes `battery` object and enum constants are always valid; null/missing values would degrade labels.
- Graph visibility guard (`history.count > 1`) avoids empty rendering, but timing/value unit assumptions must match `Graph.qml` (seconds vs ms).

**Study notes**
- Good entry point for understanding battery detail UX and how backend history is exposed to QML.
- Check backend `HistoryModel.points` type/units when validating graph correctness.

---

## `sources/desktop/powerdevil/kcm_mobile/ui/Graph.qml`

**Purpose**
- Custom `Canvas` time-series renderer for non-linear X spacing, styled similarly to KSysGuard.
- Draws line + filled area, Y labels/grid, and time/date X ticks.

**Important symbols / configuration**
- Tick mode constants: `xTicksAtDontCare`, `xTicksAtFullHour`, `xTicksAtFullSecondHour`, etc.
- Axis/layout params:
  - `xPadding`, `yPadding`
  - `yMin/yMax/yStep`
  - `xDuration`, `xDivisionWidth`, `xTicksAt`
- `data` expected as array of points (`x` time, `y` value).
- `scalePoint(plot, currentUnixTime)` maps domain to canvas coordinates.
- Repaint trigger: `onDataChanged -> requestPaint()`.

**Dependencies**
- `QtQuick 2.3`, `Canvas`, `SystemPalette`, Qt locale/date formatting/i18n functions.
- Consumer components must provide correctly shaped `data` and axis settings.

**Integration role**
- Used by `BatteryPage.qml` to visualize charge history.
- Receives history points and timeline configuration from page-level model.

**Risks**
- Potential runtime edge cases if `data` is empty or too short (e.g., `point` use after loop, `data[index]` access).
- Uses `Date.now()` as scaling anchor; if caller also supplies explicit `xMin/xMax`, behavior may drift from expected absolute-window plotting.
- Mixed unit math (`seconds` in points/duration vs `ms` in JS dates) is carefully handled but easy to break in future edits.

**Study notes**
- Verify expected `data[i].x` unit (seconds since epoch) before reusing.
- If extending, add guards for empty/invalid data to harden canvas path construction.

---

## `sources/desktop/powerdevil/kcm_mobile/ui/main.qml`

**Purpose**
- Main mobile Power KCM screen: battery device list, screen timeout controls, and optional power profile selector.

**Important symbols / configuration**
- Root `SimpleKCM` with zero side/top padding and Kirigami bottom spacing.
- Devices section:
  - `Repeater { model: kcm.batteries }`
  - Delegate click opens battery details: `kcm.push("BatteryPage.qml", {...})`
  - Icon/type/label chosen via `model.battery.type` and `chargeState`.
  - Progress bar bound to `model.battery.chargePercent`.
- Screen section:
  - Three `FormComboBoxDelegate`s bound to `kcm.timeOptions()` and indices:
    - `kcm.dimScreenIdx`
    - `kcm.screenOffIdx`
    - `kcm.suspendSessionIdx`
- Power profile section:
  - Visible only when `kcm.isPowerProfileSupported`
  - Combo uses `kcm.powerProfileModel`, `textRole: "name"`, `valueRole: "value"`, bound to `kcm.powerProfileIdx`.

**Dependencies**
- QtQuick/Controls/Layouts.
- Kirigami + Plasma components + FormCard.
- `org.kde.kcm.power.mobile.private` for `SimpleKCM`, `Battery` enums, and KCM-facing model APIs.

**Integration role**
- Primary entry UI for mobile power settings.
- Bridges frontend controls to KCM backend state via direct index/property bindings.
- Routes into `BatteryPage.qml` for per-device deep dive.

**Risks**
- Heavy reliance on backend-provided `kcm.*` models/properties; missing roles (`battery/vendor/product/udi`) would break delegates.
- Enum mapping uses numeric literals for `battery.type` in places, which is less self-documenting and could drift if backend enum values change.
- `onCurrentIndexChanged` writes back immediately; ensure backend avoids feedback loops or unnecessary writes.

**Study notes**
- Core file for understanding end-user flow and backend contract surface.
- Follow `kcm` implementation to trace persistence, policy application, and model update timing.

