# Research: sources/desktop/plasma-desktop/desktoppackage/contents/configuration/panelconfiguration/PanelRepresentation.qml

Source group: `group-011785-d39df95ee18f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `PanelRepresentation.qml`

**Purpose**
- Provides a compact, interactive visual preview of panel behaviors in Plasma panel configuration UI.
- Simulates panel state variants (position, floating/sunken/adaptive/translucent modes, visibility) plus window interaction states (maximize, dodge/hide).

**Important symbols / configuration**
- Core state props: `alignment`, `isVertical/isHorizontal`, `panelVisible`, `windowVisible`, `panelReservesSpace`, `floatingGap`, `fillAvailable`.
- Derived edge flags: `isTop/isBottom/isLeft/isRight` from `alignment`.
- Style/behavior toggles: `translucentPanel`, `sunkenPanel`, `adaptivePanel`, `visibleApplet`, `floatingApplet`.
- Interaction/selection: `checked`, `iconAndLabelsShouldlookSelected`, `clicked()` signal.
- Behavior methods:
  - `maximizeWindow()` -> starts `maximizeAnimation`, resets hide/move animations.
  - `hidePanel()` -> runs sunken/hide sequence (`hidePanel` animation) and resets maximize/window-over-panel state.
  - `dodgePanel()` -> animates window over panel and delayed hide (`hidePanelLater` timer).
- Animations:
  - `SequentialAnimation on panelImage.sunkenValue` (`hidePanel`, `showPanel`).
  - `SequentialAnimation/NumberAnimation` on `window.maximized` and `window.windowOverPanel`.

**Dependencies**
- QtQuick + QtQuick.Layouts.
- KDE UI libs: `org.kde.plasma.components` (`ToolTip`), `org.kde.plasma.extras` (`Highlight`), `org.kde.kirigami` (theme, units, icon).
- Relies on runtime theme metrics (`Kirigami.Units`, `Kirigami.Theme`) and `Screen.width`.

**Integration role**
- Acts as a reusable representation widget in panel configuration screens, likely driven externally by config/state bindings.
- Emits `clicked()` for parent-level selection/action.
- Visualizes effects of panel config options before applying or while editing.

**Risks / edge cases**
- Naming collision risk: function `hidePanel()` and animation id `hidePanel` share name; readable in QML scopes but confusing and maintenance-prone.
- Several geometry expressions depend on booleans implicitly cast to numbers (`root.isLeft * panelImage.width`), easy to misread/break.
- `screenHeight` uses `screenRect.height` binding; if consumed externally, may be non-obvious timing.
- `LayoutMirroring.enabled: false` intentionally bypasses RTL mirroring; correct for physical-edge preview, but must stay aligned with real panel placement logic.

**Study notes**
- This file is mostly a state-to-visual mapping/animation demo, not the actual panel layout engine.
- Good entry points for behavior tracing: `maximizeWindow()`, `hidePanel()`, `dodgePanel()`, and `window`/`panelImage` animation blocks.
- Check callers for which properties are bound at runtime (`mainIconSource`, `alignment`, visibility toggles).

---

## `Ruler.qml`

**Purpose**
- Implements draggable ruler/handles used to edit panel `offset`, `minimumLength`, and `maximumLength` in panel configuration.
- Handles alignment-aware coordinate semantics (left/right/center and vertical/horizontal modes).

**Important symbols / configuration**
- Aliases exposing editable values:
  - `offset -> offsetHandle.value`
  - `minimumLength -> rightMinimumLengthHandle.value`
  - `maximumLength -> rightMaximumLengthHandle.value`
- Orientation: `isHorizontal` derived from `prefix` (`north`/`south`).
- Tooltip text props `maximumText`, `minimumText` with orientation-sensitive i18n strings.
- Initialization/sync:
  - `Component.onCompleted` seeds handle values from `panel`.
  - `onMinimumLengthChanged` / `onMaximumLengthChanged` mirror right/left paired handles.
- Alignment-change safeguard:
  - `Connections { target: panel; onAlignmentChanged: offset = 0 }` avoids invalid shifted states.
- Main logic in `offsetHandle.onPositionChanged`:
  - Center snap around midpoint (`abs(...) < 5`) sets `panel.alignment = Qt.AlignCenter`.
  - Converts min/max semantics when switching center <-> side alignment (doubling/halving distances).
  - Updates `panel.offset` with alignment-dependent formulas.
- Constraint logic:
  - `minimumPosition`/`maximumPosition` formulas on each handle prevent dragging into off-screen/invalid geometry.
  - Enforces minimum panel size via `Kirigami.Units.gridUnit * 3` spacing from offset handle.

**Dependencies**
- QtQuick.
- `org.kde.kirigami` for units.
- `org.kde.ksvg` for frame/graphic assets.
- `org.kde.plasma.shell.panel` (`panel` object semantics).
- Custom sibling component `SliderHandle.qml`.

**Integration role**
- Central geometry editor control inside panel config dialog (`dialogRoot`, `panel`, and `prefix` are expected outer context).
- Writes directly to live `panel` properties (`alignment`, `offset`, `minimumLength`, `maximumLength`), so UI gestures mutate real config state.

**Risks / edge cases**
- Heavy dependence on external context objects (`panel`, `dialogRoot`, `prefix`) not declared locally; fragile if embedding contract changes.
- Center/side conversion math is nontrivial and duplicated in branches; regression risk when adjusting formulas.
- Snap threshold hard-coded (`5` px-equivalent); may feel inconsistent across DPI/scales.
- Constraint logic correctness depends on synchronized left/right handles and current panel dimensions.

**Study notes**
- Read with `SliderHandle.qml` together; `Ruler` defines policy/constraints while `SliderHandle` handles coordinate/value transforms.
- Key behavior to test manually: switch alignment near center and then drag min/max handles at edges.

---

## `SliderHandle.qml`

**Purpose**
- Reusable draggable handle component for panel ruler controls.
- Converts between handle screen position (`x/y`) and logical value (`offset`-relative length/position) across multiple alignment modes.

**Important symbols / configuration**
- Visual identity from SVG: `imagePath: "widgets/containment-controls"`, `elementId: parent.prefix + '-' + graphicElementName`.
- Core props:
  - `value` (logical measure), `offset` (origin shift), `alignment`, `minimumPosition`, `maximumPosition`, `description`.
  - `hasEverBeenMoved` gate used by parent logic (e.g., to avoid early side effects).
- Position sync:
  - `syncPos()` maps `value -> x/y` for vertical/horizontal and right/left/center variants.
  - Bound to `onValueChanged`, `onOffsetChanged`, `onAlignmentChanged`, and parent size changes.
- Input behavior (`MouseArea`):
  - Drag constrained by `minimumPosition`/`maximumPosition`.
  - Keyboard support: arrows move by computed step, `Shift` for fine movement, `Enter/Return/Space` triggers reset.
  - `onDoubleClicked` resets via `defaultPosition()`.
- Value update path:
  - `changePosition()` maps `x/y -> value`, including center snap-to-zero threshold (`abs(value) < 5`).

**Dependencies**
- QtQuick.
- KDE: `PlasmaExtras.Highlight`, `Kirigami`, `KSvg`, `PC3.ToolTip`.
- Panel config context via external `dialogRoot` and `panel`.

**Integration role**
- Low-level interaction primitive consumed by `Ruler.qml` for offset/min/max controls.
- Encapsulates accessibility/keyboard/mouse interactions so higher-level ruler logic can focus on constraints and panel semantics.

**Risks / edge cases**
- Relies on undeclared external ids (`dialogRoot`, `panel`, `parent.prefix`): strict integration contract required.
- Complex alignment bitmask logic (`alignment === Qt.AlignRight` vs `alignment & Qt.AlignRight`) can be error-prone.
- Typo in comment (`silder`) is harmless but signals legacy code quality around documentation.
- Step size `ceil((max-min)/20)` can become coarse on large ranges; precision depends on shift-modifier usage.

**Study notes**
- Treat this file as bidirectional coordinate transformer + input handler.
- For debugging, inspect `syncPos()` and `changePosition()` as inverse mappings; mismatches here cause handle drift/jump.
- Accessibility is present (tooltip + keyboard + focus highlight), so behavior changes should preserve those paths.

