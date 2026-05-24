# Research: sources/desktop/qtbase/tests/auto/corelib/text/qstringapisymmetry/tst_qstringapisymmetry.cpp

Source group: `group-015984-7d79535ca269`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/corelib/text/qstringapisymmetry/.gitignore`
- **Purpose:** Ignores the built test executable `tst_qstringapisymmetry`.
- **Important symbols/config:** Single ignore entry `tst_qstringapisymmetry`.
- **Dependencies:** None.
- **Integration role:** Keeps local build artifacts out of version control for this test directory.
- **Risks:** If binary naming changes, stale artifacts may stop being ignored.
- **Study notes:** Trivial housekeeping file; no behavior impact.

## `sources/desktop/qtbase/tests/auto/corelib/text/qstringapisymmetry/CMakeLists.txt`
- **Purpose:** Defines and wires the `tst_qstringapisymmetry` auto-test target.
- **Important symbols/config:**  
  - Conditional standalone setup (`QT_BUILD_STANDALONE_TESTS`, `QT_BUILDING_QT`).
  - `qt_internal_add_test(tst_qstringapisymmetry ...)`.
  - Source file: `tst_qstringapisymmetry.cpp`.
  - Link dependency: `Qt::CorePrivate`.
- **Dependencies:** Qt build internals (`Qt6BuildInternals`, `STANDALONE_TEST`) and private Core APIs.
- **Integration role:** Registers this test in Qt’s test infrastructure; allows in-tree and standalone execution.
- **Risks:** Reliance on `Qt::CorePrivate` can break with private API refactors.
- **Study notes:** Minimal build glue; most logic is in the `.cpp`.

## `sources/desktop/qtbase/tests/auto/corelib/text/qstringapisymmetry/tst_qstringapisymmetry.cpp`
- **Purpose:** Large symmetry/consistency test suite for string APIs across Qt and std/string-like types, encodings, and overload sets.
- **Important symbols/config:**  
  - Compile-time behavior flags: `QT_USE_QSTRINGBUILDER`, ASCII-cast macro undefines, `IF_CHAR8T`.
  - Test class: `tst_QStringApiSymmetry` with extensive `Q_SLOTS` matrix.
  - Conversion factory templates: `make<T>(QStringView, QLatin1String, QByteArray)` and specializations for `QString`, `QStringView`, `QLatin1String`, `QByteArray(View)`, pointers, `QUtf8StringView`, `QAnyStringView`, std strings/views, scalar char types.
  - Core helper families: `compare_*`, `member_compare_*`, `startsWith_*`, `endsWith_*`, `arg1_*`, `split_*`, `tok_*`, `replace_split_*`, slicing family (`mid/left/right/sliced/first/last/chop`), `trimmed_*`, numeric conversion (`toNumber*`), search family (`indexOf/contains/lastIndexOf/count`), regex consistency tests, encoding conversion (`toLocal8Bit/toLatin1/toUtf8/toUcs4`), `isValidUtf8_*`.
  - Locale-sensitive tests use `QTestLocaleChange::TransientLocale` and `QString::localeAwareCompare`.
- **Dependencies:** `QtTest`, Core text types (`QString`, `QStringView`, `QLatin1String`, `QUtf8StringView`, `QAnyStringView`, `QByteArray(View)`), tokenizer APIs (`qTokenize`, `QStringTokenizer`), regex (`QRegularExpression`), locale helper include from shared tests, C locale APIs.
- **Integration role:** Regression net for API parity and overload-resolution stability in core text handling; protects behavior across UTF-16/UTF-8/Latin-1 pathways and null/empty semantics.
- **Risks:**  
  - Locale tests are environment-dependent and may skip unless locales are installed/active.  
  - Very large combinatorial matrix increases maintenance and compile/runtime cost.  
  - Feature-gated paths (`char8_t`, `QT_BYTEARRAY_CONVERTS_TO_STD_STRING_VIEW`, `NOT_YET_IMPLEMENTED`) can hide gaps across toolchains/configs.  
  - Some behavior is intentionally asymmetric for historical reasons (e.g., `QByteArray` `left/right` edge cases), easy to misinterpret as bugs.
- **Study notes:** Best read by test-family blocks rather than linearly. Start with `make<>` conversions and `compare_impl()` to understand the shared execution pattern, then inspect each `_data` + `_impl` pair as a reusable template across type combinations.

