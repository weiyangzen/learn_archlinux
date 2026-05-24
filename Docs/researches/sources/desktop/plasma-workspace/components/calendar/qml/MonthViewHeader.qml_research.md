# Research: sources/desktop/plasma-workspace/components/calendar/qml/MonthViewHeader.qml

Source group: `group-012493-47a19ca09410`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/plasma-workspace/components/calendar/qml/DayDelegate.qml`

- **Purpose**
  - Reusable calendar cell delegate for day/month/year grids, with behavior keyed by `dateMatchingPrecision` (year-only, year+month, full date).
  - Handles visual states (today, selected, hovered, focused), event indicators, labels/sub-labels, accessibility metadata, and click/keyboard activation.

- **Important symbols / configuration**
  - Required inputs: `index`, `model`, `isCurrent`, `yearNumber`, `dateMatchingPrecision`, `dayModel`.
  - Derived date logic: `thisDate`, `today`, `selected` compare at precision level.
  - Adaptive sizing: `mainLabelFontPixelSize`, `eventIndicatorsRowSize`, `subDayLabelFontPixelSize`.
  - `objectName` encodes date parts (`calendarCell-...`) for UI testing/automation.
  - Event dot logic: `model.eventCount`; `DelegateModel` rooted to current day via `rootIndex = modelIndex(dayStyle.index)`.

- **Dependencies**
  - QtQuick, Kirigami, KSvg, PlasmaComponents, PlasmaExtras, PlasmaCalendar.
  - Uses external `root` context properties (`today`, `currentDate`, `todayAuxilliaryText`) supplied by parent view.

- **Integration role**
  - Instantiated by `DaysCalendar.qml` grid repeater for all calendar levels.
  - Provides the per-cell rendering contract expected by month/year/decade views.

- **Risks / caveats**
  - Heavy per-cell `Loader` usage (focus frame, highlight, sublabel, indicators) can affect large-grid performance, though partially mitigated via `active`/`asynchronous`.
  - Implicit dependency on `root` object shape is brittle if reused outside current hierarchy.
  - `todayAuxilliaryText` spelling (`Auxilliary`) is nonstandard but internally consistent.

- **Study notes**
  - Precision-gated comparisons are central: same component serves three view granularities.
  - Event indicator overflow behavior (`> maxDots` becomes bar) is a key UX detail.

---

## `sources/desktop/plasma-workspace/components/calendar/qml/DaysCalendar.qml`

- **Purpose**
  - Grid container that renders weekday headers, optional week numbers, and a matrix of `DayDelegate` cells.
  - Emits `activated(index, date, item)` when a cell is selected/clicked.

- **Important symbols / configuration**
  - Layout inputs: `rows`, `columns`, `borderWidth`, `showWeekNumbers`.
  - Models: `dayOfWeekHeaderModel`, `gridModel`; optional `backend` for week numbers and first-day-of-week.
  - Computed geometry: `cellWidth`, `cellHeight`.
  - Keyboard behavior: Enter/Space activation, directional focus movement across cells.

- **Dependencies**
  - QtQuick, Kirigami, PlasmaComponents, PlasmaCalendar.
  - Strong coupling to `DayDelegate.qml` API and to `PlasmaComponents.SwipeView.isCurrentItem` check.

- **Integration role**
  - Used as delegate content in each `InfiniteList` page (day view month grid, year view month grid, decade view year grid).
  - Normalizes interaction semantics across all calendar levels.

- **Risks / caveats**
  - `cellWidth` references `swipeView.width` and `viewHeader.heading.height` from outer context; reuse outside `MonthView` hierarchy may break.
  - Keyboard navigation assumes complete rectangular population and stable repeater indices.

- **Study notes**
  - Weekday label order is computed from backend `firstDayOfWeek`, not locale default alone.
  - `daysCalendar.activated(index, model, this)` passes row object, not JS `Date`.

---

## `sources/desktop/plasma-workspace/components/calendar/qml/InfiniteList.qml`

- **Purpose**
  - Implements “infinite” vertical paging illusion with a 3-item `ListView` (`previous/current/next`) and snap behavior.
  - Manages date transitions for day, year, and decade modes.

- **Important symbols / configuration**
  - Required: `backend` (`PlasmaCalendar.Calendar`), `viewType` enum (`DayView`, `YearView`, `DecadeView`).
  - Control flags: `changeDate`, `dragHandled`.
  - Core functions: `handleDateChange`, `handleDrag`, `previousView`, `nextView`, `resetViewPosition`, `finishChangeIfNeeded`.
  - Alternative edge models:
    - Day view: `previousAlternativeBackend` / `nextAlternativeBackend` with derived `daysModel`.
    - Decade view: `previousYearModel` / `nextYearModel` `ListModel`s updated by `updateDecadeOverview`.

- **Dependencies**
  - QtQuick, Kirigami, PlasmaCalendar.
  - Expects delegates like `DaysCalendar` to expose `cellHeight/cellWidth` and focusable repeater items.

- **Integration role**
  - Core scroll/navigation engine under `MonthView` for all three calendar levels.
  - Keeps edge pages consistent during animation so outgoing/incoming views show correct adjacent periods.

- **Risks / caveats**
  - State complexity around drag vs wheel/button transitions; regression risk in rapid input sequences.
  - `changeDate` startup gate is subtle and easy to mis-handle if behavior is modified.
  - Alternative backend loaders depend on timely `Loader.Ready`; null windows possible if accessed too early.

- **Study notes**
  - `onAtYEndChanged`/`onAtYBeginningChanged` are the authoritative date-change triggers.
  - Re-centering to index `1` after each transition is the main infinite-scroll trick.

---

## `sources/desktop/plasma-workspace/components/calendar/qml/MonthView.qml`

- **Purpose**
  - Top-level calendar composition: header + swipeable views (days/months/years), data backend, selection state, and cross-view navigation.
  - Bridges UI selection with backend date state and plugin-driven auxiliary text.

- **Important symbols / configuration**
  - Backend: internal `PlasmaCalendar.Calendar` (`days:7`, `weeks:6`, locale `firstDayOfWeek`).
  - View switching API: `showMonthView`, `showYearView`, `showDecadeView`, `nextView`, `previousView`, `resetToToday`.
  - Models:
    - `monthModel` (12 months, localized names).
    - `yearModel` (decade block with lead/trail out-of-decade years).
  - Display state: `currentDate`, `todayAuxilliaryText`, `currentDateAuxilliaryText`, `calendarViewDisplayed`.
  - Interaction: wheel-based prev/next, keyboard routing, swipe interactivity lock to avoid orthogonal gesture conflicts.

- **Dependencies**
  - QtQuick, PlasmaComponents, PlasmaCalendar.
  - Uses `MonthViewHeader`, `InfiniteList`, `DaysCalendar`, `DayDelegate`.
  - Optional `eventPluginsManager` integration via `daysModel.setPluginsManager(...)`.

- **Integration role**
  - Central orchestrator wiring all calendar subcomponents and exposing properties used by digital clock applet embedding.
  - Owns source-of-truth backend and feeds per-view alternative models via `InfiniteList`.

- **Risks / caveats**
  - Multiple implicit cross-component bindings (e.g., focus/nav paths, moving-state interlocks) increase maintenance risk.
  - `rowNumber` in day activation is computed but unused (dead code smell).
  - Resize workaround (`currentIndex=-1` bounce) depends on SwipeView implementation detail (explicitly noted in code).

- **Study notes**
  - Day/month/year “views” are implemented as three `InfiniteList`s inside one horizontal `SwipeView`.
  - Backend `onYearChanged` updates both year and decade models; month model year is refreshed there.

---

## `sources/desktop/plasma-workspace/components/calendar/qml/MonthViewHeader.qml`

- **Purpose**
  - Header UI shared between standalone calendar and digital clock embedding, with adaptive layout for date controls, tabs, configure, and pin actions.

- **Important symbols / configuration**
  - Required: `swipeView`, `monthViewRoot`.
  - Mode switch: `isDigitalClock` drives which control group is loaded.
  - Exposed handles: `previousButton`, `todayButton`, `nextButton`, `tabBar`, `heading`, `configureButton`, `pinButton`.
  - Components:
    - `ButtonsGroup`: previous/today/next with labels tied to current calendar level.
    - `DateAndPin`: digital clock configure and keep-open pin toggle.
  - Tabs map directly to MonthView methods: Days/Months/Years.

- **Dependencies**
  - QtQuick, QtQuick.Layouts, QtQuick.Templates, Kirigami, PlasmaComponents, PlasmaExtras.
  - Strong runtime coupling to `MonthView` API (`selectedMonth`, `selectedYear`, navigation methods, `digitalClock`, `eventButton`).

- **Integration role**
  - Provides navigation and mode switching surface for `MonthView`.
  - Handles keyboard focus graph between tabs, navigation buttons, and digital-clock-specific actions.

- **Risks / caveats**
  - Extensive casts `(root.monthViewRoot as MonthView)` create tight coupling and fragile reuse.
  - Focus/key-navigation graph is complex; accessibility regressions possible if any target widget changes visibility/availability.
  - Configure button visibility depends on `digitalClock.internalAction("configure").enabled`; null-safety relies on host contract.

- **Study notes**
  - Header text conditionally includes year when not current year or when not in day view.
  - Uses `Loader` to avoid instantiating irrelevant button groups per mode.

