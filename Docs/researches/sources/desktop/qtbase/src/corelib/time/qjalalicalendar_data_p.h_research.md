# Research: sources/desktop/qtbase/src/corelib/time/qjalalicalendar_data_p.h

Source group: `group-014256-c7aacd57425a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/src/corelib/time/qjalalicalendar_data_p.h`
- **Purpose:** Generated internal locale table for `QJalaliCalendar` month names across many language/script/territory combinations.
- **Important symbols/config:** `QtPrivate::Jalali::locale_data[]` (`QCalendarLocale` index/size metadata) and `months_data[]` (`char16_t` packed month-name strings). Marked as generated from CLDR v48 (2025-11-13).
- **Dependencies/integration:** Consumed via `QJalaliCalendar::localeMonthIndexData()` / `localeMonthData()` in the calendar backend layer.
- **Risks:** Tight coupling between numeric offsets in `locale_data` and packed string layout in `months_data`; manual edits are unsafe; regeneration pipeline (`cldr2qlocalexml.py`, `qlocalexml2cpp.py`) is the only safe update path.
- **Study notes:** This is data-only; correctness bugs usually come from generator/CLDR changes, not hand-written logic.

## `sources/desktop/qtbase/src/corelib/time/qjalalicalendar_p.h`
- **Purpose:** Internal declaration of `QJalaliCalendar`, a `QCalendarBackend` implementation.
- **Important symbols/config:** Overrides for leap-year logic, month/day queries, solar/lunar classification, and Julian-day conversions; `QT_REQUIRE_CONFIG(jalalicalendar)` compile-time gate.
- **Dependencies/integration:** Depends on `qcalendarbackend_p.h`; locale data is supplied via protected `localeMonthIndexData()`/`localeMonthData()` (implemented against generated Jalali data).
- **Risks:** Internal/private header (ABI/API unstable); behavior must stay consistent with corresponding `.cpp` and generated locale tables.
- **Study notes:** Key extension points are conversion functions and locale table hooks.

## `sources/desktop/qtbase/src/corelib/time/qjuliancalendar.cpp`
- **Purpose:** Implements Julian calendar arithmetic (name, leap-year rule, date↔Julian Day conversion).
- **Important symbols/config:** `JulianBaseJd`, `isLeapYear()` with BCE handling (`year <= 0` adjustment via `year + 1` in mod), `dateToJulianDay()`, `julianDayToDate()`.
- **Dependencies/integration:** Inherits shared Roman month structure from `QRomanCalendar`; uses `qcalendarmath_p.h` helpers (`qDiv`, `qDivMod`, `yearMonthToYearDays`, `dayInYearToYmd`) and `QRomanCalendrical` constants.
- **Risks:** BCE/no-year-zero handling is subtle; off-by-one errors around base epoch or cycle boundaries are high-impact.
- **Study notes:** Conversion logic is cycle-based (4-year blocks), with explicit proleptic alignment comments.

## `sources/desktop/qtbase/src/corelib/time/qjuliancalendar_p.h`
- **Purpose:** Private interface for `QJulianCalendar`.
- **Important symbols/config:** Declares overrides: `isLeapYear`, `dateToJulianDay`, `julianDayToDate`, plus naming.
- **Dependencies/integration:** Extends `QRomanCalendar` (`qromancalendar_p.h`), reusing common Roman month/day behavior.
- **Risks:** Private-header stability warning applies; contract must match implementation and base-class expectations.
- **Study notes:** Minimal header; most complexity lives in `.cpp`.

## `sources/desktop/qtbase/src/corelib/time/qlocaltime.cpp`
- **Purpose:** Platform-facing local-time conversion engine used by `QDateTime` internals (UTC↔local mapping, DST transition resolution, system `time_t` range probing).
- **Important symbols/config:**  
  - BCE/year mapping helpers: `tmYearFromQYear`, `qYearFromTmYear`.  
  - `MkTimeResult` wrapper around `mktime`/`qMkTime` with “-1 may be valid” handling (`meansEnd1969`).  
  - Transition resolution pipeline: `resolveLocalTime`, `resolveRejected`, `hopAcrossGap`, `preferAlternative` handling gaps/folds and reverse-DST flags.  
  - Exported namespace APIs: `utcToLocal`, `mapLocalTime`, `localTimeAbbbreviationAt`, `computeSystemMillisRange`.
- **Dependencies/integration:** Uses Gregorian helpers (`QGregorianCalendar`), `QDateTimePrivate::TransitionOptions`, platform time APIs (`localtime`, `mktime`, `gmtime`, Windows TZ API), optional timezone private APIs.
- **Risks:** Platform divergence (glibc extensions, Windows behavior), edge cases near epoch/time_t bounds, DST ambiguity/gap correctness, overflow handling.
- **Study notes:** This file is the core of robust local-time semantics; read transition-option logic carefully before changing behavior.

## `sources/desktop/qtbase/src/corelib/time/qlocaltime_p.h`
- **Purpose:** Private declarations for local-time utility namespace.
- **Important symbols/config:** `QLocalTime` API surface (`utcToLocal`, `mapLocalTime`, `localTimeAbbbreviationAt`, `computeSystemMillisRange`), plus legacy V4-support offset helpers under `!QT_BOOTSTRAPPED`.
- **Dependencies/integration:** Includes private `qdatetime_p.h` types (`QDateTimePrivate::ZoneState`, transition options).
- **Risks:** Naming typo (`Abbbreviation`) is part of internal API and may propagate; comment documents sign convention for one legacy path that differs from common “seconds ahead” phrasing.
- **Study notes:** Header is thin; semantics are defined in `qlocaltime.cpp`.

## `sources/desktop/qtbase/src/corelib/time/qmilankoviccalendar.cpp`
- **Purpose:** Implements Revised Julian (Milanković) calendar arithmetic.
- **Important symbols/config:**  
  - Leap rule: divisible by 4, but century years leap only when century mod 9 is 2 or 6.  
  - Constants: `MilankovicBaseJd`, `NineCenturies`, `LeapCentury`.  
  - Cycle-based conversion in `dateToJulianDay` / `julianDayToDate`.
- **Dependencies/integration:** Same Roman shared base/shape as Julian/Gregorian family; uses `qcalendarmath_p.h` helpers and `QRomanCalendrical` constants.
- **Risks:** Multi-level cycle math (9-century and 100-year decomposition) is sensitive to integer division semantics and BCE adjustment.
- **Study notes:** Good example of high-performance calendar conversion via arithmetic cycles instead of iterative date stepping.

## `sources/desktop/qtbase/src/corelib/time/qmilankoviccalendar_p.h`
- **Purpose:** Private declaration for `QMilankovicCalendar`.
- **Important symbols/config:** Declares name, leap-year, and Julian-day conversion overrides.
- **Dependencies/integration:** Inherits `QRomanCalendar`; implementation in matching `.cpp`.
- **Risks:** Private API volatility; requires strict consistency with formula-based implementation.
- **Study notes:** Structurally parallel to Julian header.

## `sources/desktop/qtbase/src/corelib/time/qromancalendar.cpp`
- **Purpose:** Shared base implementation for Roman-derived calendars (Gregorian/Julian/Milanković family common behavior).
- **Important symbols/config:**  
  - `daysInMonth()` with compact month-length bit logic and February leap handling delegated to `isLeapYear()`.  
  - Calendar classification: solar true, lunar/lunisolar false.  
  - Locale hooks return Roman month data tables (`QtPrivate::Roman`).
- **Dependencies/integration:** Backed by `qromancalendar_data_p.h` generated locale month names; subclass leap-year and JD conversion rules specialize behavior.
- **Risks:** The compact month-length expression is concise but non-obvious; leap behavior for `QCalendar::Unspecified` year intentionally returns Feb=29.
- **Study notes:** Central reuse layer for month semantics and localization plumbing.

## `sources/desktop/qtbase/src/corelib/time/qromancalendar_p.h`
- **Purpose:** Private abstract-ish base declaration for Roman-style calendars.
- **Important symbols/config:** Declares common month/day and solar/lunar overrides; leaves naming/leap/JD conversions to derived classes.
- **Dependencies/integration:** Extends `QCalendarBackend`; month-name retrieval entrypoints (`monthName`, `standaloneMonthName`) are declared here for locale-driven implementation.
- **Risks:** Behavior contracts (especially around unspecified year and localization data) affect all derived Roman calendars.
- **Study notes:** Useful map of which responsibilities are shared vs specialized.

## `sources/desktop/qtbase/src/corelib/time/qtimezone.cpp`
- **Purpose:** Core implementation of `QTimeZone`, including backend selection, lightweight-vs-backend representations, ID mapping, transitions, offsets, serialization, and docs.
- **Important symbols/config:**  
  - Backend factory selection (`timezone_tzdb`, Darwin, Android, Unix tzfile, ICU, Windows, UTC fallback).  
  - `QTimeZone::Data` dual representation: pointer-backed timezone vs `ShortData` bit-packed lightweight modes (`UTC`, `LocalTime`, fixed offset).  
  - Global singleton backend `global_tz`; `systemTimeZone()`, `utc()`, available-ID APIs, alias handling, Windows<->IANA mapping helpers.
- **Dependencies/integration:** Depends heavily on `QTimeZonePrivate` subclasses, `QDateTime`, platform feature macros, and optional timezone feature gates.
- **Risks:** Compile-time backend matrix can change runtime behavior; equality is representation-based (not “same offsets forever” equivalence); alias and UTC-offset normalization can surprise callers.
- **Study notes:** Read together with `qtimezone.h` and private backend classes to understand semantic split between lightweight and backend zones.

## `sources/desktop/qtbase/src/corelib/time/qtimezone.h`
- **Purpose:** Public API definition for `QTimeZone`.
- **Important symbols/config:**  
  - `Initialization` (`LocalTime`, `UTC`), fixed-offset constructors, `MinUtcOffsetSecs`/`MaxUtcOffsetSecs`.  
  - Lightweight representation internals (`ShortData`, `Data` union with pointer tagging).  
  - Feature-gated timezone-rich API: IDs, names, offsets, DST, transitions, conversion helpers, Windows/IANA mapping.
- **Dependencies/integration:** Integrates with `QDateTime`, `QLocale`, data streams/debug streams, and optional C++20 chrono interop.
- **Risks:** Feature-gated API surface (`QT_CONFIG(timezone)`) changes available methods; public semantics include non-intuitive distinction between equal behavior and equal representation.
- **Study notes:** This header encodes the design: efficient lightweight time specs first, backend timezone capabilities layered on top.

