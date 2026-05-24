# Research: sources/desktop/qtbase/tests/auto/corelib/text/qbytearrayapisymmetry/tst_qbytearrayapisymmetry.cpp

Source group: `group-015968-e03cc7ba4985`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/corelib/text/qbytearrayapisymmetry/BLACKLIST`

**Purpose**
- Declares expected test exclusions for platform-specific failures in this test module.

**Important symbols/configuration**
- Blacklisted test rows:
  - `toLongLong_QByteArray:many-0 max dec`
  - `toULongLong_QByteArray:many-0 max dec`
  - `toLongLong_QByteArrayView:many-0 max dec`
  - `toULongLong_QByteArrayView:many-0 max dec`
- Platform condition: `vxworks` only.

**Dependencies**
- Consumed by Qt test infrastructure’s blacklist mechanism (name matching `testFunction:dataRow`).

**Integration role**
- Keeps CI signal clean by suppressing known VxWorks-specific numeric parsing edge-case regressions without disabling whole test functions.

**Risks**
- Can hide real regressions if the underlying VxWorks issue gets fixed but blacklist remains.
- Row-name coupling is brittle: row renames in C++ test data can silently invalidate blacklist intent.

**Study notes**
- The excluded rows correspond to stress inputs with 512 leading zeroes before max integer strings; likely parser/buffer/path differences on VxWorks.


## `sources/desktop/qtbase/tests/auto/corelib/text/qbytearrayapisymmetry/CMakeLists.txt`

**Purpose**
- Build definition for auto-test `tst_qbytearrayapisymmetry`.

**Important symbols/configuration**
- Standalone guard:
  - If not building inside full Qt tree, sets `cmake_minimum_required(3.16)`, project, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
- Test target:
  - `qt_internal_add_test(tst_qbytearrayapisymmetry SOURCES tst_qbytearrayapisymmetry.cpp)`.

**Dependencies**
- Qt internal CMake API (`qt_internal_add_test`).
- `Qt6BuildInternals` when standalone.

**Integration role**
- Registers the test into Qt’s auto-test pipeline with a single source file.

**Risks**
- Internal CMake macro usage ties this target to Qt’s build internals (less portable outside Qt build ecosystem).

**Study notes**
- Minimal build surface: no extra libs listed here, implying default Qt test linkage from macro.


## `sources/desktop/qtbase/tests/auto/corelib/text/qbytearrayapisymmetry/tst_qbytearrayapisymmetry.cpp`

**Purpose**
- Verifies API behavior symmetry and semantic consistency between `QByteArray` and `QByteArrayView` across string operations, slicing/view ops, comparisons, and numeric conversions.

**Important symbols/configuration**
- Test class: `tst_QByteArrayApiSymmetry : QObject` with many `private slots`.
- Symmetry pattern:
  - Paired slot names like `foo_QByteArray_QByteArray`, `foo_QByteArray_QByteArrayView`, `foo_QByteArrayView_QByteArrayView`, backed by shared templated `foo_impl<...>()`.
- Core helper structure:
  - `_data()` methods define row tables via `QTest::addColumn`, `QTest::newRow`.
  - `_impl()` methods fetch and assert behavior via `QFETCH`, `QCOMPARE`, `QVERIFY`.
- Key tested APIs:
  - Search/match: `startsWith`, `endsWith`, `indexOf`, `lastIndexOf`, `contains`, `count`.
  - Ordering/equality/hash consistency: `compare`, relational operators, `qHash`.
  - Subrange ops: `sliced`, `first`, `last`, `chopped/chop`, `trimmed`.
  - Numeric parsing: `toShort`, `toUShort`, `toInt`, `toUInt`, `toLong`, `toULong`, `toLongLong`, `toULongLong`, `toFloat`, `toDouble`.
- Boundary tooling:
  - `decNext()` generates just-out-of-range decimal values for overflow tests.
  - Extensive base handling (0, 2..36), prefixes (`0x`, octal leading `0`), whitespace/sign/junk handling.
- Data fixtures:
  - Null/empty and literal byte arrays (`a`, `A`, `abc`, `aBc`, etc.).
  - `globalChar` and `fromRawData` rows to stress non-owning and length-bounded parsing semantics.
- Entry point:
  - `QTEST_APPLESS_MAIN(tst_QByteArrayApiSymmetry)`.

**Dependencies**
- Qt Test framework (`QTest`, `QCOMPARE`, `QVERIFY`, data-driven API).
- Qt Core text containers (`QByteArray`, `QByteArrayView`), hashing (`qHash`), numeric limits from STL.
- MOC include for QObject metaobject (`tst_qbytearrayapisymmetry.moc`).

**Integration role**
- Acts as regression/spec lock for cross-type API compatibility in Qt Core text layer.
- Especially important for maintaining behavioral parity when adding or optimizing `QByteArrayView` paths.

**Risks**
- Very broad, dense file: high maintenance cost and potential for row-name fragility (affects blacklist mapping).
- Some behavior is intentionally “perverse” and documented in comments, so future refactors may accidentally “fix” behavior and break compatibility.
- Platform/word-size conditionals (`sizeof(int)`, `sizeof(long)`) increase cross-platform result variance and debugging complexity.
- Exact floating-point comparisons in some cases can be sensitive, though test comments acknowledge tolerance caveats.

**Study notes**
- The file is structured around reusable templated assertions; adding new API symmetry checks should follow `*_data` + templated `*_impl` + type-paired slots.
- Null-vs-empty semantics are a recurring contract axis; many rows explicitly encode those distinctions.
- Numeric parsing coverage is unusually strong for edge cases (base autodetect, prefixes, sign rules, overflow boundaries, raw-data truncation).

