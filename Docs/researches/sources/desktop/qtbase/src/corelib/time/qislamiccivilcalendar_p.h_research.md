# Research: sources/desktop/qtbase/src/corelib/time/qislamiccivilcalendar_p.h

Source group: `group-014255-189e2048dffe`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/corelib/time/qhijricalendar_data_p.h`

- **Purpose**
  - Private, generated data blob for Hijri month localization (`QHijriCalendar` internals).
  - Stores locale-to-string-index mapping and packed UTF-16 month name data.
- **Important symbols / configuration**
  - `namespace QtPrivate::Hijri`.
  - `static inline constexpr QCalendarLocale locale_data[]`: per language/script/territory index rows plus size metadata.
  - `static inline constexpr char16_t months_data[]`: semicolon-delimited month-name strings (long/short/narrow variants, many scripts).
  - Generated from **CLDR v48.1** (timestamped 2026-01-28), with explicit “do not edit” guidance.
- **Dependencies**
  - Depends on `QCalendarLocale` layout and consumers in calendar backend code.
  - Regeneration pipeline: `cldr2qlocalexml.py` + `qlocalexml2cpp.py` in `qtbase/util/locale_database/`.
- **Integration role**
  - Acts as lookup tables returned by `QHijriCalendar` virtual locale-data hooks.
  - Enables locale-aware month naming without runtime CLDR parsing.
- **Risks**
  - High coupling to struct layout/order; manual edits can corrupt offsets.
  - Data size is large; mistakes are hard to review.
  - CLDR upgrades can change indices/content, potentially breaking assumptions in other code if not regenerated consistently.
- **Study notes**
  - Treat as generated artifact; focus review on generator scripts and consuming APIs.
  - Verify sentinel/trailing-zero row semantics and index bounds in consumers.

---

## `sources/desktop/qtbase/src/corelib/time/qhijricalendar_p.h`

- **Purpose**
  - Private base class for Hijri-family calendars; centralizes shared behavior and locale data wiring.
- **Important symbols / configuration**
  - `class QHijriCalendar : public QCalendarBackend`.
  - Overrides: `daysInMonth`, `maximumDaysInMonth`, `daysInYear`, `isLunar/isLuniSolar/isSolar`.
  - Protected locale hooks: `localeMonthIndexData()`, `localeMonthData()`.
  - `QT_REQUIRE_CONFIG(hijricalendar)` compile-time feature gate.
- **Dependencies**
  - `qcalendarbackend_p.h` (backend interface).
  - `qglobal_p.h` and Qt private API infrastructure.
- **Integration role**
  - Shared base for concrete implementations like Islamic Civil.
  - Provides common “calendar identity + month name source” contract.
- **Risks**
  - Private header (`_p`) not ABI-stable across Qt versions.
  - Behavior assumptions in subclasses depend on these virtual defaults.
- **Study notes**
  - Check corresponding `.cpp` for exact month/day rules in this base vs subclass-specific overrides.

---

## `sources/desktop/qtbase/src/corelib/time/qislamiccivilcalendar.cpp`

- **Purpose**
  - Concrete implementation of tabular Islamic Civil calendar conversions and leap-year logic.
- **Important symbols / algorithms**
  - `name()` returns `"Islamic Civil"`.
  - `nameList()` aliases: `"islamic-civil"`, legacy `"islamicc"`, and `"Islamic"` fallback.
  - Leap-year rule: `qMod<30>(year * 11 + 14) < 11` (with BCE adjustment `if (year < 0) ++year`).
  - Constants:
    - `EpochJd = 1948440` (622-07-19 Gregorian).
    - `ThirtyYears = 10631` days.
    - `ElevenMonths = 325` days.
  - `dateToJulianDay()` and `julianDayToDate()` use integer arithmetic (`qDiv`, `qDivMod`) for deterministic conversion.
- **Dependencies**
  - `qislamiccivilcalendar_p.h`, `qcalendarmath_p.h`, `qglobal.h`, rounding policy `QRoundingDown`.
- **Integration role**
  - Backend used by `QCalendar` for Islamic Civil date math and identifier matching.
- **Risks**
  - BCE/year-zero handling is subtle; off-by-one risk if adjusted inconsistently.
  - Alias `"Islamic"` could mask distinction from observational/astronomical variants.
  - Correctness depends on rounding semantics in `qDiv/qDivMod`.
- **Study notes**
  - Add/inspect tests around boundaries: year transitions, leap years in 30-year cycle, negative years, epoch day.

---

## `sources/desktop/qtbase/src/corelib/time/qislamiccivilcalendar_p.h`

- **Purpose**
  - Private declaration of `QIslamicCivilCalendar` backend class.
- **Important symbols / configuration**
  - Inherits `QHijriCalendar`.
  - Declares overrides: `name`, `isLeapYear`, JD conversion pair.
  - Static alias provider `nameList()`.
  - `QT_REQUIRE_CONFIG(islamiccivilcalendar)` feature gate.
- **Dependencies**
  - `qhijricalendar_p.h` (shared Hijri base).
- **Integration role**
  - Declares the class interface consumed by factory/registration and implementation `.cpp`.
- **Risks**
  - Private API churn risk across Qt releases.
  - Any signature drift from `QCalendarBackend` contract breaks polymorphism.
- **Study notes**
  - Keep header and implementation synchronized with backend virtual interface revisions.

---

## `sources/desktop/qtbase/src/corelib/time/qjalalicalendar.cpp`

- **Purpose**
  - Implements Jalali/Persian (Solar Hijri) calendar backend with arithmetic conversion to/from Julian Day.
- **Important symbols / algorithms**
  - Constants: `cycleDays=1029983`, `cycleYears=2820`, `yearLength=365.242198...`, `jalaliEpoch=2121446`.
  - Helper functions: `cycle()`, `cycleStart()`, `firstDayOfYear()`.
  - `name()` = `"Jalali"`, `nameList()` includes `"Persian"`.
  - Leap year: `qMod<2820>((year + 2346) * 683) < 683` with BCE adjustment.
  - Calendar-type flags: `isSolar() == true`, others false.
  - `dateToJulianDay()` computes cycle/year/day-in-year; iterates months for day offset.
  - `julianDayToDate()` computes cycle and approximate year via `qFloor`, then normalizes day/year and resolves month by subtraction.
  - Month lengths: months 1–6 => 31, 7–11 => 30, month 12 => 29/30 by leap year.
  - Locale data hooks return `QtPrivate::Jalali::locale_data` and `months_data`.
- **Dependencies**
  - `qjalalicalendar_p.h`, generated `qjalalicalendar_data_p.h`, `qcalendarmath_p.h`, `qmath.h`.
- **Integration role**
  - Provides Persian calendar behavior used through `QCalendar` APIs, including localized month names.
- **Risks**
  - Uses a fixed arithmetic approximation (Birashk-style cycle), while doc notes real calendar is equinox-observation based; potential divergence from civil/official practice at some dates.
  - Floating-point use (`yearLength`, `qFloor`) near cycle boundaries may need careful regression testing.
  - BCE handling and year-zero skipping is delicate.
- **Study notes**
  - Prioritize boundary tests near cycle starts/ends and leap boundaries.
  - Compare against authoritative Persian calendar datasets for known historical/future dates.

