# Research: sources/desktop/qtbase/tests/auto/gui/text/qtextformat/tst_qtextformat.cpp

Source group: `group-016294-ce54a85b107a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/gui/text/qtextformat/.gitignore`
- **Purpose**: Ignores the built test binary `tst_qtextformat` in this test directory.
- **Important symbols/configuration**: Single ignore entry: `tst_qtextformat`.
- **Dependencies**: Indirectly tied to local build artifacts naming from Qt test build rules.
- **Integration role**: Keeps generated test executable out of source control during local/CI builds.
- **Risks**: If target name changes, stale artifacts may stop being ignored.
- **Study notes**: Cross-check with actual target name in CMake (`qt_internal_add_test(tst_qtextformat)`), which currently matches.

### `sources/desktop/qtbase/tests/auto/gui/text/qtextformat/CMakeLists.txt`
- **Purpose**: Defines build/setup for the `tst_qtextformat` auto test.
- **Important symbols/configuration**:
  - Standalone guard: `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)`.
  - Minimum CMake 3.16 and `find_package(Qt6BuildInternals ... STANDALONE_TEST)` for out-of-tree test builds.
  - Test target: `qt_internal_add_test(tst_qtextformat ...)`.
  - Sources: `tst_qtextformat.cpp`.
  - Linked libs: `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`.
- **Dependencies**: Qt internal test macros and private Qt modules (`CorePrivate`, `GuiPrivate`).
- **Integration role**: Registers this test with Qt’s test infrastructure and ensures private API access needed by the test source.
- **Risks**: Private library linkage makes the test sensitive to internal API refactors.
- **Study notes**: Confirm whether private-link usage is strictly required by includes in test source (`qtextformat_p.h`).

### `sources/desktop/qtbase/tests/auto/gui/text/qtextformat/tst_qtextformat.cpp`
- **Purpose**: Regression/behavior test suite for `QTextFormat` and `QTextCharFormat` semantics, especially property resolution, font mapping, serialization compatibility, and text layout/tab behavior.
- **Important symbols/configuration**:
  - Test class: `tst_QTextFormat` with many `private slots`.
  - Conditional compilation:
    - `#if QT_CONFIG(settings)` enables `testQTextCharFormat()` (historic crash path via `QSettings`/`QDataStream` deserialization).
    - `#ifndef QT_NO_DATASTREAM` enables `dataStreamCompatibility()`.
  - Uses private API: `#include <private/qtextformat_p.h>` and `QTextFormatCollection` tests.
  - Entrypoint: `QTEST_MAIN(tst_QTextFormat)`.
- **Dependencies**:
  - Qt Test (`QTest`, `QCOMPARE`, `QVERIFY`), Qt Gui/Text stack (`QTextDocument`, `QTextCursor`, `QTextLayout`, format classes), and optionally `QSettings`/`QDataStream`.
  - Relies on format property IDs like `FontUnderline`, `TextUnderlineStyle`, legacy IDs (`OldFontStretch`, etc.).
- **Integration role**:
  - Guards backward compatibility of text-format serialization across stream versions (current vs `Qt_5_15`).
  - Verifies precedence rules between legacy/new underline properties.
  - Verifies font resolve behavior against document default font and property mutation.
  - Verifies tab stops affect layout cursor positions.
  - Verifies newer font feature/variable-axis plumbing through `QTextCharFormat`.
- **Risks**:
  - High coupling to internal property semantics and numeric property IDs; internal changes can break tests even if public behavior is acceptable.
  - Some assertions are behavior-specific (e.g., exact fallback/resolve expectations) and may be brittle across font engine/platform differences.
  - Serialization tests depend on exact compatibility mappings; any migration bug can silently break old-document interoperability.
- **Study notes**:
  - Key high-value areas: `resolveFont()`, `setFont()/setFont_collection()`, and `dataStreamCompatibility()` for compatibility regressions.
  - If failures appear, inspect `QTextFormat` property map evolution and `QFont::resolveMask()` handling first.
  - For layout/tab regressions, focus on `testTabsUsed()` and interactions with `QTextOption::tabs()`.

