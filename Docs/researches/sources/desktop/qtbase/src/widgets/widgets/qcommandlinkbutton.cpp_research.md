# Research: sources/desktop/qtbase/src/widgets/widgets/qcommandlinkbutton.cpp

Source group: `group-014858-2b5c48c202e4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/widgets/widgets/qcommandlinkbutton.cpp`
- **Purpose:** Implements `QCommandLinkButton` behavior and painting (Vista-style command link with title + optional description + icon).
- **Important symbols/config:** `QCommandLinkButtonPrivate` (`description`, `currentColor`, margins/offset helpers), `usingVistaStyle()` hack via `_qt_usingVistaStyle` + `PM_ButtonShiftHorizontal`, `sizeHint()` baseline constants (`135x41`, `135x60`), `descriptionHeight()` via `QTextLayout`.
- **Dependencies:** `QPushButtonPrivate`, `QStylePainter/QStyleOptionButton`, `QTextLayout`, `QStyleSheetStyle` detection on `StyleChange`.
- **Integration role:** Extends `QPushButton` for wizard/dialog choice UIs; uses style standard pixmap `SP_CommandLink`; cooperates with stylesheet/base-style icon behavior.
- **Risks:** Style-detection hack may be brittle; fixed point sizes can mismatch user font scaling; `setDateTimeRange`-like guard patterns don’t apply here, so visual regressions mostly style/theme related; color transition state (`currentColor`) is stateful and style-dependent.
- **Study notes:** Painting intentionally bypasses default text/icon rendering (`option.text=""`, `option.icon=QIcon()`), then draws icon/title/description manually.

## `sources/desktop/qtbase/src/widgets/widgets/qcommandlinkbutton.h`
- **Purpose:** Public API declaration for `QCommandLinkButton`.
- **Important symbols/config:** `Q_PROPERTY(description)`, inherited `flat` re-exposed (`DESIGNABLE false`), overrides for `sizeHint`, `heightForWidth`, `minimumSizeHint`, `initStyleOption`, `event`, `paintEvent`.
- **Dependencies:** `QPushButton` base class; private implementation via `Q_DECLARE_PRIVATE`.
- **Integration role:** Exported widget type under `QtWidgets`; gated by `QT_REQUIRE_CONFIG(commandlinkbutton)`.
- **Risks:** API is small/stable; most risk sits in `.cpp` rendering/style logic.

## `sources/desktop/qtbase/src/widgets/widgets/qdatetimeedit.cpp`
- **Purpose:** Main implementation of `QDateTimeEdit`, `QDateEdit`, `QTimeEdit`, plus internal popup calendar behavior and parser-driven editing.
- **Important symbols/config:** Range APIs (`setMinimum/Maximum*`, `set*Range`), section APIs (`currentSection`, `sectionAt`, selection/navigation), formatting (`setDisplayFormat` with RTL reversal), timezone/calendar APIs (`setTimeZone`, `setCalendar`), parser core `validateAndInterpret()`, stepping core `QDateTimeEditPrivate::stepBy()`, popup class `QCalendarPopup`.
- **Dependencies:** `QAbstractSpinBox` + private internals, `QDateTimeParser` machinery, `QCalendarWidget`, `QStyle`/combo-style drawing for popup mode, `QLocale`, `QTimeZone`.
- **Integration role:** Canonical Qt widget for date/time entry; bridges text parsing, locale/calendar/timezone conversion, range enforcement, keyboard/mouse/wheel interaction, and optional calendar popup.
- **Risks:** High complexity in parser/range/timezone paths (file marked `Qt-Security score:critical reason:data-parser`); DST and timezone conversion can make previously acceptable values invalid; `setDateTimeRange()` has an inline `FIXME` noting inconsistent range checks vs `setMinimum/Maximum*`; cursor/section/cache state machine is sensitive to regressions.
- **Study notes:** Key correctness hotspots are `validateAndInterpret`, `stepBy`, `updateTimeZone`, and `setDisplayFormat` (especially RTL and date-only/time-only mode adjustments).

## `sources/desktop/qtbase/src/widgets/widgets/qdatetimeedit.h`
- **Purpose:** Public API surface for date/time editors.
- **Important symbols/config:** Rich `Q_PROPERTY` set (date/time/value/ranges/sections/display format/popup/timezone), `Section` flags and masks, `timeSpec` deprecation guard (`QT_DEPRECATED_SINCE(6, 10)`), virtual conversion hooks `dateTimeFromText` / `textFromDateTime`.
- **Dependencies:** `QAbstractSpinBox`, `QTimeZone`, `QCalendar`, `QVariant`.
- **Integration role:** Defines extension/customization points and signal contract (`dateTimeChanged`, `dateChanged`, `timeChanged`); base for `QDateEdit` and `QTimeEdit`.
- **Risks:** Subclass overrides of parse/format hooks can break validator assumptions if not kept consistent.

## `sources/desktop/qtbase/src/widgets/widgets/qdatetimeedit_p.h`
- **Purpose:** Private implementation declarations for parser/spinbox integration and calendar popup.
- **Important symbols/config:** `QDateTimeEditPrivate` (inherits `QAbstractSpinBoxPrivate` + `QDateTimeParser`), cache guards/conflict guards, section navigation helpers, popup lifecycle methods, timezone state; `QCalendarPopup` signals (`activated`, `newDateSelected`, `hidingCalendar`, `resetButton`).
- **Dependencies:** private Qt headers (`qabstractspinbox_p.h`, `qdatetimeparser_p.h`), `QCalendarWidget`, `QPointer`.
- **Integration role:** Internal contract used by `.cpp` to unify text parsing, stepping, range logic, and popup UI.
- **Risks:** Private API is version-volatile by design; dual inheritance + mutable caches increase maintenance risk.

## `sources/desktop/qtbase/src/widgets/widgets/qdial.cpp`
- **Purpose:** Implements `QDial` as a circular `QAbstractSlider`.
- **Important symbols/config:** `QDialPrivate::valueFromPoint()` angle-to-value mapping, `bound()` override for wrapping semantics, notch calculations (`notchSize`, `notchTarget`), style init via `initStyleOption`.
- **Dependencies:** `QAbstractSliderPrivate`, style engine (`CC_Dial`), mouse events and trigonometry (`atan2`, `Q_PI`).
- **Integration role:** Provides round-control alternative to linear slider with shared slider signals/behavior.
- **Risks:** Mouse hit-testing is intentionally approximate (comment notes missing proper subcontrol hit test); wrapping math depends on min/max span assumptions.
- **Study notes:** Non-wrapping arc uses a reduced sweep; wrapping uses full circle mapping.

## `sources/desktop/qtbase/src/widgets/widgets/qdial.h`
- **Purpose:** Public API declaration for `QDial`.
- **Important symbols/config:** Properties `wrapping`, `notchSize` (read-only), `notchTarget`, `notchesVisible`; overrides for paint/mouse/size hints; `initStyleOption` for subclass styling.
- **Dependencies:** `QAbstractSlider`.
- **Integration role:** Exposes dial-specific behavior while keeping slider contract.
- **Risks:** Minimal API risk; interaction nuances are mostly in `.cpp`.

## `sources/desktop/qtbase/src/widgets/widgets/qdialogbuttonbox.cpp`
- **Purpose:** Implements `QDialogButtonBox` with platform-specific button ordering, standard-button creation, role-based signals, and dynamic layout updates.
- **Important symbols/config:** `QDialogButtonBoxPrivate::layoutButtons()`, `createButton()`, `createStandardButtons()`, `handleButtonClicked()`, show/hide event-filter routing into `hiddenButtons`, `ensureFirstAcceptIsDefault()`, layout policy from `SH_DialogButtonLayout`.
- **Dependencies:** `QPlatformDialogHelper` (roles/layout templates), `QPlatformTheme` (text/shortcuts), `QStyle`, `QDialog`, layout classes, `QPointer` safety guard during signal emission.
- **Integration role:** Central dialog-action container used by dialogs/message boxes to match platform UX conventions automatically.
- **Risks:** Complex state transitions around hide/show/manual remove/destroy paths; default-button/focus management can produce subtle behavior differences across platforms/styles; role-to-signal mapping correctness is critical.
- **Study notes:** Mac has special modeless layout path when only Action/Help-like roles are present; standard buttons can receive themed icons and shortcuts.

## `sources/desktop/qtbase/src/widgets/widgets/qdialogbuttonbox.h`
- **Purpose:** Public API for role-based dialog button management.
- **Important symbols/config:** Enums `ButtonRole`, `StandardButton`, `ButtonLayout`; properties `orientation`, `standardButtons`, `centerButtons`; signals `clicked/accepted/rejected/helpRequested`; static helpers `standardButtonText` and `standardButtonShortcut`.
- **Dependencies:** QWidget-level infrastructure and abstract/push buttons.
- **Integration role:** Public façade over private layout/role engine; interoperates with `QMessageBox`/platform helper enums (explicit sync comments).
- **Risks:** Enum sync with platform/helper layers must stay aligned to avoid role/layout mismatches.

## `sources/desktop/qtbase/src/widgets/widgets/qdialogbuttonbox_p.h`
- **Purpose:** Private data model and helpers for button-box internals.
- **Important symbols/config:** Role-indexed `buttonLists`, flat maps for `standardButtonMap` and `hiddenButtons`, control enums `RemoveReason/LayoutRule/AddRule`, lifecycle/layout methods.
- **Dependencies:** `QWidgetPrivate`, `QVarLengthFlatMap`.
- **Integration role:** Encapsulates internal policy/state transitions used by public widget implementation.
- **Risks:** Internal-only API; correctness depends on consistent map/list synchronization during add/remove/hide/show/destruction paths.

