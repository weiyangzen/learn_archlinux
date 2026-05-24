# Research: sources/desktop/qtbase/tests/auto/corelib/time/qtimezone/tst_qtimezone_darwin.mm

Source group: `group-016033-18b5690d2715`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/corelib/time/qtimezone/CMakeLists.txt`

- **Purpose:** Defines and configures the `tst_qtimezone` auto-test target for Qt Core time zone behavior.
- **Important symbols/config:**
  - Standalone guard: `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` sets `cmake_minimum_required(3.16)`, `project(...)`, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - Test target: `qt_internal_add_test(tst_qtimezone ...)`.
  - Strict compile defines: `QT_NO_CAST_FROM_ASCII`, `QT_NO_CAST_TO_ASCII`, `QT_NO_FOREACH`, `QT_NO_KEYWORDS`.
  - Conditional extensions:
    - `QT_FEATURE_icu` adds ICU libs (`ICU::i18n`, `ICU::uc`, `ICU::data`).
    - `APPLE` adds `tst_qtimezone_darwin.mm` and `FWFoundation`.
- **Dependencies:** `Qt::CorePrivate`, `Qt::TestPrivate`, optional ICU, optional Apple Foundation framework.
- **Integration role:** Build-layer switchboard that enables platform/backend-specific test coverage (ICU and Darwin bridge tests) while keeping one logical test target.
- **Risks:** Feature/platform gating can silently reduce coverage (e.g., no ICU path, no Apple bridge checks) depending on build config.
- **Study notes:** This file is the quickest place to see what runtime/backend combinations the test suite is expected to exercise.

---

## `sources/desktop/qtbase/tests/auto/corelib/time/qtimezone/tst_qtimezone.cpp`

- **Purpose:** Comprehensive QtTest suite for `QTimeZone`, covering construction, equality, offsets, transitions, serialization, locale naming, platform quirks, Windows/IANA mapping, malformed inputs, and C++20 `std::chrono::tzdb` compatibility.
- **Important symbols/config:**
  - Main test class: `tst_QTimeZone : QObject` with many `private Q_SLOTS`.
  - Heavy gating via `#if QT_CONFIG(timezone)`; additional platform/feature gates:
    - `Q_OS_WIN` + no ICU/tzdb => `USING_WIN_TZ`.
    - `__cpp_lib_chrono >= 201907L` for std::chrono timezone tests.
    - `QT_BUILD_INTERNAL` for private API checks (`QUtcTimeZonePrivate`, `QTimeZonePrivate::findLongNamePrefix`).
  - Internal exception list: `unAliasedLinks` set of IDs intentionally not treated as aliases.
  - Debug toggle: `static constexpr bool debug = false`.
- **Dependencies:**
  - Public Qt: `QTest`, `QTimeZone`, `QDateTime`, `QLocale`, etc.
  - Private Qt headers: `qtimezoneprivate_p.h`, `qcomparisontesthelper_p.h`, `qtools_p.h`.
  - Optional stdlib C++20 timezone DB (`std::chrono::get_tzdb`, `current_zone`).
- **Integration role:** Acts as regression and conformance safety net for timezone backends across OS/runtime combinations; validates behavior exposed to QtCore users and backend adapters.
- **Risks / coverage caveats:**
  - Many tests `QSKIP` on missing backend data/platform support, so pass results may still hide backend gaps.
  - Locale-display assertions can be sensitive to ICU/CLDR data/version differences.
  - Windows-specific known exceptions and historic-data drift make some checks environment-dependent.
  - Potential coverage oddities worth re-checking:
    - `isTimeZoneIdAvailable()` offset loop appears bounded `offset <= MinUtcOffsetSecs` (single-value iteration).
    - `stressTest()` calls `previousTransition(lowDate2)` twice (possible copy/paste duplicate).
- **Study notes:**
  - Good map of Qt timezone API contracts: null/invalid semantics, `timeSpec` behavior, fixed-offset IDs, alias handling, transition invariants.
  - Regression intent is documented inline via QTBUG references; useful for tracing bug history.
  - `QTEST_APPLESS_MAIN(tst_QTimeZone)` means no GUI app dependency; pure corelib test harness.

---

## `sources/desktop/qtbase/tests/auto/corelib/time/qtimezone/tst_qtimezone_darwin.mm`

- **Purpose:** Apple-only bridge tests between `QTimeZone` and native `CFTimeZone`/`NSTimeZone`.
- **Important symbols/config:**
  - Entry point: `void tst_QTimeZone_darwinTypes()`.
  - Guarded by `#if QT_CONFIG(timezone)`.
  - Validates round-trip conversions:
    - `QTimeZone::toCFTimeZone()` / `QTimeZone::fromCFTimeZone(...)`
    - `QTimeZone::toNSTimeZone()` / `QTimeZone::fromNSTimeZone(...)`
  - Uses explicit memory management (`CFRelease`, `NSAutoreleasePool`).
- **Dependencies:** QtCore `QTimeZone`, QtTest, Apple `CoreFoundation` and `Foundation`.
- **Integration role:** Platform adapter verification for Darwin-specific interop paths, invoked from `darwinTypes()` in the main C++ test file and included conditionally by CMake on Apple.
- **Risks:** Legacy Obj-C memory-management style can be error-prone if edited; test only covers one representative zone (`America/Los_Angeles`), not broad timezone set.
- **Study notes:** This file is narrowly scoped to conversion correctness, not timezone-rule correctness (that remains in the main suite).

