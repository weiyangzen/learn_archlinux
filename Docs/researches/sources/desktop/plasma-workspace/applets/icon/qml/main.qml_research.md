# Research: sources/desktop/plasma-workspace/applets/icon/qml/main.qml

Source group: `group-012442-58575ab99e45`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/applets/icon/qml/main.qml`

### Purpose
Defines the full QML UI for the Plasma “icon” applet: a clickable/keyboard-activatable icon tile with optional label, tooltip, drag-and-drop handling, and a configure action.

### Important symbols and configuration
- `PlasmoidItem` root:
  - `constrained`: true for `Vertical`/`Horizontal` form factors; used to hide text label and let icon fill space.
  - `containsAcceptableDrag`: transient state for drag hover/acceptance visuals and drop gating.
  - `preferredRepresentation: fullRepresentation`, `enabled: Plasmoid.valid`.
- Plasmoid bindings/actions:
  - `Plasmoid.icon`, `Plasmoid.title`, `backgroundHints: NoBackground`.
  - `onActivated` and mouse click both call `Plasmoid.run()`.
  - `contextualActions: Plasmoid.extraActions`.
  - Internal configure action (`"Properties"`, `document-properties`) registered via `Plasmoid.setInternalAction("configure", configureAction)` if not system-immutable.
- External data hook:
  - `onExternalData: root.Plasmoid.url = data` (accepts dropped/shared data into plasmoid URL).
- Input/accessibility:
  - `MouseArea` with keyboard activation (`Space/Enter/Return/Select`) and `Accessible.Button` metadata.
- Drag/drop:
  - `DragDrop.DropArea` uses `Plasmoid.isAcceptableDrag(event)` and `Plasmoid.processDrop(event)`.
- Visuals:
  - `Kirigami.Icon` active when hovered or valid drag is present; opacity dims to `0.6` while `Plasmoid.busy` with animated transition.
  - `PlasmaExtras.ShadowedLabel` for title (hidden in constrained layouts).
  - `PlasmaCore.ToolTipArea` shows title + generic name fallback.

### Dependencies
- Qt/QML: `QtQuick`.
- KDE modules:
  - `org.kde.plasma.plasmoid`
  - `org.kde.plasma.core` (`Types`, `Action`, `ToolTipArea`)
  - `org.kde.plasma.extras` (`ShadowedLabel`)
  - `org.kde.kirigami` (`Icon`, `Units`)
  - `org.kde.draganddrop` (`DropArea`)

### Integration role
This file is the applet’s presentation/controller layer that delegates behavior to backend plasmoid API surface (`run`, `configure`, `extraActions`, drag validation/processing, `url` property). It is a thin UI wrapper around those exposed C++/plugin-side methods/properties.

### Risks / edge cases
- `onExternalData` writes raw `data` to `Plasmoid.url`; correctness/safety depends on backend validation.
- Keyboard handler triggers run but does not explicitly mark key events accepted; potential propagation side effects.
- Drag state relies on `containsAcceptableDrag` toggling; missed leave/drop paths could leave stale hover state (mostly mitigated by reset on drop/leave).
- Configure action visibility depends on immutability state; policy correctness is external.

### Study notes
- Good entry point for understanding plasmoid interaction contracts: find implementations of `Plasmoid.run`, `isAcceptableDrag`, `processDrop`, and `url` handling in the applet backend.
- Form-factor behavior is centralized in `constrained`; test vertical/horizontal/panel placements for label/tooltip UX.
- Accessibility is intentionally set; verify screen-reader output uses `title` and `genericName` as expected.

