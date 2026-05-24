# Research: sources/desktop/qtbase/tests/auto/corelib/time/qdate/CMakeLists.txt

Source group: `group-016029-5496eadc6a10`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/corelib/time/qdate/.gitignore`
- **Purpose:** Ignores the built test executable `tst_qdate` in this test directory.
- **Important symbols/configuration:** Single ignore pattern `tst_qdate`.
- **Dependencies:** None (git behavior only).
- **Integration role:** Keeps build artifacts out of version control for the QDate auto-test target.
- **Risks:** If binary name changes, stale artifacts may stop being ignored.
- **Study notes:** Confirms expected local build product name aligns with `qt_internal_add_test(tst_qdate ...)` in CMake.

## `sources/desktop/qtbase/tests/auto/corelib/time/qdate/CMakeLists.txt`
- **Purpose:** Defines the `tst_qdate` Qt auto-test target and standalone build fallback.
- **Important symbols/configuration:** `qt_internal_add_test(tst_qdate)`, source `tst_qdate.cpp`, strict defines (`QT_NO_CAST_FROM_ASCII`, `QT_NO_CAST_TO_ASCII`, `QT_NO_FOREACH`, `QT_NO_KEYWORDS`), links `Qt::CorePrivate` and `Qt::TestPrivate`.
- **Dependencies:** Qt build internals (`Qt6BuildInternals`, `STANDALONE_TEST` component), Qt Core/Test private APIs.
- **Integration role:** Hooks this test into Qt’s test infrastructure and ensures it can build both in-tree and standalone.
- **Risks:** Use of private Qt libs can break with internal API churn; standalone path depends on matching Qt build internals setup.
- **Study notes:** The compile-time defines enforce modern/explicit Qt coding style in tests and can expose accidental legacy API usage quickly.

## `sources/desktop/qtbase/tests/auto/corelib/time/qdate/tst_qdate.cpp`
- **Purpose:** Comprehensive behavioral and regression test suite for `QDate` (validity rules, arithmetic, conversions, formatting/parsing, ordering, timezone day-boundary behavior, serialization, chrono interop).
- **Important symbols/configuration:** `tst_QDate` test class with many data-driven slots; range constants `JulianDayMin/Max`; conditional features via `QT_CONFIG(datestring)`, `QT_CONFIG(datetimeparser)`, `QT_CONFIG(timezone)`, `QT_CONFIG(timezone_tzdb)`, `QT_CONFIG(icu)`; platform guards (`Q_OS_WIN`, `Q_OS_ANDROID`, `Q_OS_INTEGRITY`); backend macros (`USING_MS_TZDB`, `USING_WIN_TZ`, `GLIBC_TZDB_MISPARSE`); `BackendKludge` flags and `QEXPECT_FAIL` usage for known backend defects.
- **Dependencies:** Public Qt APIs (`QDate`, `QDateTime`, `QTimeZone`, `QLocale`, `QDataStream`, `QTest`), private headers (`qglobal_p.h`, `qcomparisontesthelper_p.h`, `qdatetime_p.h`, optionally `qtenvironmentvariables_p.h`), and C++20 `<chrono>` features when available.
- **Integration role:** Acts as a high-signal guardrail for Qt Core date semantics across extreme ranges, locale/date-string behavior, timezone transition edges, and ABI-era stream compatibility.
- **Risks:** Backend-specific kludges/expected failures can hide real regressions; timezone tests depend on host tz configuration and backend quality; conditional compilation leaves some paths untested on limited platforms/stdlibs; very broad loops may increase runtime sensitivity.
- **Study notes:** Key areas to inspect first are `startOfDay_endOfDay*_data` (timezone-transition complexity), `fromStringFormat_data` (parser edge-case matrix), and chrono-gated sections (`convertToStdYearMonthDay`, ordering/roundtrip interop) for C++20 compatibility boundaries.

