# Research: sources/desktop/qtbase/tests/auto/corelib/time/qtimezonebackend/tst_qtimezonebackend.cpp

Source group: `group-016034-e2570628eda7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/time/qtimezonebackend/CMakeLists.txt`

- **Purpose:** Defines `tst_qtimezonebackend` as an internal Qt auto-test for timezone backend behavior.
- **Important symbols/config:**
  - Bootstraps standalone mode when not building inside full Qt (`QT_BUILD_STANDALONE_TESTS`, `QT_BUILDING_QT`).
  - `qt_internal_add_test(tst_qtimezonebackend ...)` with source `tst_qtimezonebackend.cpp`.
  - Strict compile defines: `QT_NO_CAST_FROM_ASCII`, `QT_NO_CAST_TO_ASCII`, `QT_NO_FOREACH`, `QT_NO_KEYWORDS`.
  - Base link: `Qt::CorePrivate`.
  - Conditional ICU link via `qt_internal_extend_target(... CONDITION QT_FEATURE_icu ...)` to `ICU::i18n`, `ICU::uc`, `ICU::data`.
- **Dependencies:** Qt build internals (`Qt6BuildInternals`, standalone test component), Qt Core private APIs, optional ICU libs.
- **Integration role:** Build-system gatekeeper that ensures this test compiles across Qt-internal and standalone test environments, and only adds ICU linkage when enabled.
- **Risks:**
  - Uses private Qt API linkage (`Qt::CorePrivate`), so API churn can break test builds.
  - ICU feature mismatch (feature on, libs unavailable) can fail link stage.
- **Study notes:** This file mostly controls portability/feature wiring; actual behavioral coverage is all in `tst_qtimezonebackend.cpp`.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/time/qtimezonebackend/tst_qtimezonebackend.cpp`

- **Purpose:** Cross-backend correctness tests for `QTimeZone` internals (`QTimeZonePrivate` and backend private classes), including ID validation, display-name parsing, offsets, DST, and transitions.
- **Important symbols/config:**
  - Test class: `tst_QTimeZoneBackend` with slots:
    - Generic: `isValidId*`, `roundtripDisplayNames*`.
    - Backend-specific: `icuTest`, `tzTest`, `macTest`, `winTest`.
  - Helper methods: `testCetPrivate(const QTimeZonePrivate&)`, `testEpochTranPrivate(const QTimeZonePrivate&)`.
  - Macro gates:
    - `USING_WIN_TZ` only on Windows without ICU/tzdb.
    - `EXHAUSTIVE_ZONE_DISPLAY` optional heavy coverage (disabled by default).
    - `ZONE_DNAME_CHECK` helper for name assertions.
  - Uses Qt private API heavily: `<private/qtimezoneprivate_p.h>`, backend private classes (`QIcuTimeZonePrivate`, `QTzTimeZonePrivate`, `QMacTimeZonePrivate`, `QWinTimeZonePrivate`, `QUtcTimeZonePrivate`).
- **Dependencies:**
  - Qt Test (`QTest`), Qt Core time/locale classes, scope guard.
  - Platform + feature-conditioned behavior: ICU, Unix tz backend, Darwin backend, Windows backend, tzdb toggles.
  - Host timezone database/ICU data quality impacts outcomes.
- **Integration role:** Validates that backend implementations conform to shared semantic expectations (CET baseline and epoch transition behavior), and that parsing/display-name lookup utilities in `QTimeZonePrivate` remain stable across locales and platform backends.
- **Risks:**
  - Potential platform flakiness from OS tzdata/version differences (explicitly acknowledged in comments).
  - Some assertions intentionally disabled behind `if constexpr (debug)` because names vary by ICU/OS version.
  - Transition tests around historical/future boundaries can drift with tzdata updates.
  - Windows backend known divergence near epoch transition date is tolerated with conditional assertion logic.
- **Study notes:**
  - `isValidId_data()` documents accepted IANA-like ID grammar and Android/ICU-specific length tolerance.
  - `roundtripDisplayNames()` is a key parser robustness test: verifies prefix extraction against long localized names plus appended noise.
  - `tzTest()` includes valuable regression cases for POSIX `TZ` parsing (`QTBUG-135109`, permanent DST rule parsing, odd offsets, non-letter abbreviations).
  - `testCetPrivate()` is the canonical backend contract template; `testEpochTranPrivate()` probes correctness near 1970 and optional pre-epoch support.

