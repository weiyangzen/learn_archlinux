# Research: sources/desktop/qtbase/src/corelib/time/qgregoriancalendar_p.h

Source group: `group-014254-8981134de099`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/src/corelib/time/qdatetimeparser.cpp`
**Purpose**
- Core implementation of Qt’s date/time text parser/validator (`QDateTimeParser`), used for both strict string parsing (`FromString`) and interactive editor behavior (`DateTimeEdit`).
- Handles format-token parsing (`parseFormat`), per-section parsing (`parseSection`), whole-input scanning (`scanString`), and range/conformance checks (`parse`).

**Important symbols/configuration**
- Section model: `Section`, `SectionNode`, `Sections`, sentinel indices (`NoSectionIndex`, etc.).
- Parse states: `Invalid`, `Intermediate`, `Acceptable`.
- Calendar/time rules: `actualDate()`, `actualTime()`, `weekDayWithinMonth()`, `cachedDay` behavior.
- Time zone parsing pipeline: `findUtcOffset()`, `findTimeZoneName()`, `findTimeZone()`, local-zone helpers.
- Format grammar support: `H/h/m/s/z`, `y`, `M`, `d`, `a/Ap`, `t`.
- Conditional behavior under `QT_CONFIG(timezone)` and `QT_CONFIG(textdate)`.

**Dependencies**
- Public Qt types: `QDateTime`, `QDate`, `QTime`, `QLocale`, `QCalendar`, `QTimeZone`.
- Private helpers: `qlocale_p.h`, `qtimezoneprivate_p.h`, `qstringiterator_p.h`, environment/private utilities.

**Integration role**
- Parsing backend for date/time widgets and `fromString` conversion paths.
- Bridges locale/calendar/timezone semantics into editable field-by-field UX, including auto-padding and section skipping.

**Risks**
- High complexity/branching in state transitions; easy regression around `Intermediate` handling.
- Locale-sensitive ambiguity (month/day names, AM/PM variants, space-equivalent separators).
- DST/nonexistent local times can silently normalize; behavior is deliberate but subtle.
- `potentialValue()` recursive search can be expensive in worst cases (bounded by section widths, but worth profiling).

**Study notes**
- Prioritize test reading around: DST gaps, timezone names vs offsets, 2-digit year resolution, day-of-week conflicts, and fixed-width auto-zero insertion.
- `Qt-Security score: critical reason: data-parser` is justified: user-controlled input flows through many parsing branches.

---

### `sources/desktop/qtbase/src/corelib/time/qdatetimeparser_p.h`
**Purpose**
- Private class contract for `QDateTimeParser`; defines parser state, section taxonomy, and extension points for editor integration.

**Important symbols/configuration**
- `Context` (`FromString`, `DateTimeEdit`) controls strictness/fixup policy.
- Bitmask `Section` enum merges date/time/weekday/timezone fields and internal sentinels.
- `StateNode` carries parsed value + validator state + conflict/padding metadata.
- Field traits via `FieldInfoFlag` (`Numeric`, `FixedWidth`, `AllowPartial`, `Fraction`).
- Date bounds constants (`QDATETIMEEDIT_DATE_MIN/MAX`, etc.).
- Mutable parser runtime state: `m_text`, `sectionNodes`, `separators`, `currentSectionIndex`, `defaultCenturyStart`, `cachedDay`.

**Dependencies**
- Core Qt calendar/date/time/locale/meta types; private `qglobal_p.h`.
- Forward dependency on `QTimeZone`.

**Integration role**
- Shared private infrastructure used by concrete edit/parsing paths (not public API).
- Exposes protected hooks (`getMinimum/getMaximum`, `cursorPosition`, `locale`) for subclasses like edit internals.

**Risks**
- Private ABI/API may change frequently; external consumers should not depend on it.
- Many mutable members in `const` methods increase cognitive load and race-risk if used concurrently.

**Study notes**
- Treat as the authoritative map for section semantics and parser invariants before touching `.cpp`.

---

### `sources/desktop/qtbase/src/corelib/time/qgregoriancalendar.cpp`
**Purpose**
- Implements Gregorian calendar math and conversions to/from Julian Day for `QGregorianCalendar`.

**Important symbols/configuration**
- Leap logic: `leapTest()` with no year zero handling.
- Date validity/month length: `monthLength()`, `validParts()`.
- Core conversions: `julianFromParts()`, `partsFromJulian()`, `dateToJulianDay()`, `julianDayToDate()`.
- Weekday/cycle logic: `weekDayOfJulian()`, `yearStartWeekDay()`.
- Special resolver: `matchCenturyToWeekday()` for 2-digit-year + weekday disambiguation.
- `yearSharingWeekDays()` maps years into safe post-epoch equivalents for platform formatting limits.

**Dependencies**
- `qgregoriancalendar_p.h`, `qcalendarmath_p.h`, `QDateTime`.
- Uses `QRoundingDown` division/mod helpers to guarantee negative-date correctness.

**Integration role**
- Calendar backend used by Qt date handling and parser logic via `QCalendar`.

**Risks**
- Arithmetic edge cases around BCE/no-year-zero and century boundaries.
- Subtle correctness assumptions encoded in static assertions and derived formulas.

**Study notes**
- Regression tests should target negative years, leap centuries, and round-trip Julian conversions.

---

### `sources/desktop/qtbase/src/corelib/time/qgregoriancalendar_p.h`
**Purpose**
- Private declaration of `QGregorianCalendar`, extending `QRomanCalendar` with Gregorian-specific overrides and optimized static helpers.

**Important symbols/configuration**
- Public overrides: name, leap-year query, Julian conversion, weekday-century matching.
- Static utility surface (`leapTest`, `monthLength`, `validParts`, `partsFromJulian`, `julianFromParts`) for reuse/perf.

**Dependencies**
- Inherits from `qromancalendar_p.h`.
- Uses `std::optional` for conversion failure signaling.

**Integration role**
- Interface layer between generic calendar framework and Gregorian math implementation.

**Risks**
- Private header volatility; consumers must stay inside Qt internals.
- API mixes virtual overrides and static helpers; consistency must be maintained across both paths.

**Study notes**
- Read together with `.cpp`; behavior is mostly algorithmic and centralized there.

---

### `sources/desktop/qtbase/src/corelib/time/qhijricalendar.cpp`
**Purpose**
- Base implementation for Hijri (Islamic) calendar characteristics shared by variants.

**Important symbols/configuration**
- Calendar type flags: `isLunar()=true`, `isLuniSolar()/isSolar()=false`.
- Month/day rules: alternating 30/29 days, with leap-year extension for month 12.
- Year length: `daysInYear()` returns 354 or 355.
- Locale month-name tables exposed via `localeMonthIndexData()` and `localeMonthData()` from bundled Hijri data.

**Dependencies**
- `qhijricalendar_p.h` plus static data header `qhijricalendar_data_p.h`.

**Integration role**
- Common base behavior for Islamic calendar variants used by `QCalendar` infrastructure.

**Risks**
- Year 0 explicitly invalid; callers must account for proleptic differences.
- Real-world Hijri observance variants (astronomical/observational) can diverge from tabular assumptions.

**Study notes**
- Variant-specific leap-year policy is outside this file; inspect derived classes for exact calendar flavor.

