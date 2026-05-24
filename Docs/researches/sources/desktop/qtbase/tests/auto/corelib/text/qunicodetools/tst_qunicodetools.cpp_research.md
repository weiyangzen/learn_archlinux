# Research: sources/desktop/qtbase/tests/auto/corelib/text/qunicodetools/tst_qunicodetools.cpp

Source group: `group-016001-c3048a3b0ea5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/text/qunicodetools/CMakeLists.txt`

- **Purpose**: Defines the `tst_qunicodetools` Qt autotest target for Unicode text tooling behavior in `qtbase/corelib`.
- **Important symbols/configuration**:
  - Conditional standalone setup:
    - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` then declares `cmake_minimum_required(3.16)`, `project(...)`, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - Test target:
    - `qt_internal_add_test(tst_qunicodetools ...)`
    - Source: `tst_qunicodetools.cpp`
    - Link dependency: `Qt::CorePrivate` (private API usage is intentional here).
- **Dependencies**:
  - Qt build internals (`Qt6BuildInternals`) for standalone test mode.
  - Private Qt Core internals (`Qt::CorePrivate`), matching the test’s include of private Unicode headers.
- **Integration role**:
  - Hooks this Unicode boundary/classification regression test into Qt’s internal test infrastructure.
  - Supports both in-tree Qt builds and standalone test builds.
- **Risks**:
  - Reliance on private APIs can break if private interfaces change.
  - Build behavior depends on Qt-specific CMake macros (`qt_internal_add_test`) not portable outside Qt’s build system.
- **Study notes**:
  - `Qt::CorePrivate` link here is a strong signal that tested behavior is internal/implementation-level, not public API contract only.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/text/qunicodetools/tst_qunicodetools.cpp`

- **Purpose**: Validates Unicode segmentation/classification behavior used by Qt text processing:
  - Line break class mapping (`QUnicodeTables::lineBreakClass`)
  - Grapheme boundaries
  - Word boundaries
  - Sentence boundaries via `QUnicodeTools::initCharAttributes`.
- **Important symbols/configuration**:
  - Test class: `tst_QUnicodeTools : QObject` with QtTest slots.
  - `allSurrogatesHaveLineBreakClassSG()` checks every code point up to `QChar::LastValidCodePoint`, asserting surrogate points map to `LineBreak_SG`.
  - `lineBreakClass()` spot-checks multiple Unicode points and fallback mappings (e.g., AI/XX mapped to AL).
  - Helper: `verifyCharClassPattern(QString, qulonglong, QUnicodeTools::CharAttributeOptions)`
    - Runs `QUnicodeTools::initScripts` and `initCharAttributes`.
    - Compares computed boundary flags against bit patterns.
  - Data-driven test tables:
    - `graphemeBreakClass_data()`
    - `wordBreakClass_data()`
    - `sentenceBreakClass_data()`
  - Entry point: `QTEST_APPLESS_MAIN(tst_QUnicodeTools)`.
- **Dependencies**:
  - QtTest (`QTest`, `QFETCH`, `QVERIFY`, `QCOMPARE_EQ`).
  - Qt Core types (`QString`, `QChar`, `QList`, etc.).
  - Private headers:
    - `private/qunicodetables_p.h`
    - `private/qunicodetools_p.h`
  - `QCharAttributes` struct and `QUnicodeTools` internal enums/options.
- **Integration role**:
  - Regression coverage for internal Unicode boundary logic that impacts selection, tokenization, and sentence handling in higher-level text features.
  - Serves as a correctness guard when Unicode data tables or segmentation code changes.
- **Risks**:
  - Pattern encoding uses fixed-width integer masks (`qulonglong`): long strings risk exceeding bit capacity (guarded by `Q_ASSERT`, but only in debug/assert-enabled builds).
  - Coverage is example-based; may miss edge cases across full Unicode boundary rule sets.
  - Depends on private internals; refactors in `qunicodetools`/tables can require frequent test updates.
- **Study notes**:
  - The bit-pattern convention is central: one bit per code point position, with set bits meaning boundary start.
  - Test comments clarify behavioral intent (e.g., apostrophes/decimal separators in word breaks), useful for understanding expected segmentation policy.

