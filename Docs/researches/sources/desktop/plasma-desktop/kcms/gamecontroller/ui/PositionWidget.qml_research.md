# Research: sources/desktop/plasma-desktop/kcms/gamecontroller/ui/PositionWidget.qml

Source group: `group-011873-45084f2c5add`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/kcms/gamecontroller/ui/PositionWidget.qml`

- **Purpose**: Renders a 2D stick-position visualizer for either left or right controller axis, with center crosshair and an `X` marker at current axis coordinates.
- **Important symbols/config**:
  - `required property var device`, `required property bool leftAxis`.
  - `axisXValue` / `axisYValue` choose `device.leftAxis.*` vs `device.rightAxis.*`.
  - Coordinate mapping: `axisX`, `axisY` convert normalized axis values into widget pixel space.
  - `markWidth` controls marker size; `lightColor` derives themed separator color via `Kirigami.ColorUtils.tintWithAlpha`.
- **Dependencies**:
  - QML: `QtQuick`, `QtQuick.Controls`, `QtQuick.Shapes`.
  - KDE: `org.kde.kirigami` theme/color utilities.
  - Assumes `device.leftAxis.x/y` and `device.rightAxis.x/y` exist and are numeric.
- **Integration role**: Reused in `main.qml` twice (`leftAxis: true/false`) to provide live analog stick telemetry alongside tabular data.
- **Risks**:
  - No clamping of axis values; out-of-range values would draw marker outside intended bounds.
  - If `device` shape changes or axis fields are missing, expressions rely on loose `var` typing and may fail at runtime.
- **Study notes**:
  - Good example of purely declarative visualization with `ShapePath`.
  - Theme-aware rendering keeps contrast consistent with host KCM UI.

---

### `sources/desktop/plasma-desktop/kcms/gamecontroller/ui/Table.qml`

- **Purpose**: Provides a styled reusable table widget with synced horizontal/vertical headers and simple text delegates.
- **Important symbols/config**:
  - `property alias model: buttonTable.model` enables external model injection.
  - `property string textRole: "display"` controls which role is shown in delegate text.
  - `TableView` settings disable row/column resizing, selection, and pointer-navigation; enables scrollbars.
  - Delegate: `QQC2.ItemDelegate { text: model[root.textRole] }`.
- **Dependencies**:
  - QML: `QtQuick`, `QtQuick.Controls` (`TableView`, header views, scrollbars).
  - KDE: `Kirigami` theme and corner radius/tint utilities.
  - Requires incoming model roles compatible with header/table expectations.
- **Integration role**: Used in `main.qml` for both button and axis lists, acting as a shared presentation layer for different models.
- **Risks**:
  - `implicitWidth: TableView.view.width` may force full-width delegates per column and could interact oddly with multi-column datasets.
  - Hard-coded `textRole` default `"display"` requires model role alignment; mismatches silently show empty text.
- **Study notes**:
  - Clear separation of data model and table chrome.
  - Theme scoping (`colorSet`, `inherit: false`) avoids accidental parent-theme bleed.

---

### `sources/desktop/plasma-desktop/kcms/gamecontroller/ui/main.qml`

- **Purpose**: Main KCM page for game controller inspection and integration settings; handles device selection, metadata display, live axis visualization, and button/axis tables.
- **Important symbols/config**:
  - Root `KCM.SimpleKCM` with computed `device` from `deviceCombo.currentValue` via `DeviceModel.device(...)`.
  - Top action switch binds `checked` to `kcm.pluginEnabled` and writes back on toggle.
  - `Connections` to `DeviceModel.onDevicesChanged` maintains valid combo selection (`-1`, `0`, or last valid index fallback).
  - `Kirigami.PlaceholderMessage` shown when `DeviceModel.count === 0`.
  - Warning `Kirigami.InlineMessage` shown when plugin disabled but devices exist.
  - Three main data panes: two `PositionWidget`s, `Table` with `ButtonModel`, and `Table` with `AxesProxyModel`.
- **Dependencies**:
  - QML: `QtQuick`, `QtQuick.Layouts`, `QtQuick.Controls`.
  - KDE: `org.kde.kcmutils`, `org.kde.kirigami`.
  - Module: `org.kde.plasma.gamecontroller.kcm` (provides `DeviceModel`, `ButtonModel`, `AxesProxyModel`, likely `kcm` context properties).
  - Localization via `i18nc`/`xi18nc`.
- **Integration role**: Orchestrates all local UI components and backend-provided models; this is the central composition entrypoint for the Game Controller KCM.
- **Risks**:
  - Heavy reliance on backend object contracts (`DeviceModel`, `device` fields, `kcm.pluginEnabled`); API drift would break bindings.
  - `var`-typed computed properties can mask type errors until runtime.
  - No explicit error-state messaging for backend model failures beyond “no controllers found.”
- **Study notes**:
  - Selection-recovery logic in `onDevicesChanged` is a key lifecycle behavior to preserve when refactoring.
  - Layout intentionally balances two telemetry columns (`Layout.preferredWidth: 50`) for buttons vs axes.

