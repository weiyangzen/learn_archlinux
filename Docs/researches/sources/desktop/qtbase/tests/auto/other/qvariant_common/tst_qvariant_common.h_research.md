# Research: sources/desktop/qtbase/tests/auto/other/qvariant_common/tst_qvariant_common.h

Source group: `group-016447-2fa281475534`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/other/qvariant_common/tst_qvariant_common.h`

### Purpose
Shared test helper header for Qt’s `QVariant` auto-tests. It centralizes:
- message-capture/assertion logic for `QVariant` debug output format,
- reusable macro blocks for large `canConvert` data-table tests.

### Important symbols / configuration
- `class MessageHandler`
  - RAII install/restore of global Qt message handler via `qInstallMessageHandler`.
  - Constructor takes `typeId` and optional handler (default static `handler`).
  - `testPassed()` exposes static `ok` flag.
  - `handler(...)` validates debug message shape/content:
    - starts with `QVariant(`,
    - includes `Invalid` for `UnknownType` or type name from `QMetaType(currentId).name()`,
    - pointer types include `", 0x"`,
    - ends with `)`.
    - special-case early return for `Char`/`QChar` because embedded `'\0'` breaks normal length/string checks.
- Macro groups for table-driven conversion tests:
  - `TST_QVARIANT_CANCONVERT_DATATABLE_HEADERS`: declares `QTest` columns (`QVariant val` + many `bool` expected-cast flags).
  - `TST_QVARIANT_CANCONVERT_FETCH_DATA`: corresponding `QFETCH` lines.
  - `TST_QVARIANT_CANCONVERT_COMPARE_DATA`: bulk `QCOMPARE(val.canConvert(QMetaType(...)), ExpectedFlag)` assertions.
- Feature gate:
  - `#if QT_CONFIG(shortcut)` controls `QKeySequence` assertion via `QMETATYPE_QKEYSEQUENCE` macro.

### Dependencies
- Qt Test macros: `QVERIFY2`, `QCOMPARE`, `QTest::addColumn`, `QFETCH`.
- Qt Core/meta-type/debug infrastructure: `QVariant`, `QMetaType`, `QtMessageHandler`, `QtMsgType`, `QMessageLogContext`, `qInstallMessageHandler`.
- GUI-related metatypes referenced in conversion matrix (`QBrush`, `QPixmap`, `QPalette`, etc.), implying this header targets builds where those types are available in the test configuration.

### Integration role
- Intended as a common include for multiple `qvariant`-related test files to avoid duplicating large conversion matrices and message-format assertions.
- Encodes canonical expected behavior for `QVariant::canConvert` across many target metatypes.
- Helps keep test cases consistent when Qt metatype behavior changes.

### Risks / caveats
- Uses global static state (`currentId`, `ok`) and global message handler replacement; not thread-safe and can interfere with concurrent logging/tests.
- Macro-heavy approach is brittle to edit and hard to debug when a single line fails.
- Debug message assertions are partially format-coupled; even with comments saying format is unimportant, checks still rely on specific prefixes/suffixes and pointer text pattern.

### Study notes
- Useful file to understand Qt’s expected cross-type conversion surface for `QVariant`.
- The `Float` check intentionally reuses `DoubleCast` expectation, indicating shared conversion expectation in this suite.
- `QT_CONFIG(shortcut)` demonstrates how test expectations are made feature-conditional in Qt’s test infrastructure.

