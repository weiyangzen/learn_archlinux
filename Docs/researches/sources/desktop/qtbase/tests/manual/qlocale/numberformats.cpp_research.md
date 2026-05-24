# Research: sources/desktop/qtbase/tests/manual/qlocale/numberformats.cpp

Source group: `group-017239-271fc6de273a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/manual/qlocale/CMakeLists.txt`
- **Purpose:** Defines the manual test executable `qlocale` in Qt’s CMake build.
- **Important symbols/config:** `qt_internal_add_manual_test(qlocale ...)`, `GUI`, `SOURCES`, `NO_PCH_SOURCES` (excludes `languages.cpp` from PCH due to `#undef QT_NO_FOREACH`), `LIBRARIES Qt::Gui Qt::Widgets`.
- **Dependencies:** Qt GUI/Widgets modules; all widget source units in this folder.
- **Integration role:** Primary modern build entry for this manual locale test app.
- **Risks:** Legacy macro/signal usage in sources can interact poorly with strict modern compiler settings.
- **Study notes:** Compare with `qlocale.pro` to understand migration parity from qmake to CMake.

## `sources/desktop/qtbase/tests/manual/qlocale/calendar.cpp`
- **Purpose:** Implements `CalendarWidget`, a locale-sensitive `QCalendarWidget` playground.
- **Important symbols/config:** Slot set for locale/day/header/date/format changes; `isWeekendDay()` based on `locale().weekdays()`; formatting hooks `reformatHeaders()` and `reformatCalendarPage()`.
- **Dependencies:** `QCalendarWidget`, `QDateEdit`, `QComboBox`, `QTextCharFormat`, Qt signal/slot macros.
- **Integration role:** One tab in main window; receives locale updates via `localeChanged(QLocale)`.
- **Risks:** `reformatCalendarPage()` sets special date formats but does not clear prior per-date formatting, so stale highlights may accumulate across month/page changes.
- **Study notes:** Good reference for locale weekend logic and calendar UI customization patterns.

## `sources/desktop/qtbase/tests/manual/qlocale/calendar.h`
- **Purpose:** Declares `CalendarWidget` UI structure and locale-reactive slots.
- **Important symbols/config:** Slots for calendar state updates; helpers `create*GroupBox()`, `createColorComboBox()`, `isWeekendDay()`.
- **Dependencies:** QWidget + QLocale/QDate types and calendar-related Qt widgets.
- **Integration role:** Interface contract used by `Window`.
- **Risks:** Declares members (`localeLabel`, `localeCombo`) not used in implementation, suggesting stale API surface.
- **Study notes:** Header clearly documents widget composition and event entry points.

## `sources/desktop/qtbase/tests/manual/qlocale/currency.cpp`
- **Purpose:** Implements currency symbol/name display and locale-based currency formatting preview.
- **Important symbols/config:** `updateCurrencyFormatting()` parses input as `int` first, then `double`; uses `locale().toCurrencyString(...)`.
- **Dependencies:** `QLineEdit`, `QLabel`, `QGridLayout`, `QLocale`.
- **Integration role:** Currency tab; refreshed on locale change signal from `Window`.
- **Risks:** Invalid numeric input yields empty result silently; no validation feedback.
- **Study notes:** Demonstrates overload behavior of `QLocale::toCurrencyString` and custom symbol injection.

## `sources/desktop/qtbase/tests/manual/qlocale/currency.h`
- **Purpose:** Declares `CurrencyWidget` fields and locale/format update slots.
- **Important symbols/config:** `localeChanged(QLocale)` and `updateCurrencyFormatting()` as reactive entry points.
- **Dependencies:** QWidget + QLocale + line-edit/label forward declarations.
- **Integration role:** Consumed by `Window` tab setup.
- **Risks:** Mostly UI state; little encapsulation for extension beyond manual test scope.
- **Study notes:** Straightforward form-widget contract.

## `sources/desktop/qtbase/tests/manual/qlocale/dateformats.cpp`
- **Purpose:** Shows date/time format outputs, AM/PM text, first day of week, and localized month/day names.
- **Important symbols/config:** `localeChanged(QLocale)` repopulates multiple combo boxes while preserving selected indexes; tooltips expose raw format strings.
- **Dependencies:** `QDateTime`, `QScrollArea`, `QGridLayout`, `QComboBox`, `QLocale`.
- **Integration role:** Date Formats tab for broad locale data inspection.
- **Risks:** `QDateTime::currentDateTime()` makes output time-dependent; tests are observational/manual, not deterministic.
- **Study notes:** Useful for comparing `monthName` vs `standaloneMonthName`, and day-name variants.

## `sources/desktop/qtbase/tests/manual/qlocale/dateformats.h`
- **Purpose:** Declares `DateFormatsWidget` and its dynamic item-building helpers.
- **Important symbols/config:** Two `addItem` overloads (generic widget vs read-only line edit).
- **Dependencies:** QWidget/QLocale and combo/scroll/grid UI classes.
- **Integration role:** API used by `Window` to host locale format inspector.
- **Risks:** Large UI state footprint; no explicit model abstraction.
- **Study notes:** Header reflects a pattern reused in `InfoWidget` for label+value rows.

## `sources/desktop/qtbase/tests/manual/qlocale/info.cpp`
- **Purpose:** Displays core locale identity metadata (name variants, language/script/territory and native names).
- **Important symbols/config:** `locale.name()`, `bcp47Name()`, `nativeLanguageName()`, `nativeTerritoryName()`, plus enum-to-string helpers.
- **Dependencies:** `QLineEdit`, `QScrollArea`, `QGridLayout`, `QLocale`.
- **Integration role:** “Info” tab; typically first high-level locale summary view.
- **Risks:** Read-only display only; no deep validation or fallback annotation when fields are empty.
- **Study notes:** Good baseline for mapping QLocale enum fields to human-readable strings.

## `sources/desktop/qtbase/tests/manual/qlocale/info.h`
- **Purpose:** Declares `InfoWidget` structure and locale refresh slot.
- **Important symbols/config:** `addItem` helper overloads and line-edit members for each locale attribute.
- **Dependencies:** QWidget/QLocale with forward-declared Qt UI classes.
- **Integration role:** Contract for info tab wiring in `Window`.
- **Risks:** None significant beyond standard manual-test UI limitations.
- **Study notes:** Mirrors `DateFormatsWidget` organization pattern.

## `sources/desktop/qtbase/tests/manual/qlocale/languages.cpp`
- **Purpose:** Lists `uiLanguages()` preference chain for the active locale and annotates each entry.
- **Important symbols/config:** Legacy `foreach` loop; tooltip built from `QLocale(lang)` with `name/language/territory`.
- **Dependencies:** `QListWidget`, `QLabel`, `QLocale`.
- **Integration role:** “Languages” tab focused on language fallback/preference visibility.
- **Risks:** Uses legacy `Q_FOREACH` pathway (`#undef QT_NO_FOREACH`), which is technical debt and why this file is excluded from PCH.
- **Study notes:** Helpful for understanding BCP47/UI language list behavior and conversion back to `QLocale`.

## `sources/desktop/qtbase/tests/manual/qlocale/languages.h`
- **Purpose:** Declares `LanguagesWidget`.
- **Important symbols/config:** `localeChanged(QLocale)` slot; list/label members.
- **Dependencies:** QWidget, QLocale, list widget classes.
- **Integration role:** Tab component in `Window`.
- **Risks:** `currentLocale` member appears unused in implementation.
- **Study notes:** Minimal interface; behavior primarily in cpp.

## `sources/desktop/qtbase/tests/manual/qlocale/main.cpp`
- **Purpose:** Application entry point creating `QApplication` and showing `Window`.
- **Important symbols/config:** `app.exec()` event loop.
- **Dependencies:** Qt Widgets application runtime and `window.h`.
- **Integration role:** Bootstraps the manual test app.
- **Risks:** None notable; canonical Qt main.
- **Study notes:** Confirms this target is interactive/manual only.

## `sources/desktop/qtbase/tests/manual/qlocale/miscellaneous.cpp`
- **Purpose:** Demonstrates locale quote styles, text direction, and separated-list formatting.
- **Important symbols/config:** `locale().quoteString(...)`, `createSeparatedList(...)`, text direction mapping to human text.
- **Dependencies:** `QLineEdit`, `QLabel`, layout widgets, `QLocale`.
- **Integration role:** “Text” tab for locale-driven text conventions.
- **Risks:** Hardcoded sample list/content limits coverage; no empty/error state messaging.
- **Study notes:** Clear example of alternate quotation mode and locale list joining.

## `sources/desktop/qtbase/tests/manual/qlocale/miscellaneous.h`
- **Purpose:** Declares `MiscWidget` and helper for building read-only label/edit pairs.
- **Important symbols/config:** Slots `localeChanged`, `updateQuotedText`, `updateListToSeparatedStringText`.
- **Dependencies:** QWidget/QLocale and text widgets.
- **Integration role:** Header contract for text/misc locale tab.
- **Risks:** Uses `0` default pointers instead of `nullptr` (legacy style).
- **Study notes:** Compact example of slot-driven derived-field updates.

## `sources/desktop/qtbase/tests/manual/qlocale/numberformats.cpp`
- **Purpose:** Shows localized numeric formatting and measurement system classification.
- **Important symbols/config:** `toString` for integer/fixed/scientific forms; measurement maps `ImperialSystem` to `"US"` else `"Metric"`.
- **Dependencies:** `QLineEdit`, `QLabel`, layouts, `QLocale`.
- **Integration role:** Number Formats tab in aggregate locale explorer.
- **Risks:** Measurement label collapses non-imperial systems to “Metric”, potentially oversimplifying locale distinctions.
- **Study notes:** Quick probe for digit/grouping/decimal separator behavior.

## `sources/desktop/qtbase/tests/manual/qlocale/numberformats.h`
- **Purpose:** Declares `NumberFormatsWidget`.
- **Important symbols/config:** `createLineEdit()` helper; `localeChanged(QLocale)` slot.
- **Dependencies:** QWidget/QLocale and basic text widgets.
- **Integration role:** Used by `Window` for numeric locale tab.
- **Risks:** No explicit locale stored; relies on incoming signal correctness.
- **Study notes:** Minimal, focused tab API.

## `sources/desktop/qtbase/tests/manual/qlocale/qlocale.pro`
- **Purpose:** Legacy qmake project definition for same manual test.
- **Important symbols/config:** `QT += widgets`, `HEADERS += ...`, `SOURCES += ...`.
- **Dependencies:** Qt Widgets module and listed source files.
- **Integration role:** Backward-compatible/legacy build path alongside CMake.
- **Risks:** Potential drift vs CMake file if one list changes without the other.
- **Study notes:** Useful when auditing dual build-system consistency.

## `sources/desktop/qtbase/tests/manual/qlocale/window.cpp`
- **Purpose:** Main controller window: locale selector + tabbed locale demonstration widgets.
- **Important symbols/config:** Populates locale combo via `QLocale::matchingLocales(...)`; handles system locale update on `QEvent::LocaleChange`; broadcasts locale through signal.
- **Dependencies:** `QMainWindow`, `QComboBox`, `QTabWidget`, `QLocale`, child widgets (`InfoWidget`, `CalendarWidget`, etc.).
- **Integration role:** Central integration hub that wires all tabs through `localeChanged(QLocale)` signal.
- **Risks:** Overloaded name `localeChanged` for both signal and slot reduces readability and can confuse maintenance; old `SIGNAL/SLOT` macros are string-based and less type-safe.
- **Study notes:** Good example of event-driven locale propagation and handling runtime locale-change events.

## `sources/desktop/qtbase/tests/manual/qlocale/window.h`
- **Purpose:** Declares `Window` composition and locale propagation interface.
- **Important symbols/config:** Signal `localeChanged(QLocale)`, slot `localeChanged(int)`, override `event(QEvent *)`, helper `systemLocaleChanged()`.
- **Dependencies:** `QMainWindow`, all tab widget headers.
- **Integration role:** Top-level object graph owner for the whole manual test UI.
- **Risks:** Many members are public, which weakens encapsulation and increases accidental coupling risk.
- **Study notes:** Header captures full tab-level architecture of this manual app.

