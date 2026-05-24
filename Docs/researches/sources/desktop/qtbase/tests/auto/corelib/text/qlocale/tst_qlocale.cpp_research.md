# Research: sources/desktop/qtbase/tests/auto/corelib/text/qlocale/tst_qlocale.cpp

Source group: `group-015977-a3a3c0fad45e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/text/qlocale/.gitignore`
- **Purpose:** Excludes built test artifacts from source control.
- **Important entries:** `tst_qlocale`, `syslocaleapp/syslocaleapp`, `syslocaleapp/syslocaleapp.exe`.
- **Integration role:** Keeps the `qlocale` auto-test tree clean across Unix/Windows builds.
- **Risk/study note:** If binary names/paths change in CMake targets, this file must be updated to avoid dirty working trees.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/text/qlocale/CMakeLists.txt`
- **Purpose:** Build wiring for the `tst_qlocale` test and optional helper app.
- **Important configuration:**
- `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` bootstraps standalone test mode with `Qt6BuildInternals` + `STANDALONE_TEST`.
- Always adds `test/`.
- Adds `syslocaleapp/` only when `QT_FEATURE_process` is enabled.
- **Dependencies:** CMake 3.16+, Qt internal test infrastructure, `process` feature gate.
- **Integration role:** Ensures system-locale tests that require subprocess execution are compiled only when supported.
- **Risk/study note:** Behavior coverage differs by feature set (`process` off skips subprocess-based locale caching tests).

## FILE: `sources/desktop/qtbase/tests/auto/corelib/text/qlocale/tst_qlocale.cpp`
- **Purpose:** Comprehensive QtTest suite for `QLocale` behavior: construction, parsing/formatting numbers, date/time, calendars/time zones, scripts/languages/territories, case conversion, currency, list patterns, and system locale behavior.
- **Important symbols/configuration:**
- `class tst_QLocale : QObject` with extensive `_data()` + test-slot pattern.
- `TransientLocale` alias from `QTestLocaleChange::TransientLocale` to isolate libc locale side effects.
- `europeanTimeZone` constructor probe gates CET/CEST-specific assertions.
- `runSysApp`/`runSysAppTest` helpers execute `syslocaleapp` in a clean environment for uncached system-locale checks.
- Heavy compile-time gating: `QT_CONFIG(process)`, `QT_CONFIG(timezone)`, `QT_CONFIG(icu)`, OS-specific blocks (`WIN`, `DARWIN`, `ANDROID`, etc.).
- Known expected failures are documented via `QEXPECT_FAIL` (e.g., QTBUG-87111, QTBUG-2163, QTBUG-131489, QTBUG-138705).
- **Dependencies:**
- Public Qt APIs: `QLocale`, `QDateTime`, `QTimeZone`, `QProcess`, `QTest`.
- Private/internal: `qlocale_p.h`, `qcomparisontesthelper_p.h`, shared `localechange.h`.
- C/C++ runtime pieces for floating-point exception checks (`fenv.h`, `math.h`, limits).
- **Integration role:** Acts as the primary regression net for locale semantics in `qtbase/corelib/text`, including platform backend interactions (ICU/system APIs).
- **Risks:**
- Locale-data drift (CLDR/ICU/system updates) can break string-literal expectations.
- Platform/timezone variability causes conditional behavior and potential flakiness.
- Some tests mutate system locale settings on Windows (restored via RAII helper), so teardown correctness is critical.
- Non-BMP and locale-specific case-mapping bugs are acknowledged but still partially unresolved.
- **Study notes:**
- Read in clusters: constructor resolution (`ctor*`), numeric conversion (`toReal_data`, `stringToDouble/Float`, `*ToString`), date/time parse-format roundtrips, locale-code mappings (`languageToCode`, `codeToLanguage`, BCP47/UI tags), and system-locale subprocess tests.
- The file encodes many historical regressions; test names and QTBUG comments are key for intent.

