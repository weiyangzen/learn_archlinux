# Research: sources/desktop/qtbase/tests/auto/corelib/time/qdatetime/tst_qdatetime_mac.mm

Source group: `group-016030-d38d5e9059cc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/corelib/time/qdatetime/.gitignore`
- **Purpose:** Ignores the built test executable `tst_qdatetime` in this test directory.
- **Important symbols/config:** Single ignore entry: `tst_qdatetime`.
- **Dependencies:** None.
- **Integration role:** Keeps build artifacts out of source control for this auto-test target.
- **Risks:** Low; if binary naming changes, stale artifacts may stop being ignored.
- **Study notes:** Treat as standard per-test artifact hygiene.

### `sources/desktop/qtbase/tests/auto/corelib/time/qdatetime/CMakeLists.txt`
- **Purpose:** Defines and configures the `tst_qdatetime` Qt auto-test target.
- **Important symbols/config:**
  - Standalone test bootstrap via `Qt6BuildInternals` when not building full Qt.
  - `qt_internal_add_test(tst_qdatetime ...)` with source `tst_qdatetime.cpp`.
  - Strict defines: `QT_NO_CAST_FROM_ASCII`, `QT_NO_CAST_TO_ASCII`, `QT_NO_FOREACH`, `QT_NO_KEYWORDS`.
  - Links `Qt::CorePrivate` and `Qt::TestPrivate`.
  - Apple-only extension adds `tst_qdatetime_mac.mm` and Foundation framework.
- **Dependencies:** Qt internal test infrastructure and private Qt modules.
- **Integration role:** Build-system entry point tying platform-specific test code into Qt’s corelib time test suite.
- **Risks:** Uses private APIs/modules; changes in Qt internals can break build/tests.
- **Study notes:** This file explains why mac-specific ObjC++ test code exists and why private headers are used in tests.

### `sources/desktop/qtbase/tests/auto/corelib/time/qdatetime/tst_qdatetime.cpp`
- **Purpose:** Comprehensive behavioral/regression test suite for `QDateTime` across construction, arithmetic, parsing/formatting, timezone conversion, DST transitions, serialization, ordering, and C++20 chrono interop.
- **Important symbols/config:**
  - Backend/quirk guards: `USING_MS_TZDB`, `USING_WIN_TZ`, `GLIBC_TZDB_MISPARSE`, `INADEQUATE_TZ_DATA`.
  - Core fixture class: `tst_QDateTime`.
  - Environment-sensitive state: `zoneIsCET`, `preZoneFix`, and `LocalTimeType` (`solarMeanType`, `epochTimeType`, `futureTimeType`, `distantTimeType`).
  - Helper RAII: `TimeZoneRollback` (sets/restores `TZ`, calls `qTzSet()`).
  - Metatype registrations for Qt test data tables (`Q_DECLARE_METATYPE(...)`).
  - Feature/deprecation gating via `QT_CONFIG(...)` and `QT_DEPRECATED_SINCE(...)`.
- **Dependencies:**
  - Public Qt APIs: `QDateTime`, `QDate`, `QTime`, `QTimeZone`, `QTest`.
  - Private headers: `qdatetime_p.h`, environment/timezone helpers, private comparison helpers.
  - Platform/timezone backends and system zone DB behavior (glibc, Windows, ICU, IANA data availability).
- **Integration role:**
  - Acts as a major regression net for core time semantics in Qt.
  - Encodes known backend differences using `QEXPECT_FAIL`/conditional skips rather than forcing uniformity where platform data differs.
  - Validates both legacy APIs (deprecated blocks) and newer chrono/timezone APIs.
- **Risks:**
  - High environment sensitivity (local timezone, tzdb quality/version, OS backend differences).
  - Historical/far-future tests are brittle against backend data limitations.
  - Very large monolithic file increases maintenance and triage complexity.
  - Mixed policy of strict checks plus conditional skips can hide regressions if assumptions drift.
- **Study notes:**
  - Read in clusters: ctor/validity, epoch conversion (`set/from*SinceEpoch`), arithmetic (`add*`), parsing/formatting (`toString/fromString`), DST transition suites, serialization (`QDataStream`), chrono interop.
  - Pay attention to comments around historical calendar/zone anomalies (Kiritimati, Alaska, Helsinki, CET assumptions).
  - `zoneIsCET` is a key pivot for many expectations; many tests are intentionally conditional.

### `sources/desktop/qtbase/tests/auto/corelib/time/qdatetime/tst_qdatetime_mac.mm`
- **Purpose:** Apple-specific conversion tests between `QDateTime` and Core Foundation/Foundation date types.
- **Important symbols/config:**
  - Function `tst_QDateTime_macTypes()`.
  - Tests `QDateTime <-> CFDateRef` and `QDateTime <-> NSDate`.
  - Uses `QMacAutoReleasePool` for Objective-C autorelease management.
- **Dependencies:** Apple frameworks (`CoreFoundation`, `Foundation`) and Qt mac private support (`qcore_mac_p.h`).
- **Integration role:** Invoked from `macTypes()` in the main test file, only on Darwin builds.
- **Risks:** Platform API bridging behavior may change across SDK/macOS versions; memory-management correctness is critical (`CFRelease`, autorelease pools).
- **Study notes:** Focus is round-trip fidelity and object lifetime independence after source `QDateTime` mutation.

