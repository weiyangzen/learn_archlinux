# Research: sources/desktop/qtbase/tests/auto/corelib/time/qcalendar/tst_qcalendar.cpp

Source group: `group-016028-326017c72da9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/time/qcalendar/CMakeLists.txt`

- **Purpose**
  - Defines the `tst_qcalendar` auto test target for Qt Core time/calendar functionality.

- **Important symbols/configuration**
  - Conditional standalone setup:
    - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` creates a minimal project and loads `Qt6BuildInternals` with `STANDALONE_TEST`.
  - `qt_internal_add_test(tst_qcalendar ...)` registers the test and source file `tst_qcalendar.cpp`.
  - Compile-time strictness defines:
    - `QT_NO_CAST_FROM_ASCII`, `QT_NO_CAST_TO_ASCII`, `QT_NO_FOREACH`, `QT_NO_KEYWORDS`.
  - Linked library:
    - `Qt::CorePrivate` (test depends on private Core internals).

- **Dependencies**
  - CMake >= 3.16 in standalone mode.
  - Qt build internals package and Qt private Core APIs.

- **Integration role**
  - Hooks this test into Qt’s internal test harness; can run both in-tree and as standalone test setup.

- **Risks**
  - Private API dependency (`Qt::CorePrivate`) can break with internal refactors.
  - Standalone/in-tree dual path can mask configuration-specific failures if only one mode is exercised.

- **Study notes**
  - This file is mostly build wiring; behavioral coverage and semantics live in `tst_qcalendar.cpp`.


## FILE: `sources/desktop/qtbase/tests/auto/corelib/time/qcalendar/tst_qcalendar.cpp`

- **Purpose**
  - Comprehensive validation suite for `QCalendar` behavior, including calendar properties, date conversion correctness, alias resolution, and Gregorian internal consistency.

- **Important symbols/configuration**
  - Test class: `tst_QCalendar` with data-driven slots (`basic_data/basic`, `specific_data/specific`, `properties_data/properties`, etc.).
  - `Q_DECLARE_METATYPE(QCalendar::System)` enables `QTest` column transport for calendar enum values.
  - Helper functions/macros:
    - `checkCenturyResolution(...)`: validates `matchCenturyToWeekday()` against observed weekday reachability across ±7 centuries.
    - `checkYear(...)`: validates month/day ranges, aggregate year length, and century-matching behavior.
    - `CHECKYEAR` macro: fail-fast wrapper.
  - Conditional coverage via build/config flags:
    - `#ifndef QT_BOOTSTRAPPED` includes Julian/Milankovic tests.
    - `#if QT_CONFIG(jalalicalendar)` and `#if QT_CONFIG(islamiccivilcalendar)` gate optional calendar systems.
  - Internal API test:
    - `gregory()` directly exercises `<private/qgregoriancalendar_p.h>` methods such as `julianFromParts`, `yearStartWeekDay`, `yearSharingWeekDays`.

- **Dependencies**
  - Public Qt Core APIs: `QCalendar`, `QDate`, `QLocale`, `QMetaEnum`, `QTest`.
  - Private Gregorian internals from `qgregoriancalendar_p.h`.
  - Runtime dependence on current date in some checks (`QDate::currentDate()`), though assertions are designed to be invariant.

- **Integration role**
  - Acts as regression guard for:
    - Calendar-system metadata (`isSolar`, `isLunar`, year-zero/proleptic traits).
    - Bidirectional mapping between calendar dates and Julian Day/Gregorian dates.
    - Name/alias handling and invalid-input behavior.
    - Internal Gregorian weekday/year-sharing algorithms.

- **Risks**
  - `daily()` iterates JDN `0..2488070`; very broad coverage but potentially expensive.
  - Some dataset assertions are based on single known anchor dates; incorrect fixtures can create false confidence.
  - Commented TODO (`IslamicCivil` specific date) signals at least one fixture may be provisional.
  - Use of private headers increases fragility to internal API changes.

- **Study notes**
  - Good entry points:
    1. `basic()` + `checkYear()` for contract expectations (valid ranges, leap behavior).
    2. `specific()` for cross-calendar anchor conversions.
    3. `daily()` for round-trip correctness guarantees over a large historical range.
    4. `gregory()` for low-level Gregorian algorithm invariants beyond public API.

