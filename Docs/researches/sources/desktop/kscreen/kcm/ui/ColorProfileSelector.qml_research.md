# Research: sources/desktop/kscreen/kcm/ui/ColorProfileSelector.qml

Source group: `group-010817-e05fb5446389`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kscreen/kcm/ui/ColorProfileSelector.qml`
- **Purpose:** Reusable row control for selecting color profile source (`None`, `ICC profile`, `Built-in`) for an output.
- **Important symbols/config:** `required` inputs (`colorProfileSource`, support flags, `comboboxWidth`), `sourceChanged()` signal, fixed max width and form label wiring, `ComboBox` model with `text/value/available`.
- **Dependencies:** Qt Quick Controls + Kirigami UI, `KScreen.Output.ColorProfileSource` enums.
- **Integration role:** Used by per-output panel for both SDR and HDR profile-source selection; parent listens to `onSourceChanged` and writes back to `element.*ColorProfileSource`.
- **Risks/study notes:** Disabled options remain visible (delegate `enabled` only). `currentIndex` is initialized once (`Component.onCompleted`) and not rebound, so external source changes after creation may not resync selection.

## FILE: `sources/desktop/kscreen/kcm/ui/IccSelector.qml`
- **Purpose:** Input + file picker for ICC profile path.
- **Important symbols/config:** `iccProfilePath` required prop, `pathChanged()` signal, `ActionTextField` clear action, button-triggered dynamic `FileDialog` (`incubateObject(root)`), `nameFilters` for `*.icc/*.icm`.
- **Dependencies:** Qt `FileDialog`, `StandardPaths`, Kirigami actions, JS `URL` for path conversion.
- **Integration role:** Used in output settings for SDR ICC and HDR ICC paths; parent writes to `element.iccProfilePath` / `element.hdrIccProfilePath`.
- **Risks/study notes:** Both `onTextChanged` and `onTextEdited` emit updates, which may duplicate notifications. `incubateObject(root)` assumes a `root` object in surrounding context. URL-to-path logic includes Windows drive-letter handling; cross-platform path edge cases are concentrated there.

## FILE: `sources/desktop/kscreen/kcm/ui/Orientation.qml`
- **Purpose:** UI for auto-rotation policy and manual rotation selection.
- **Important symbols/config:** Capability gating via `KScreen.Output.Capability.AutoRotation`, auto/manual radio buttons, tablet-mode checkbox, manual rotation row with four `RotationButton`s.
- **Dependencies:** `element` model fields (`capabilities`, `autoRotate`), `kcm.tabletModeAvailable`, `KScreen.Output.AutoRotatePolicy`.
- **Integration role:** Embedded in per-output settings panel; controls rotation policy and manual rotation values.
- **Risks/study notes:** Toggle handlers switch policies by current enum state; correctness depends on stable enum semantics. `orientation.enabled` logic mixes boolean/enum truthiness (`!element.autoRotate`), so enum value choices (e.g., `Never == 0`) are important to behavior.

## FILE: `sources/desktop/kscreen/kcm/ui/Output.qml`
- **Purpose:** Visual/interactive representation of one display in arrangement view (size, position, rotation, dragging, replica quick switch).
- **Important symbols/config:** `isSelected` z-layering, geometry mapping (`relativeFactor`, offsets), orientation “taskbar” hint, rotation states (`rot0/90/180/270`), `TapHandler` + `DragHandler`, replica `ToolButton`.
- **Dependencies:** Parent `screen` object (`resetTotalSize`, offsets/factor), `root.selectedOutput`, `model` roles (`position`, `size`, `rotation`, replicas, normalizedPosition, etc.).
- **Integration role:** Delegate in `ScreenView` repeater; mutates output model position/interactive state during rearrangement.
- **Risks/study notes:** Uses rotation magic values (`1/2/4/8`) in state conditions, tightly coupled to backend enum encoding. Visibility excludes replicated outputs (`replicationSourceIndex === 0`), which affects arrangement expectations. Drag math depends on accurate normalization from `screen`.

## FILE: `sources/desktop/kscreen/kcm/ui/OutputPanel.qml`
- **Purpose:** Main per-display configuration form (enablement, resolution, scale, refresh, VRR, color/HDR, brightness, sharpness, replication, etc.).
- **Important symbols/config:** Capability-driven visibility across many controls; derived state `hdrAvailable`, `hdrActive`, and `colorProfileSource`; paired slider/spinbox patterns; multiple enum-backed combo models; SDR/HDR split profile and ICC controls.
- **Dependencies:** `element` output model API, `kcm` feature flags/capabilities, `KScreen.Output` enums, reusable subcomponents (`Orientation`, `ColorProfileSelector`, `IccSelector`).
- **Integration role:** Instantiated by `Panel.qml` per output; primary bridge from UI controls to mutable output settings.
- **Risks/study notes:** Very high coupling to backend roles/capabilities and enum values. Some combo `currentIndex` values are one-time initialized rather than continuously rebound, so dynamic model/value changes can desync. Conditional logic for HDR/SDR and color tradeoffs is complex and likely regression-prone.

## FILE: `sources/desktop/kscreen/kcm/ui/Panel.qml`
- **Purpose:** Container for selected output’s `OutputPanel` plus shared global display settings.
- **Important symbols/config:** `StackLayout` keyed by `selectedOutput`; repeater over `kcm.outputModel`; Qt 6.5 add/remove workaround rebinding `currentIndex`; global scale controls; X11 scaling mode radio group; tearing checkbox; info message for non-25% scale steps.
- **Dependencies:** `kcm` global settings (`perOutputScaling`, `globalScale`, `xwaylandClientsScale*`, `tearing*`), `enabledOutputs` proxy model.
- **Integration role:** Used by main KCM page as the lower settings pane.
- **Risks/study notes:** Relies on `selectedOutput` staying valid as model changes. Global scale warning visibility is driven from spinbox edit path; external changes may not always mirror message state.

## FILE: `sources/desktop/kscreen/kcm/ui/RotationButton.qml`
- **Purpose:** Single rotation option button with icon rotation and accessible tooltip/name.
- **Important symbols/config:** Input `value` (0/90/180/270), mapped `outputRotation`, `checkable` state bound to `element.rotation`, click guard to avoid redundant writes, `screen.resetTotalSize()` on change.
- **Dependencies:** `KScreen.Output` rotation enums, surrounding context variables `element` and `screen`.
- **Integration role:** Used by `Orientation.qml` inside a button group for manual orientation selection.
- **Risks/study notes:** Enum mapping is done in `Component.onCompleted`; any nonstandard `value` falls back to “No Rotation.” Depends on implicit globals (`element`, `screen`) from parent scope.

## FILE: `sources/desktop/kscreen/kcm/ui/ScreenView.qml`
- **Purpose:** Scrollable display-layout canvas that scales/centers outputs and optionally enables drag-edit mode.
- **Important symbols/config:** `resetTotalSize()` via `kcm.normalizeScreen()`, computed `relativeFactor`, `xOffset/yOffset`, instructional heading shown only in interactive mode.
- **Dependencies:** `kcm.outputModel` and `kcm.normalizeScreen()`, `Output` delegate component, container dimensions.
- **Integration role:** Embedded in main UI’s arrangement area; hosts all `Output.qml` delegates.
- **Risks/study notes:** Scale calculations divide by view dimensions; transient zero-size states during layout changes are potential edge conditions. Correctness depends on backend normalization contract.

## FILE: `sources/desktop/kscreen/kcm/ui/main.qml`
- **Purpose:** Top-level KCM page orchestration: output selection, arrangement editing, per-output/global panels, status/error messaging, and apply/revert flow.
- **Important symbols/config:** Initial selection via `firstEnabledDisplayIndex()`, Identify Screens action, revert confirmation dialog with 15s countdown timer, `Connections` handlers for backend events/errors, reorder-priority dialog using filtered/sorted proxy model, navigation tab strip, expandable arrangement view.
- **Dependencies:** `KCM.AbstractKCM`, `kcm` backend signals/methods/flags, `KScreen` invalid-config reasons, child components (`ScreenView`, `Panel`).
- **Integration role:** Root composition point tying backend state machine to all UI subcomponents.
- **Risks/study notes:** Many asynchronous state transitions (output hotplug, save/revert, backend errors) handled in QML signal callbacks; race/order issues are plausible. Revert workflow explicitly disables popup autoclose and keyboard handling, indicating prior UX/safety issues around accidental acceptance.

