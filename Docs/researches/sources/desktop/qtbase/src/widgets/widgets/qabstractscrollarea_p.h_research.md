# Research: sources/desktop/qtbase/src/widgets/widgets/qabstractscrollarea_p.h

Source group: `group-014856-58a3a67902d4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/widgets/widgets/qabstractbutton.cpp`
- **Purpose:** Implements `QAbstractButton` core behavior: press/release/click/toggle state machine, auto-repeat, auto-exclusive/group logic, keyboard/mouse handling, focus navigation, and signal emission.
- **Important symbols/config:** `QAbstractButtonPrivate` fields (`checkable`, `checked`, `autoRepeat`, `autoExclusive`, `down`, timers), `queryButtonList()`, `queryCheckedButton()`, `notifyChecked()`, `moveFocus()`, `click()`, `emitPressed/Released/Clicked/Toggled()`. Uses `AUTO_REPEAT_DELAY/INTERVAL`, `QT_CONFIG(buttongroup|itemviews|accessibility)`, `QT_NO_SHORTCUT`.
- **Dependencies:** `QButtonGroup`/private API, `QApplication` focus APIs, `QStyle` hints/pixel metrics, `QPlatformTheme::ButtonPressKeys`, accessibility events, optional `QAbstractItemView` parent-viewport hack.
- **Integration role:** Shared behavioral engine for `QPushButton`, `QToolButton`, `QCheckBox`, `QRadioButton`; central for consistent widget interaction semantics.
- **Risks:** Heavy reentrancy from emitted signals; mitigated via `QPointer` guards but still subtle for subclass overrides. Exclusive-group uncheck prevention can surprise callers. Disabled buttons intentionally swallow mouse/context events (non-standard vs generic widgets).
- **Study notes:** Compare activation paths (`click()`, `animateClick()`, shortcut event, mouse release, key release, timer repeat). Track `blockRefresh` usage to understand repaint/check-state callbacks ordering.

### `sources/desktop/qtbase/src/widgets/widgets/qabstractbutton.h`
- **Purpose:** Public abstract API contract for buttons with text/icon/check/toggle and interaction signals.
- **Important symbols/config:** `Q_PROPERTY` set (text/icon/iconSize/shortcut/checkable/checked/autoRepeat/autoExclusive/down), slots (`animateClick`, `click`, `toggle`, `setChecked`), pure virtual `paintEvent`.
- **Dependencies:** `QWidget`, `QIcon`, `QKeySequence` behind `QT_NO_SHORTCUT`, optional `QButtonGroup`.
- **Integration role:** Defines subclass extension points (`hitButton`, `checkStateSet`, `nextCheckState`) and event override surface.
- **Risks:** Subclasses must correctly implement painting and possibly state transitions for multi-state controls.
- **Study notes:** Header is small; behavior lives mostly in `qabstractbutton.cpp` + private header.

### `sources/desktop/qtbase/src/widgets/widgets/qabstractbutton_p.h`
- **Purpose:** Internal state/storage and helper methods for `QAbstractButton`.
- **Important symbols/config:** Bitfields for button state, shortcut ID, group pointer, repeat/animate timers, cached `sizeHint`, helper methods for checked-button querying, focus movement, and signal fan-out.
- **Dependencies:** `QWidgetPrivate`, `QBasicTimer`, `QStyle`.
- **Integration role:** Encapsulates non-API mechanics and group/focus internals used by both base class and friends.
- **Risks:** Private API instability across Qt versions; bitfield state interactions are easy to break during refactors.
- **Study notes:** `styleButtonState()` comment hints future Qt7 style-option unification point.

### `sources/desktop/qtbase/src/widgets/widgets/qabstractscrollarea.cpp`
- **Purpose:** Implements scroll-area infrastructure: viewport ownership, scrollbar containers, geometry/layout decisions, event remapping, gesture/scroll handling.
- **Important symbols/config:** `QAbstractScrollAreaPrivate::init()`, `layoutChildren()` + `layoutChildren_helper()`, `replaceScrollBar()`, `_q_hslide/_q_vslide/_q_showOrHideScrollBars`, `contentsOffset()`, `flashScrollBars()`, `setViewportMargins`, `SizeAdjustPolicy`.
- **Dependencies:** `QScrollBar`/private API, `QStyle` hints (`SH_ScrollBar_Transient`, frame-only mode, overlap metrics), `QHeaderView` (itemviews), gestures, optional OpenGL viewport FBO handling.
- **Integration role:** Foundation for `QScrollArea` and item-view-style widgets requiring consistent scrollbars + viewport event funneling.
- **Risks:** Complex geometry path (RTL, overlap, corner widget, headers, transient bars) is regression-prone. `setViewport()` deletes old viewport, so external ownership assumptions break.
- **Study notes:** Event routing is split between widget `event()`, `viewportEvent()`, and a dedicated viewport event filter object; trace all three when debugging.

### `sources/desktop/qtbase/src/widgets/widgets/qabstractscrollarea.h`
- **Purpose:** Public API for scroll-area widgets with pluggable viewport and scrollbar policies.
- **Important symbols/config:** Policies (`verticalScrollBarPolicy`, `horizontalScrollBarPolicy`, `SizeAdjustPolicy`), viewport APIs, corner/scrollbar widget APIs, protected event handlers for viewport semantics.
- **Dependencies:** `QFrame`, `QScrollBar`, `QMargins`; compiled under `QT_CONFIG(scrollarea)`.
- **Integration role:** Contract used by subclasses to implement custom scrolling and painting via `scrollContentsBy()` and `viewportSizeHint()`.
- **Risks:** Subclasses must update scroll ranges/value/layout coherently; otherwise scrollbars desync from content.
- **Study notes:** `Q_PRIVATE_SLOT` hooks expose private scroll callbacks without public slots.

### `sources/desktop/qtbase/src/widgets/widgets/qabstractscrollarea_p.h`
- **Purpose:** Internal data model and helpers for scroll-area behavior.
- **Important symbols/config:** Stores containers, bars, policies, viewport/corner widget, margins, overshoot, size hint cache; includes `QAbstractScrollAreaFilter` forwarding viewport events.
- **Dependencies:** `QFramePrivate`, internal layout engine headers, `QScopedPointer`.
- **Integration role:** Central private coordination for layout and scroll mechanics used by base and derived classes.
- **Risks:** Mutable geometry/caching fields plus reentrant events require strict ordering (`inResize` guard).
- **Study notes:** `defaultSingleStep()` pulls platform theme step distance, linking UI feel to platform configuration.

### `sources/desktop/qtbase/src/widgets/widgets/qabstractslider.cpp`
- **Purpose:** Implements generic integer-range slider engine (value/range/steps/tracking/actions/repeat/key/wheel).
- **Important symbols/config:** `setRange`, `setValue`, `setSliderPosition`, `triggerAction`, `setRepeatAction`, `timerEvent`, `scrollByDelta`, `itemviewChangeSingleStep`; emits `valueChanged`, `sliderMoved`, `actionTriggered`.
- **Dependencies:** `QWidget`, accessibility (`QAccessibleValueChangeEvent`), wheel-line setting, style hint `SH_Slider_StopMouseOverSlider`.
- **Integration role:** Shared logic for `QScrollBar`, `QSlider`, `QDial`.
- **Risks:** Tracking and `blocktracking` ordering can cause subtle signal timing bugs; overflow handling is explicit (`overflowSafeAdd`) and must stay intact.
- **Study notes:** `triggerAction()` is the canonical action-to-value path; direct value mutation bypasses important signal/order semantics.

### `sources/desktop/qtbase/src/widgets/widgets/qabstractslider.h`
- **Purpose:** Public abstract slider interface with properties for range/value/position/appearance/controls.
- **Important symbols/config:** `SliderAction`, `SliderChange`, key public slots (`setValue`, `setRange`, `setOrientation`), protected repeat API (`setRepeatAction`).
- **Dependencies:** `QWidget`, gated by `QT_REQUIRE_CONFIG(abstractslider)`.
- **Integration role:** Defines extension hook `sliderChange()` for visual updates in concrete sliders.
- **Risks:** Consumers may confuse `value` and `sliderPosition` when tracking is disabled.
- **Study notes:** API intentionally separates user interaction state (`sliderDown`) from value state.

### `sources/desktop/qtbase/src/widgets/widgets/qabstractslider_p.h`
- **Purpose:** Internal slider state and helpers.
- **Important symbols/config:** min/max/page/value/position, itemview single-step negotiation, repeat timer/action fields, `bound`, `overflowSafeAdd`, `setAdjustedSliderPosition`, `scrollByDelta`.
- **Dependencies:** `QWidgetPrivate`, `QBasicTimer`, `QStyle`.
- **Integration role:** Encodes behavior details reused by derived widgets without exposing ABI.
- **Risks:** `offset_accumulated` fractional-wheel logic can produce UX regressions if altered.
- **Study notes:** `effectiveSingleStep()` exists to centralize step policy; currently trivial but extension-ready.

### `sources/desktop/qtbase/src/widgets/widgets/qabstractspinbox.cpp`
- **Purpose:** Implements editable spinbox framework with line edit integration, stepping, validation/fixup, auto-repeat acceleration, formatting, and value interpretation.
- **Important symbols/config:** `QAbstractSpinBoxPrivate::init/reset/updateState/interpret/updateEdit/bound/setValue`, event handlers for key/mouse/wheel/focus/timer/context menu, `QSpinBoxValidator`, and global QVariant arithmetic operators (`+`, `-`, `*`, `/`) for int/double/datetime.
- **Dependencies:** `QLineEdit` internals, style hints (`SH_SpinBox_*`), accessibility, optional datetime parser, platform-specific bits (`Q_OS_WASM`, X11 Ctrl+U behavior).
- **Integration role:** Base for `QSpinBox`, `QDoubleSpinBox`, `QDateTimeEdit`; provides generic text/value pipeline and interaction model.
- **Risks:** Many state flags (`pendingEmit`, `cleared`, `ignoreUpdateEdit`, cursor guards) can create hard-to-reason edge cases. Variant-type mismatches log warnings/assert in internal arithmetic/compare paths.
- **Study notes:** Understand three layers: line-edit text changes, validator state, and deferred `interpret()` commit policy (`EmitIfChanged`/`AlwaysEmit`/`NeverEmit`).

### `sources/desktop/qtbase/src/widgets/widgets/qabstractspinbox.h`
- **Purpose:** Public spinbox base API with text-edit + step-control semantics.
- **Important symbols/config:** properties for wrapping/frame/alignment/readOnly/button symbols/special text/keyboard tracking/group separator; enums `StepEnabledFlag`, `ButtonSymbols`, `CorrectionMode`, `StepType`; virtual `validate`, `fixup`, `stepBy`, `stepEnabled`.
- **Dependencies:** `QWidget`, `QValidator`, optional wheel/context menu features.
- **Integration role:** Declares subclass contract for value-domain-specific conversion/stepping.
- **Risks:** Subclasses that override `stepBy`/validation without consistent `stepEnabled` can expose invalid UI affordances.
- **Study notes:** `lineEdit()`/`setLineEdit()` allow custom editor replacement but require validator/focus/menu consistency.

### `sources/desktop/qtbase/src/widgets/widgets/qabstractspinbox_p.h`
- **Purpose:** Private implementation details for generic spinbox logic.
- **Important symbols/config:** internal enums (`EmitPolicy`, `Button` flags), cached text/state/size hints, timers, modifier-based step acceleration, value/prefix/suffix storage, validator bridge.
- **Dependencies:** `QWidgetPrivate`, `QLineEdit`, `QStyleOptionSpinBox`, `QVariant`, `QDateTime`.
- **Integration role:** Supports multiple concrete spinbox types via virtual private methods (`textFromValue`, `valueFromText`, `calculateAdaptiveDecimalStep`).
- **Risks:** Caching and cursor-position management are subtle and tightly coupled to edit text updates.
- **Study notes:** Private virtuals are key for derived private classes in numeric/date/time spinboxes.

### `sources/desktop/qtbase/src/widgets/widgets/qbuttongroup.cpp`
- **Purpose:** Implements non-visual grouping for buttons, including exclusivity and ID mapping.
- **Important symbols/config:** `QButtonGroupPrivate::detectCheckedButton`, `addButton`, `removeButton`, `setExclusive`, `checkedButton`, `setId/id/checkedId`; auto-generated negative IDs start at `-2`.
- **Dependencies:** `QAbstractButtonPrivate` friendship and direct private-field access.
- **Integration role:** Coordination layer used by buttons for mutually exclusive behavior and signal fan-out with integer IDs.
- **Risks:** Group state depends on button private flags; external manual state changes can produce transient inconsistencies if not routed through normal APIs.
- **Study notes:** In exclusive mode, adding a checked button triggers `notifyChecked()` to enforce single selection immediately.

### `sources/desktop/qtbase/src/widgets/widgets/qbuttongroup.h`
- **Purpose:** Public QObject-based API for managing button collections and exclusivity.
- **Important symbols/config:** `exclusive` property, add/remove/buttons lookup, ID mapping methods, rich signal set (`button*` and `id*`).
- **Dependencies:** `QObject`, forward-declared `QAbstractButton`.
- **Integration role:** Public façade over private mapping/list/checked pointer logic.
- **Risks:** `checkedButton()` can be `nullptr`; consumers should not assume one checked item unless initialized accordingly.
- **Study notes:** `friend` declarations tie it tightly to `QAbstractButton` internals.

### `sources/desktop/qtbase/src/widgets/widgets/qbuttongroup_p.h`
- **Purpose:** Private storage for `QButtonGroup`.
- **Important symbols/config:** `buttonList`, `checkedButton` as `QPointer`, `exclusive` default `true`, `QHash<QAbstractButton*, int> mapping`, `detectCheckedButton()`.
- **Dependencies:** `QObjectPrivate`, `QPointer`, `QHash`.
- **Integration role:** Keeps group state resilient to button deletion (`QPointer`) and supports ID lookup.
- **Risks:** Private-only ABI; any internal contract changes affect button/group interaction paths.
- **Study notes:** `detectCheckedButton()` intentionally no-ops when exclusive, preserving invariant that only explicit selection updates checked pointer.

