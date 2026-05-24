# Research: sources/desktop/kwin/src/plugins/outputlocator/qml/OutputLabel.qml

Source group: `group-011365-ec929b76ce15`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/src/plugins/outputlocator/qml/OutputLabel.qml`

### Purpose
QML UI component that renders a monitor/output label card for KWin’s output locator plugin, showing:
- Output/display name
- Current resolution
- Optional scale percentage (when scale != 1)

### Important symbols and configuration
- `Rectangle { id: root }`: container with themed background and text-colored border.
- Public properties:
  - `property string outputName`
  - `property size resolution`
  - `property double scale`
- Theming:
  - `color: Kirigami.Theme.backgroundColor`
  - `border.color: Kirigami.Theme.textColor`, `border.width: 2`
- Sizing:
  - `implicitWidth/implicitHeight` derived from `childrenRect` + padding-like offsets.
- Labels:
  - `displayName` (`PlasmaComponents3.Label`): larger font (`defaultFont.pointSize * 2`), word wrap, centered text.
  - `modeLabel`: centered under `displayName`, text formatted as `WIDTHxHEIGHT` plus `@N%` when scale differs from 1:
    - `Math.round(root.scale * 100.0)`

### Dependencies
- `import QtQuick`
- `import org.kde.plasma.components as PlasmaComponents3`
- `import org.kde.kirigami as Kirigami`

These provide core QML types, Plasma label widgets, and KDE theme/spacing/font units.

### Integration role
Acts as a reusable visual unit in the output locator flow; likely instantiated by higher-level plugin UI code that supplies `outputName`, `resolution`, and `scale` per connected output.

### Risks / edge cases
- No validation/default formatting for missing/invalid `resolution` values (could display `0x0` or undefined-like data if upstream is wrong).
- `scale` formatting is integer percent only; rounding may hide finer precision.
- Layout relies on `childrenRect` and manual `x/y` on first label; long names may still affect card sizing unpredictably depending on parent constraints.
- Uses point-size scaling (`*2`), which may be large on some DPI/theme setups.

### Study notes
- Good example of Kirigami-themed QML with minimal logic and declarative text composition.
- Key behavior is in text expression for mode label and implicit sizing strategy.
- If extending, consider explicit fallback strings and tighter layout constraints for extreme output names/resolutions.

