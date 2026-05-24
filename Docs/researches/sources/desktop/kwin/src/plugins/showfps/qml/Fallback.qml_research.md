# Research: sources/desktop/kwin/src/plugins/showfps/qml/Fallback.qml

Source group: `group-011389-81282136a33b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/src/plugins/showfps/qml/Fallback.qml`

- **Purpose**
  - Minimal fallback UI for the Show FPS effect: displays current/max FPS plus a warning that the effect is not a benchmark.

- **Important symbols/config**
  - `required property QtObject effect`: host must inject an object exposing runtime metrics.
  - Uses `root.effect.paintColor` for text color.
  - Uses `root.effect.fps` and `root.effect.maximumFps` for the metric string.
  - Semi-transparent white background: `color: Qt.rgba(1,1,1,0.5)`.
  - Localized label via `i18nc("@label", "This effect is not a benchmark")`.

- **Dependencies**
  - `QtQuick`, `QtQuick.Layouts`.
  - Implicit localization support for `i18nc` (provided by runtime/KDE integration, not declared in imports).

- **Integration role**
  - Acts as a lightweight rendering path when richer chart UI is unavailable or unsuitable.

- **Risks**
  - Hard dependency on `effect` properties; missing fields will fail at runtime.
  - Color/readability can degrade depending on `paintColor` chosen by backend.

- **Study notes**
  - This file is intentionally simple and is a good reference for the minimum backend contract (`fps`, `maximumFps`, `paintColor`).

---

## FILE: `sources/desktop/kwin/src/plugins/showfps/qml/Main.qml`

- **Purpose**
  - Primary diagnostic dashboard for the Show FPS effect, visualizing current FPS, paint duration history, and paint amount history.

- **Important symbols/config**
  - `required property QtObject effect` with expected fields:
    - `fps`, `maximumFps`, `paintDuration`, `paintAmount`, `paintColor`.
  - `gridColor` derived from `Kirigami.Theme.backgroundColor` with alpha `0.25`.
  - Three `Charts.BarChart` blocks:
    - **FPS bar**: single live value (`effect.fps`), y-range tied to `maximumFps + 10`.
    - **Paint Duration**: history (`HistoryProxySource`, `maximumHistory: 100`, `xRange 0..50` fixed).
    - **Paint Amount**: history with y-min initialized from primary screen pixel count.
  - Shared styling:
    - Semi-transparent white root background.
    - Grid overlay via `ChartControls.GridLines` (minor lines only).
    - Bottom legend for current/max FPS and final benchmark disclaimer label.

- **Dependencies**
  - `QtQuick`, `QtQuick.Controls`, `QtQuick.Layouts`.
  - KDE UI/chart stack: `org.kde.kirigami`, `org.kde.quickcharts`, `org.kde.quickcharts.controls`.
  - `Qt.application.screens[0]` for paint-amount baseline.
  - `i18nc` localization at multiple labels.

- **Integration role**
  - Rich frontend for compositor performance telemetry; consumes live effect metrics and converts them into immediate and short-history visuals.

- **Risks**
  - Assumes `Qt.application.screens[0]` is always valid and representative (multi-screen/edge cases).
  - Fixed history/window parameters (`maximumHistory: 100`, `xRange.to: 50`) may truncate or mislead interpretation if sampling cadence changes.
  - Tight runtime contract with backend `effect` object; schema drift will break bindings.
  - “Not a benchmark” warning is text-only and easy to ignore in automated capture contexts.

- **Study notes**
  - Good example of combining `SingleValueSource` + `HistoryProxySource` for live + historical telemetry in QML.
  - Compare with fallback UI to understand progressive capability: same backend contract, different presentation complexity.

