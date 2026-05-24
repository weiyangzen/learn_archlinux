# Research: sources/desktop/plasma-desktop/kcms/tablet/ui/ExternalScreenMapping.qml

Source group: `group-011918-b9ccce4a4760`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/plasma-desktop/kcms/tablet/ui/ActionBinding.qml`
- **Purpose:** Reusable button widget that shows current `KCM.inputSequence` mapping and opens an edit dialog.
- **Important symbols/config:** `name`, `inputSequence`, `supportsPenButton`, `supportsRelativeEvents`, `gotInputSequence`; icon selection via `inputSequence.type`; `text: inputSequence.toString()`.
- **Dependencies:** Qt Quick Controls button; `KCM.InputSequence` enum/types; external `actionDialog` object expected in scope.
- **Integration role:** Used by stylus/pad tabs as the per-action entry point; forwards accepted sequence from dialog to parent via `gotInputSequence`.
- **Risks:** Hard dependency on ambient `actionDialog` id (not passed as property) makes component less self-contained and easier to break if reused in different object trees; connect/disconnect logic is manual and could leak duplicate handlers if lifecycle assumptions change.
- **Study notes:** Track where `ActionDialog` is instantiated (`PadTab.qml`, `StylusTab.qml`) to understand scoping assumptions.

### `sources/desktop/plasma-desktop/kcms/tablet/ui/ActionDialog.qml`
- **Purpose:** Modal editor for selecting/parameterizing one tablet action mapping (disabled, keyboard, relative keyboard, mouse, pen button, scroll, app-defined).
- **Important symbols/config:** `inputSequence`, `supportsPenButton`, `supportsRelativeEvents`, `refreshDialogData()`, `gotInputSequence` on accept, radio-driven `StackLayout` (`index` constants 0..6).
- **Dependencies:** `KCM.inputSequence` methods (`setKeySequence`, `setUpKeySequence`, `setMouseButton`, `setKeyboardModifiers`, etc.); `KeySequenceItem` and `ShortcutPattern`; Kirigami i18n/layout.
- **Integration role:** Central mapping editor invoked from `ActionBinding`; writes directly into mutable `inputSequence` as controls change, then emits final sequence on OK.
- **Risks:** `onToggled` handlers call `refreshDialogData()` repeatedly; if toggles fire during data refresh, subtle UI churn is possible. Radio/index coupling to `StackLayout` is positional and fragile if order changes.
- **Study notes:** Verify `KCM.InputSequence.RelativeKeyboard` support in backend and ensure pen button combo initial value is restored (currently only set on activation; no explicit refresh path shown for pen button value).

### `sources/desktop/plasma-desktop/kcms/tablet/ui/Calibration.qml`
- **Purpose:** Fullscreen pen calibration workflow window with target tapping, confirmation timeout state, and reset/refine flows.
- **Important symbols/config:** Required `device` and `tabletEvents`; embedded `KCM.CalibrationTool`; states `Confirming`/`Testing`; distance cull (`>100`) before accepting tap.
- **Dependencies:** Backend tool callbacks (`onCalibrationCreated`, `onResetFromSaved`), tablet event stream (`onToolDown`, `onToolUp`), Kirigami scene position APIs.
- **Integration role:** Spawned by stylus tab; writes calibration matrix on success and reverts on close if still confirming.
- **Risks:** Quadrant-based target selection plus fixed distance threshold may misclassify on unusual window sizes/scales; closing behavior intentionally reverts in confirming state, which can surprise if user expects partial progress persistence.
- **Study notes:** The UX distinguishes “refine existing” vs “from scratch”; calibration safety guard is mostly in `onClosing` and `CalibrationTool` state machine.

### `sources/desktop/plasma-desktop/kcms/tablet/ui/DisplayTab.qml`
- **Purpose:** Display/output mapping configuration tab (screen selection, orientation, mapped area mode).
- **Important symbols/config:** `settingsRestored()`, `reloadOutputView()`, `outputsCombo`, `outputAreaCombo`, `ExternalScreenMapping` child `mapping`.
- **Dependencies:** `KCM.OutputsModel`, `KCM.OrientationsModel`, device properties (`outputName`, `mapToWorkspace`, `orientation`, `outputArea`, `inputArea`).
- **Integration role:** UI orchestration layer that translates combo choices into mapping widget state and device properties.
- **Risks:** Uses magic mode indices (`0/1/2`) shared with `ExternalScreenMapping`; coupling can break if mode semantics drift. `reloadOutputView()` mixes initialization and mutation.
- **Study notes:** “Follow current screen” special-cases mode to stretch/fill and disables portion mapping for visualization constraints.

### `sources/desktop/plasma-desktop/kcms/tablet/ui/ExternalScreenMapping.qml`
- **Purpose:** Interactive visual mapper for output area and input area with drag/resize handles and connector lines.
- **Important symbols/config:** Modes `stretchToFill`/`fitAspectRatio`/`mapToPortion`; setters `setOutputAreaMode`, `setOutputArea`, `setInputArea`; derived rects `outputAreaSetting`, `inputAreaSetting`; change flags `outputChanged`, `inputChanged`.
- **Dependencies:** Parent context ids `outputsModel` and `outputsCombo` (implicit dependency), local `Output.qml` and `Tablet.qml`, Qt `DragHandler`/`TapHandler`, device size/support flags.
- **Integration role:** Core geometry editor used by `DisplayTab`; pushes normalized rects back into `device.outputArea` and `device.inputArea`.
- **Risks:** Strong reliance on outer-scope ids (`outputsModel`, `outputsCombo`) reduces portability; `screenResizeHandler` sets `inputChanged` (likely should be `outputChanged`) which may route change notifications incorrectly.
- **Study notes:** Uses `Qt.binding(...)` heavily to reattach live bindings after imperative updates; this is a key pattern to preserve behavior.

### `sources/desktop/plasma-desktop/kcms/tablet/ui/MissingPadTab.qml`
- **Purpose:** Fallback pad tab showing no-inputs-found placeholder.
- **Important symbols/config:** `Kirigami.PlaceholderMessage` with “No pad inputs found” plus driver-missing explanation.
- **Dependencies:** Kirigami only.
- **Integration role:** Loaded from `main.qml` when a pad tab is selected but no pad inputs/device are available.
- **Risks:** Informational only; no recovery action link/button.
- **Study notes:** Useful UX branch to keep tab structure stable even without pad capabilities.

### `sources/desktop/plasma-desktop/kcms/tablet/ui/Output.qml`
- **Purpose:** Visual monitor component (screen outline + inner panel) for mapping UI.
- **Important symbols/config:** Required `screenSize`; computed `aspectRatio`, `outputWidth`, `outputHeight`; default child alias to `orientationPanel.children`.
- **Dependencies:** Kirigami theme units/colors; Qt rectangles.
- **Integration role:** Reused inside mapping view to host movable mapped-area overlay.
- **Risks:** `aspectRatio` assumes non-zero `screenSize.height`; if backend ever supplies invalid size, geometry instability occurs.
- **Study notes:** Presentation-only primitive; geometry APIs are consumed by `ExternalScreenMapping`.

### `sources/desktop/plasma-desktop/kcms/tablet/ui/PadTab.qml`
- **Purpose:** Pad controls tab for ring/dial/button action mapping, including per-mode ring mappings and live button highlighting.
- **Important symbols/config:** Repeaters for `tabletPadRingCount`, `tabletPadDialCount`, `tabletPadButtonCount`; mapping calls like `kcm.padRingMapping`/`assignPadRingMapping`; `ActionBinding` with `supportsRelativeEvents` where relevant.
- **Dependencies:** `kcm` mapping API, `KCM.InputSequence`, `tabletEvents` (`onPadButtonReceived`), shared `ActionDialog`.
- **Integration role:** Device-specific binding surface for pad input capabilities.
- **Risks:** Ring logic currently fixed to `numModes[0]`/`currentModes[0]` (not generic across groups, noted by TODO); runtime event path check uses `endsWith(sysName)` heuristic.
- **Study notes:** Default is treated as `ApplicationDefined`; `SettingHighlighter` reflects deviations for Apply-state visibility.

### `sources/desktop/plasma-desktop/kcms/tablet/ui/PressureCurve.qml`
- **Purpose:** Interactive Bézier editor for pen pressure response curve.
- **Important symbols/config:** `controlPoint1/2`, `forceReloadControlPoints()`, `ControlCircle` drag handlers, curve rendering via `ShapePath` + `PathCubic`.
- **Dependencies:** Kirigami theme and `kcm.defaultsIndicatorsVisible` for default-state color behavior.
- **Integration role:** Embedded in stylus tab to edit serialized pressure curve values.
- **Risks:** Drag bounds enforce strict interior checks (`>`/`<`), so exact-edge positions are not settable; mutable `point` edits rely on QML value semantics and explicit setter callbacks.
- **Study notes:** Coordinate system inversion on Y-axis is intentional; preserve comments and logic when refactoring.

### `sources/desktop/plasma-desktop/kcms/tablet/ui/StylusTab.qml`
- **Purpose:** Stylus settings tab: handedness, pen/mouse mode, sync-with-mouse, stylus button mappings, pressure curve/range, calibration launch/reset.
- **Important symbols/config:** `StylusButtonsModel`; `PressureCurve` save/reload pipeline (`kcm.fromSerializedCurve`/`toSerializedCurve`); calibration window lifecycle (`calibrationWindow`, `currentCalibrationSysName`).
- **Dependencies:** `device` capabilities (`supportsLeftHanded`, `supportsPressureRange`, `supportsCalibrationMatrix`, etc.), `tabletEvents` for live button highlighting, `ActionDialog`, `Calibration.qml`.
- **Integration role:** Main per-pen configuration hub and owner of calibration workflow entry point.
- **Risks:** Dynamic window creation depends on component readiness and screen name matching; workaround for QTBUG-129989 is explicit and fragile if behavior changes upstream.
- **Study notes:** `settingsRestored` signal is used as a refresh hook for bindings; ensure this remains wired from `main.qml`.

### `sources/desktop/plasma-desktop/kcms/tablet/ui/Tablet.qml`
- **Purpose:** Visual tablet device component used in mapping UI.
- **Important symbols/config:** Required `outputWidth/outputHeight`; `internalRect` alias exposing drawable panel; decorative side/top elements.
- **Dependencies:** Kirigami theme units/colors.
- **Integration role:** Geometry container for input-area overlay and connector calculations in `ExternalScreenMapping`.
- **Risks:** Purely visual but geometry is consumed externally; any layout change can break line mapping assumptions.
- **Study notes:** Complements `Output.qml`; both share similar framed-rectangle visual language.

### `sources/desktop/plasma-desktop/kcms/tablet/ui/Tester.qml`
- **Purpose:** Standalone tablet event tester window with drawing area and event log.
- **Important symbols/config:** Required `tabletEvents`; handlers for stylus down/up/motion, pad button, dial delta; `insideDrawingSquare()`, `scrollLogToBottom()`, clear action.
- **Dependencies:** `TabletEvents` signal contract; QML `Shape`/`PathPolyline` for drawn stroke.
- **Integration role:** Opened from KCM action for diagnostics and quick functional verification.
- **Risks:** Motion logging appends every event (can grow large quickly); drawing only records when pointer is inside square and tool is down, so boundary transitions may appear discontinuous.
- **Study notes:** `Component.onCompleted: width = 730` is a workaround for declarative sizing issue noted in comment.

### `sources/desktop/plasma-desktop/kcms/tablet/ui/main.qml`
- **Purpose:** KCM entrypoint composing device selection, tab navigation (Display/Pen/Pad), tester action, and conditional placeholder/warnings.
- **Important symbols/config:** `SimpleKCM`; `device`/`padDevice`; `combo.reload()` selection logic; `Kirigami.NavigationTabBar` actions; `Loader` + `TabletEvents`.
- **Dependencies:** `kcm.tabletsModel`, `kcm` signals (`settingsRestored`), child components (`DisplayTab`, `StylusTab`, `PadTab`, `MissingPadTab`, `Tester.qml`).
- **Integration role:** Top-level coordinator connecting backend model changes to tab content and shared event stream.
- **Risks:** `cancelCalibration()` references `root.calibrationWindowOpen`/`calibrationWindow`/`currentCalibrationSysName` that are defined in `StylusTab`, not in this root scope, suggesting a likely stale/invalid cross-scope reference.
- **Study notes:** Tab selection intentionally prefers Display when pen exists, Pad when only pad exists; display tab forces `reloadOutputView()` to repair visual sync after tab switching.

