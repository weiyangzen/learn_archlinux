# Research: sources/desktop/plasma-desktop/toolboxes/paneltoolbox/contents/ui/main.qml

Source group: `group-012403-597b0dc28661`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-desktop/toolboxes/paneltoolbox/contents/ui/main.qml`

**Purpose**
- Defines the panel toolbox “Configure Panel” button UI/behavior in Plasma.
- Shows the control only in panel edit/configuration contexts and routes activation to the plasmoid `configure` internal action.

**Important symbols and configuration**
- `property bool isVertical: Plasmoid.formFactor === 3`: orientation switch driving geometry/anchors.
- `width` / `height`: adaptive sizing for touch (`Kirigami.Settings.hasTransientTouchInput`) vs pointer environments, with different icon/spacing presets.
- `z: 999`: forces overlay precedence above nearby UI.
- `states`:
  - Edit mode (`Plasmoid.containment.corona.editMode`): visible, semi-transparent unless hovered/configuring.
  - Non-edit mode: hidden with `opacity: 0`.
- `Behavior on opacity` with `OpacityAnimator` (`Kirigami.Units.longDuration`, `Easing.InOutQuad`) for smooth fade.
- `MouseArea`:
  - Enabled only while edit mode or `Plasmoid.userConfiguring`.
  - Click + keyboard (`Space/Enter/Return/Select`) trigger `main.Plasmoid.internalAction("configure").trigger()`.
  - `objectName: "configurePanelButton"` gives stable accessible/test id.
- Accessibility:
  - Explicit `Accessible.name`, `Accessible.description`, `Accessible.role`, and `Accessible.onPressAction`.
- Tooltip:
  - `PlasmaCore.ToolTipArea` bound to configure action text/icon, active on hover.
- `Connections` on `Plasmoid.userConfiguringChanged`:
  - Forces `editMode = true` when configuring begins and hides tooltip to avoid UI overlap.

**Dependencies**
- `QtQuick` for core QML types (`Item`, `State`, `MouseArea`, `Keys`, animation).
- `org.kde.kirigami` for units, icon, and touch-input adaptation.
- `org.kde.plasma.core` for `ToolTipArea`.
- `org.kde.plasma.plasmoid` for `Plasmoid` context (`formFactor`, `internalAction`, containment/corona edit state).

**Integration role**
- Acts as a small interaction bridge between panel editing state and configuration action.
- Couples panel UX state (`editMode`, hover, configuring) with visual affordance (visibility/opacity) and accessible interaction entrypoint.

**Risks / edge considerations**
- Orientation check uses literal `3`; if enum values change, layout logic could break silently.
- Direct chain `Plasmoid.containment.corona...` assumes objects exist; unusual containment lifecycle states may risk null access in some embeddings.
- High `z` may interfere with other overlays if stacking conventions shift.
- Fade-to-0.5 in edit mode may reduce discoverability for low-vision users despite accessibility metadata.

**Study notes**
- This file is primarily UI-state orchestration; core business action is delegated to plasmoid internal action `"configure"`.
- Key behavior hinges on edit/configuration state transitions and orientation-responsive geometry rather than complex logic.

