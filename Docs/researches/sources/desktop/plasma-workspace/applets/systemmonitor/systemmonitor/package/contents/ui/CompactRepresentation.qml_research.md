# Research: sources/desktop/plasma-workspace/applets/systemmonitor/systemmonitor/package/contents/ui/CompactRepresentation.qml

Source group: `group-012476-20daef5aef3a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/applets/systemmonitor/systemmonitor/package/contents/ui/CompactRepresentation.qml`

- **Purpose**: Wraps `Plasmoid.faceController.compactRepresentation` in a `Control` and forwards layout sizing so the compact face participates correctly in Plasma layout switching.
- **Important symbols/config**:
  - `contentItem: Plasmoid.faceController.compactRepresentation`
  - `Layout.*` values mirror `contentItem.Layout.*` plus paddings (all paddings set to `0`)
  - `Binding` sets `compactRepresentation.formFactor` from `Plasmoid.formFactor` (`Horizontal`, `Vertical`, fallback `Planar` mapped to `Faces.SensorFace.*`)
  - `MouseArea.onClicked: root.expanded = !root.expanded` toggles plasmoid expansion state
- **Dependencies**:
  - Qt Quick/Controls/Layout primitives (`Control`, `MouseArea`, `Binding`)
  - Plasma APIs (`org.kde.plasma.plasmoid`, `org.kde.plasma.core`)
  - KSysGuard faces enum (`org.kde.ksysguard.faces`)
- **Integration role**: Acts as the compact representation endpoint referenced by `main.qml` (`compactRepresentation: CompactRepresentation {}`), while keeping face-controller-provided UI and form-factor state in sync.
- **Risks / edge cases**:
  - Assumes `Plasmoid.faceController.compactRepresentation` exists and supports `formFactor`.
  - Uses `root.expanded` from outer context; if context changes, click behavior can break.
- **Study notes**:
  - This file is mostly an adapter layer: layout propagation + form-factor translation + expansion toggle behavior.

### FILE: `sources/desktop/plasma-workspace/applets/systemmonitor/systemmonitor/package/contents/ui/FullRepresentation.qml`

- **Purpose**: Hosts `Plasmoid.faceController.fullRepresentation` and exports layout hints for the full view, including implicit-size fallback.
- **Important symbols/config**:
  - `contentItem: Plasmoid.faceController.fullRepresentation`
  - `Layout.preferredWidth/Height` fallback to `contentItem.implicitWidth/implicitHeight` when explicit preferred size is not positive
  - `Binding` maps `Plasmoid.formFactor` to `Faces.SensorFace` enums as in compact version
  - Empty fullscreen `MouseArea` intentionally consumes touch input (comment notes Qt6/KF6 reevaluation)
- **Dependencies**:
  - Same core Qt/Plasma/KSysGuard stack as compact view
  - Additional imported modules include `QtQuick.Window` and `Qt5Compat.GraphicalEffects` (not directly used in snippet)
- **Integration role**: Provides the full representation object consumed by `main.qml` (`fullRepresentation: FullRepresentation {}`), enabling automatic representation switching and sizing.
- **Risks / edge cases**:
  - Touch-blocking `MouseArea` may suppress parent interactions beyond intended behavior.
  - Potential stale compatibility import (`Qt5Compat.GraphicalEffects`) if no longer needed.
- **Study notes**:
  - Full rep differs from compact mainly in preferred-size fallback logic and deliberate touch-event handling.

### FILE: `sources/desktop/plasma-workspace/applets/systemmonitor/systemmonitor/package/contents/ui/main.qml`

- **Purpose**: Top-level `PlasmoidItem` orchestrating representation switching, title/tooltip data, configuration-required state, and actions.
- **Important symbols/config**:
  - `switchSizeFromSize(formFactor, compactMax, fullMin)` computes switch thresholds:
    - `Planar` => `-1` (disable switching)
    - matching form factor => `1` (effectively always valid without switching)
    - handles `Infinity` / unset maximum and `<=0` minimum via `Kirigami.Units.iconSizes.enormous - 1`
    - returns `Math.max(compactMax, fullMin)`
  - `switchWidth` / `switchHeight` derive from compact/full layout constraints with null-safe access (`?.`, `??`)
  - `preferredRepresentation` forces full view on planar form factor
  - `Plasmoid.title` from `faceController.title` fallback `"System Monitor"`
  - `toolTipSubText` from first total sensor value
  - `Plasmoid.configurationRequired` checks empty sensor config except for specific `faceId` allowlist (`applicationstable`, `processtable`)
  - `Sensors.Sensor totalSensor` binds to `faceController.totalSensors[0]` and `updateRateLimit`
  - Middle-click and contextual action both trigger `Plasmoid.openSystemMonitor()`
- **Dependencies**:
  - Plasma core/plasmoid APIs, Kirigami sizing constants, KSysGuard sensors API
  - Child components: `CompactRepresentation.qml`, `FullRepresentation.qml`
- **Integration role**: Central glue between Plasma shell container behavior and face-controller-provided sensor UI; controls when compact/full representation is shown and when setup is required.
- **Risks / edge cases**:
  - Configuration-required heuristic is tightly coupled to specific `faceId` strings.
  - Switching thresholds depend on layout hints that may be unset/inaccurate in custom faces.
  - Tooltip only reflects first `totalSensors` entry.
- **Study notes**:
  - Key logic to understand first is `switchSizeFromSize`; it defines most runtime behavior for adaptive compact/full transitions.

