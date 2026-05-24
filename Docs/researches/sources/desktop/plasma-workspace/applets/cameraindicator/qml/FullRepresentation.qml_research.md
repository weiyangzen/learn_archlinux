# Research: sources/desktop/plasma-workspace/applets/cameraindicator/qml/FullRepresentation.qml

Source group: `group-012433-94e3aa9a5c3f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/plasma-workspace/applets/cameraindicator/qml/FullRepresentation.qml`

**Purpose**
- Defines the applet’s expanded UI (`PlasmaComponents.Page`) for camera status details.
- Adapts presentation by camera count:
  - `0`: centered placeholder message.
  - `1`: centered status message for the single camera.
  - `>1`: scrollable list with one row per camera.

**Important symbols / configuration**
- `implicitWidth/implicitHeight` bind to `root.switchWidth/switchHeight` from `main.qml`.
- `Repeater { model: monitor }` and `ListView { model: monitor }` consume `Monitor.MediaMonitor` as a model.
- Delegate required fields: `display` and `model` (per-node state payload).
- State mapping:
  - Icons: `Running -> camera-on-symbolic`, `Idle -> camera-ready-symbolic`, fallback `camera-off-symbolic`.
  - Subtitles: `Active/Idle/Error/Creating/Suspended/Unknown` via `Monitor.NodeState`.
- i18n usage: `i18nc` for contextualized status strings.

**Dependencies**
- QtQuick primitives.
- KDE UI modules: `org.kde.plasma.components`, `org.kde.plasma.extras`, `org.kde.kirigami`, `org.kde.plasma.plasmoid`.
- PipeWire monitor QML API: `org.kde.pipewire.monitor` (`Monitor.NodeState`, monitor model semantics).

**Integration role**
- Used as `fullRepresentation` of the plasmoid from `main.qml`.
- Relies on parent context properties (`root`, `monitor`, `Plasmoid.icon`, `root.toolTipSubText`) rather than creating its own monitor instance.

**Risks / edge cases**
- Uses `(contentItem as ListView)` casts for `contentWidth`; fragile if `ScrollView` content item type changes.
- Visibility logic splits across three UI paths; regressions possible if `monitor.count` semantics change.
- Single-camera path depends on `display` being non-empty to show “%1 is in use”; otherwise falls back to generic tooltip text.

**Study notes**
- Good example of QML state-driven UI with minimal imperative code.
- `required property` in delegates enforces model contract at runtime, improving robustness.
- `pragma ComponentBehavior: Bound` suggests strict binding behavior expectations across component scope.

---

## FILE: `sources/desktop/plasma-workspace/applets/cameraindicator/qml/main.qml`

**Purpose**
- Root plasmoid definition (`PlasmoidItem`) for camera indicator behavior, icon/status policy, and tooltip text.
- Instantiates camera monitor backend and wires expanded representation.

**Important symbols / configuration**
- Sizing: `switchWidth/switchHeight = Kirigami.Units.gridUnit * 12`.
- `inEmbeddedContainment` checks containment type (`PlasmaCore.Containment.CustomEmbedded`) to alter visibility policy.
- `toolTipSubText` decision tree:
  - Detection unavailable.
  - One/many cameras running (`i18ncp` plural handling).
  - No camera in use.
- `Plasmoid.icon` decision tree:
  - Detection unavailable -> `network-disconnect-symbolic`.
  - Idle-only -> `camera-ready-symbolic`.
  - Running -> `camera-on-symbolic`.
  - None -> `camera-off-symbolic`.
- `Plasmoid.status`:
  - Active when idle/running cameras exist.
  - Hidden in embedded containment when inactive.
  - Passive otherwise.
- Backend object:
  - `Monitor.MediaMonitor { role: Monitor.MediaRole.Camera }`.

**Dependencies**
- QtQuick.
- KDE Plasma/Kirigami modules (`plasmoid`, `core`, `kirigami`).
- PipeWire monitor module (`org.kde.pipewire.monitor`) for camera activity detection.

**Integration role**
- Central controller for applet state and UX signals (icon, status, tooltip).
- Supplies shared `monitor` context consumed by `FullRepresentation.qml`.

**Risks / edge cases**
- If `monitor.detectionAvailable` is false, UI signals disconnect state but no explicit remediation/action affordance.
- Status policy hides passive applet in embedded containment; discoverability may be reduced depending on host UX.
- Correctness depends on monitor counters (`idleCount`, `runningCount`) being consistent with model `count` used in full representation.

**Study notes**
- Clear separation: policy and backend wiring in `main.qml`, detailed rendering in `FullRepresentation.qml`.
- Good localization patterns (`i18nc`, `i18ncp`) for tooltip/status text.
- This file is the best entry point for understanding applet runtime behavior.

