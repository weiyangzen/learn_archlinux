# Research: sources/desktop/qtbase/src/widgets/widgets/qcalendarwidget.cpp

Source group: `group-014857-146fbbd7f7cd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/widgets/widgets/qcalendarwidget.cpp`
- **Purpose:** Full implementation of `QCalendarWidget` month-view UI: model/view rendering, navigation bar, date selection, keyboard/mouse interaction, and inline text-based date editing.
- **Important symbols/configuration:**  
  - Date-edit parser stack: `QCalendarDateSectionValidator` + day/month/year validators + `QCalendarDateValidator`.  
  - Popup text navigator: `QCalendarTextNavigator` (`QBasicTimer`, delayed accept via `dateEditAcceptDelay`).  
  - View/model pair: `QCalendarModel` (`QAbstractTableModel`) and `QCalendarView` (`QTableView`).  
  - Private controller: `QCalendarWidgetPrivate` owns nav buttons, menus, spinbox, delegate, selection model.  
  - Constants (`RowCount=6`, `ColumnCount=7`, header offsets) shape calendar grid layout behavior.
- **Dependencies:** Heavy Qt Widgets stack (`QTableView`, `QHeaderView`, `QToolButton`, `QSpinBox`, `QMenu`, `QStyledItemDelegate`, style APIs), Qt Core date/calendar APIs (`QDate`, `QCalendar`, `QLocale`), signals/slots, event filters/timers.
- **Integration role:** Central glue between public API (`QCalendarWidget`) and internal UI machinery; emits `selectionChanged`, `clicked`, `activated`, `currentPageChanged`; enforces min/max range and calendar-system conversion.
- **Risks/edge cases:**  
  - Complex date math around `referenceDate()`/cell mapping and historical calendar gaps (explicit Oct 1582 comments).  
  - Locale/calendar switching has known bug note (order-sensitive month naming).  
  - Validator token navigation uses modulo/index transitions; subtle backspace/section-move behavior can regress UX.  
  - Year handling clamps to positive years (`qMax(1, m_year)`), limiting calendars that support negative years.  
  - Manual year-edit overlay + app-wide event filter can be brittle across focus/window edge cases.
- **Study notes:** Trace flow through `_q_slotChangeDate` and `showMonth`; then inspect `QCalendarModel::dateForCell/cellForDate` and `QCalendarTextNavigator::eventFilter` to understand most behavioral corner cases.

### `sources/desktop/qtbase/src/widgets/widgets/qcalendarwidget.h`
- **Purpose:** Public `QCalendarWidget` API contract and Qt property/signal/slot surface.
- **Important symbols/configuration:** Enums `HorizontalHeaderFormat`, `VerticalHeaderFormat`, `SelectionMode`; properties for date range, grid/nav visibility, date edit behavior, first day of week.
- **Dependencies:** `QWidget` base, `QDate`, `QCalendar`, `QTextCharFormat`, Qt meta-object system (`Q_OBJECT`, `Q_PROPERTY`, `Q_PRIVATE_SLOT`).
- **Integration role:** Stable widget-facing interface while implementation details live in private class (`QCalendarWidgetPrivate`).
- **Risks/edge cases:** API depends on private-slot wiring; behavior changes in private implementation can alter contract without header changes.
- **Study notes:** Use as index of user-visible behavior; map each property/slot to matching implementation in `.cpp`.

### `sources/desktop/qtbase/src/widgets/widgets/qcheckbox.cpp`
- **Purpose:** Implementation of `QCheckBox` behavior, rendering, tristate transitions, and state-change signaling.
- **Important symbols/configuration:**  
  - `QCheckBoxPrivate` flags: `tristate`, `noChange`, `hovering`, `publishedState`.  
  - `styleButtonState()` sets `QStyle::State_NoChange/On/Off`.  
  - `setCheckState()` emits modern `checkStateChanged` and deprecated `stateChanged(int)`.
- **Dependencies:** `QAbstractButton` internals, style system (`QStylePainter`, `QStyleOptionButton`), optional accessibility events.
- **Integration role:** Thin specialized button on top of `QAbstractButton`; participates in style/layout/accessibility infrastructure.
- **Risks/edge cases:**  
  - `publishedState` prevents duplicate emissions; incorrect maintenance would break signal semantics.  
  - Tristate cycling (`nextCheckState`) and `noChange` reset path are easy regression points.  
  - Hover state depends on hit-testing + mouse tracking, style-sensitive.
- **Study notes:** Verify signal behavior by comparing `setCheckState`, `checkStateSet`, and `nextCheckState` paths.

### `sources/desktop/qtbase/src/widgets/widgets/qcheckbox.h`
- **Purpose:** Public `QCheckBox` API declaration.
- **Important symbols/configuration:** `tristate` property, `checkState()/setCheckState()`, new `checkStateChanged(Qt::CheckState)` and deprecated `stateChanged(int)`.
- **Dependencies:** Inherits `QAbstractButton`; uses `QStyleOptionButton` in protected init method.
- **Integration role:** Defines override points (`hitButton`, `nextCheckState`, `paintEvent`) for subclass/style extension.
- **Risks/edge cases:** Backward-compat signal deprecation needs caller awareness (6.9+ migration).
- **Study notes:** Header is small; main behavioral details are all in private flags and `.cpp` transitions.

### `sources/desktop/qtbase/src/widgets/widgets/qcombobox.cpp`
- **Purpose:** Large implementation of `QComboBox` including popup container management, model/view binding, editable mode, insertion policies, keyboard/mouse/IME handling, sizing, delegates, and platform-specific popup behavior.
- **Important symbols/configuration:**  
  - Internal popup stack: `QComboBoxPrivateContainer`, `QComboBoxListView`, `QComboBoxPrivateScroller`.  
  - Delegates: `QComboBoxDelegate` (list) and `QComboMenuDelegate` (menu-style popup).  
  - Core private state in `QComboBoxPrivate`: model connections, current/root index, size policies, popup state guards (`hidingPopup`).  
  - Policies/enums materially affecting behavior: insert policy, size adjust policy, label drawing mode, model column, placeholder text.
- **Dependencies:** Broad Qt Widgets/Core/Gui usage: model/view framework, style hints/metrics, completer, accessibility, platform theme/window abstractions, optional effects and Wayland/macOS native paths.
- **Integration role:** Canonical combo widget implementation bridging public API to model/view and style engines; used pervasively, so correctness/perf impact is high.
- **Risks/edge cases:**  
  - Many async/event-order paths (`editingFinished`, completer activation, popup hide timing, mouse release suppression).  
  - Reentrancy/lifetime hazards mitigated via guards (`QPointer`, `qScopeGuard`, `hidingPopup`), but still sensitive.  
  - Geometry logic is complex (screen bounds, popup alignment, scrollbars, style-specific margins).  
  - External model replacement and signal connection management are critical; leaks or stale connections would cause subtle bugs.  
  - Cross-platform branches (macOS native popup, Wayland control geometry) can diverge behavior.
- **Study notes:** Best reading order: `QComboBoxPrivate::init` → model connect/disconnect → `showPopup/hidePopup` geometry path → editable mode (`setLineEdit`, completer hooks) → index/text signal emission flow.

### `sources/desktop/qtbase/src/widgets/widgets/qcombobox.h`
- **Purpose:** Public API surface for `QComboBox`.
- **Important symbols/configuration:** Rich property set (`editable`, `currentText/index/data`, `insertPolicy`, `sizeAdjustPolicy`, `placeholderText`, `modelColumn`, `labelDrawingMode`), model/view mutators, popup control methods.
- **Dependencies:** `QWidget`, item model/delegate abstractions, validator/completer, input-method hooks.
- **Integration role:** Defines high-level behavior contract and extension points (`showPopup/hidePopup`, `initStyleOption`).
- **Risks/edge cases:** API breadth means many combinations (editable + completer + external model + custom delegate) rely on complex internal invariants.
- **Study notes:** Use header enums/properties as a matrix when validating behavior combinations in `.cpp`.

### `sources/desktop/qtbase/src/widgets/widgets/qcombobox_p.h`
- **Purpose:** Private header for `QComboBox` internals (non-API), declaring helper widgets/delegates/container and `QComboBoxPrivate` state/methods.
- **Important symbols/configuration:**  
  - `QComboBoxPrivateContainer` popup frame with timers, scrollers, event filtering.  
  - `QComboMenuDelegate` and `QComboBoxDelegate` rendering/edit behavior.  
  - `QComboBoxPrivate` fields controlling model wiring, popup lifecycle, geometry caches, and policy flags.
- **Dependencies:** Private Qt internals (`qwidget_p.h`, private globals), model/view, style, timers, platform menu (macOS).
- **Integration role:** Encapsulates implementation details behind PIMPL boundary used by `qcombobox.cpp`.
- **Risks/edge cases:** Private API instability is intentional; downstream code must not rely on it. Bitfield flags and connection arrays are compact but error-prone when extending behavior.
- **Study notes:** Treat as structural map of `.cpp`; cross-reference each private method to understand state transitions and ownership/lifetime rules.

