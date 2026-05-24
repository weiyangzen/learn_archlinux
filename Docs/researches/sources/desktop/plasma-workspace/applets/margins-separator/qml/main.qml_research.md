# Research: sources/desktop/plasma-workspace/applets/margins-separator/qml/main.qml

Source group: `group-012453-1b919b3b001f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/applets/margins-separator/qml/main.qml`

### Purpose
Defines a minimal `PlasmoidItem` used as a **margin/separator applet** in Plasma panels/containments. It mostly occupies 1px space in normal mode, and expands to a visible/editable handle size in edit mode.

### Important symbols and configuration
- `readonly property bool isVertical`  
  Computes orientation from `Plasmoid.formFactor === PlasmaCore.Types.Vertical`.
- `Layout.minimumWidth/Height`, `preferred*`, `maximum*`  
  Lock size to either:
  - `1` pixel-like separator during normal use, or
  - `Kirigami.Units.gridUnit` when in edit mode on the relevant axis.
- `Plasmoid.constraintHints: Plasmoid.MarginAreasSeparator`  
  Declares special layout behavior as a margin-area separator.
- `preferredRepresentation: fullRepresentation`  
  Uses full representation directly.
- `Loader` with `active: Plasmoid.containment.corona.editMode`  
  Only shows visual line asset in edit mode.
- `KSvg.SvgItem` (`imagePath: "widgets/line"`, `elementId` orientation-dependent)  
  Draws either `vertical-line` or `horizontal-line`.

### Dependencies
- Qt/QML: `QtQuick`, `QtQuick.Layouts`
- Plasma APIs: `org.kde.plasma.plasmoid`, `org.kde.plasma.core`
- KDE UI units: `org.kde.kirigami`
- SVG rendering: `org.kde.ksvg`

### Integration role
Acts as a structural spacer/separator inside Plasma containment layouts, especially panel margin management. Its `constraintHints` and strict layout sizing indicate it is intended to influence container geometry more than provide rich UI.

### Risks / edge considerations
- Hard dependency on `Plasmoid.containment.corona.editMode`; if containment/corona context is absent or changes API shape, behavior could degrade.
- Uses 1px-style dimensions; visual clarity can vary with scaling/high DPI if assets/themes differ.
- Separator line is invisible outside edit mode by design, which may confuse debugging if expecting persistent visuals.

### Study notes
- Good example of “layout-semantic” applet: geometry + hints first, rendering second.
- `Loader.active` is used for cheap conditional instantiation (no SVG item when not editing).
- Orientation is consistently propagated to both geometry and SVG `elementId`, reducing mismatch risk.

