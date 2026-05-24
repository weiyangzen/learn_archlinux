# Research: sources/desktop/qtbase/tests/auto/gui/text/qfont/datastream.515

Source group: `group-016279-c7c3ff2d4d55`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/gui/text/qfont/.gitignore`
- **Purpose**: Ignores the built test executable `tst_qfont` in this directory.
- **Important config**: Single entry `tst_qfont`.
- **Dependencies**: Build artifact naming from Qt test build system.
- **Integration role**: Keeps local/build outputs out of version control.
- **Risks**: If binary name changes, stale artifacts may start showing up in `git status`.
- **Study notes**: Minimal file; behavior is entirely conventional Git ignore semantics.

### `sources/desktop/qtbase/tests/auto/gui/text/qfont/BLACKLIST`
- **Purpose**: Marks known platform-specific failures/skips for selected test cases.
- **Important config**:
  - `defaultFamily:cursive` and `defaultFamily:fantasy` blacklisted on `centos`, `b2qt`.
  - `familyNameWithCommaQuote:*` variants blacklisted on `vxworks`.
  - References `QTBUG-130738` for traceability.
- **Dependencies**: Qt test blacklist parser and test function/data-row naming conventions.
- **Integration role**: Stabilizes CI by suppressing known environment-dependent failures.
- **Risks**: Blacklist can hide regressions if not periodically revalidated.
- **Study notes**: Row-scoped naming ties directly to `QTest::newRow(...)` labels in `tst_qfont.cpp`.

### `sources/desktop/qtbase/tests/auto/gui/text/qfont/CMakeLists.txt`
- **Purpose**: Defines the `tst_qfont` autotest target and its test data resources.
- **Important symbols/configuration**:
  - Standalone-test bootstrap (`Qt6BuildInternals`, `STANDALONE_TEST`).
  - Resource alias for `testfont_variable.ttf`.
  - `TESTDATA`: `datastream.515`, `weirdfont.otf`, variable font file.
  - Links `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`, `Qt::TestPrivate`; conditionally `Qt::Widgets`.
- **Dependencies**: Qt internal CMake APIs (`qt_internal_add_test`, `qt_internal_extend_target`).
- **Integration role**: Wires fixture assets and private Qt modules required by deep QFont behavior tests.
- **Risks**: Private module coupling can break when internals move; resource path changes can silently break runtime fixture lookup.
- **Study notes**: `BUILTIN_TESTDATA` indicates fixtures are bundled for test execution portability.

### `sources/desktop/qtbase/tests/auto/gui/text/qfont/datastream.515`
- **Purpose**: Binary fixture for Qt 5.15 `QDataStream` serialization compatibility.
- **Important content (inferred from paired test assertions)**:
  - Encodes a `QFont` with family list: `FirstFamily`, `OtherFamily1`, `OtherFamily2`.
  - Point size expected as `12`.
- **Dependencies**: `QDataStream` versioned read/write behavior for `QFont`.
- **Integration role**: Used by `deserializeQt515()` to verify backward-compatible decode and byte-for-byte re-encode stability.
- **Risks**: Extremely sensitive to serialization format changes; intentional format updates require fixture/test updates together.
- **Study notes**: Best interpreted via Qt stream APIs, not manual binary parsing.

### `sources/desktop/qtbase/tests/auto/gui/text/qfont/tst_qfont.cpp`
- **Purpose**: Comprehensive regression/compatibility test suite for `QFont` behavior across API, parsing, serialization, fallback, sharing, and variable-font features.
- **Important symbols/configuration**:
  - Test class `tst_QFont` with many slots grouped around:
    - Basic API semantics: `getSetCheck`, `compare`, `resolve`, `isCopyOf`, `sharing`.
    - Font matching/fallback: `exactMatch`, `defaultFamily`, `familyNameWithCommaQuote`, `setFamilies*`.
    - String and stream compatibility: `toAndFromString`, `fromString*`, `serialize*`, `deserializeQt515`.
    - Advanced font metadata: `featureAccessors`, `tagCompares`, `variableAxes`.
  - Helpers:
    - `getPlatformGenericFont()` shells out to `fc-match` on Unix+Fontconfig.
    - `msgNotAcceptableFont()` constructs assertion diagnostics.
  - Uses private APIs: `QFontPrivate`, `QGuiApplicationPrivate`, `QPlatformFontDatabase`.
  - Platform gates and expected-fail annotations via `QSKIP`/`QEXPECT_FAIL`.
- **Dependencies**:
  - Qt Test framework, Qt GUI/font stack, optional Qt Widgets.
  - Test fixtures: `datastream.515`, `weirdfont.otf`, `testfont_variable.ttf`.
  - Runtime system fonts and platform font backend capabilities.
- **Integration role**: Guards cross-version and cross-platform font behavior in `qtbase`, including edge-case parsing and internals-sensitive sharing logic.
- **Risks**:
  - Platform/font-environment variability can cause flaky outcomes.
  - External process dependency (`fc-match`) can fail or differ by distro.
  - Private API usage makes tests fragile to internal refactors.
  - Strict serialized-byte equality is brittle but intentional for compatibility guarantees.
- **Study notes**:
  - The `fromString` compatibility rows are a useful map of format evolution (Qt 5.15, 6.0, 6.11 fields).
  - `featureAccessors` and `variableAxes` show modern OpenType/variable-font API expectations.

### `sources/desktop/qtbase/tests/auto/gui/text/qfont/weirdfont.otf`
- **Purpose**: Fixture font used to test unusual family-name parsing/selection (quotes, commas, escaped quotes).
- **Important content (visible metadata in dump)**:
  - Family/style naming includes a deliberately odd family like `'My, weird'' font name',` with `Regular`.
  - Appears generated with FontCreator (metadata string present).
- **Dependencies**: Loaded via `QFontDatabase::addApplicationFont` and used by family-selection tests.
- **Integration role**: Ensures `QFont` handles delimiter-heavy family names correctly in constructor/setter paths.
- **Risks**:
  - Binary fixture corruption/replacement would invalidate edge-case coverage.
  - Parser behavior differences across platforms/backends may still require blacklist handling.
- **Study notes**: Treat as opaque binary asset; the key value is the crafted naming metadata, not glyph design.

