# Research: sources/desktop/qtbase/tests/auto/gui/text/qglyphrun/tst_qglyphrun.cpp

Source group: `group-016284-c01ea2ebc6f1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/gui/text/qglyphrun/CMakeLists.txt`

- **Purpose**: Defines the `tst_qglyphrun` auto test target for Qt GUI text/glyph run behavior.
- **Important symbols/configuration**:
  - Standalone guard: `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` sets local `cmake_minimum_required`, `project(...)`, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
  - Resource aliasing: `test.ttf` is aliased via `QT_RESOURCE_ALIAS`.
  - Test data bundle: `test.ttf` + `Ligatures.otf`, passed as `TESTDATA` and `BUILTIN_TESTDATA`.
  - Test target: `qt_internal_add_test(tst_qglyphrun ... LIBRARIES Qt::Gui)`.
- **Dependencies**: Qt internal test infrastructure (`Qt6BuildInternals` in standalone mode) and `Qt::Gui`.
- **Integration role**: Wires data files and source into Qt’s auto-test pipeline so glyph shaping/rendering tests run with deterministic fonts.
- **Risks**: Path-sensitive test data (`../../../shared/resources/test.ttf`); build failures if test resource locations or internal test macros change.
- **Study notes**: `BUILTIN_TESTDATA` is important for making font fixtures available consistently across environments.

---

### FILE: `sources/desktop/qtbase/tests/auto/gui/text/qglyphrun/Ligatures.otf`

- **Purpose**: Custom OpenType font fixture used to force deterministic ligature/decomposition behavior in `stringIndexes` and related glyph mapping tests.
- **Important symbols/configuration (observable from dump)**:
  - OpenType tables include `GSUB`, `GPOS`, `GDEF`, etc.
  - Name table strings show family/style like **`QtLigatures` / `QtLigatures Regular`**.
  - Contains `liga` feature (visible in GSUB-related text), enabling ligature substitutions.
- **Dependencies**: Loaded at runtime via `QFontDatabase::addApplicationFont(...)`; then selected by family name in tests.
- **Integration role**: Provides stable, known glyph substitution outcomes so tests can assert exact glyph IDs/string-index mappings (e.g., ligature and split-glyph cases).
- **Risks**:
  - Binary asset is opaque and hard to review manually.
  - If regenerated/changed, hardcoded expected glyph IDs in tests can break immediately.
- **Study notes**: Treat as golden test fixture; if behavior changes, verify GSUB/feature definitions and revalidate all numeric glyph-index expectations.

---

### FILE: `sources/desktop/qtbase/tests/auto/gui/text/qglyphrun/tst_qglyphrun.cpp`

- **Purpose**: Comprehensive unit/integration test suite for `QGlyphRun` correctness: construction semantics, copy/detach behavior, raw data handling, layout extraction, rendering parity, shaping metadata, and retrieval flags.
- **Important symbols/configuration**:
  - Entire suite gated by `#if !defined(QT_NO_RAWFONT)`.
  - `initTestCase()` loads `test.ttf` and verifies family `QtsSpecialTestFont`.
  - `stringIndexes()` loads `Ligatures.otf` (`QtLigatures`) and asserts exact glyph IDs + `stringIndexes()` mappings for ligature and decomposition scenarios.
  - Data-driven tests: `equalsOperator_data()/equalsOperator()`, `retrievalFlags_data()/retrievalFlags()`.
  - Rendering equivalence checks compare `QPixmap` output between `QTextLayout::draw()` and `QPainter::drawGlyphRun()`.
- **Dependencies**:
  - Qt modules/APIs: `QTest`, `QGlyphRun`, `QPainter`, `QTextLayout`, `QFontDatabase`, `QRawFont`, `QFontInfo`, `QPixmap`.
  - Runtime font fixtures: `test.ttf`, `Ligatures.otf`.
- **Integration role**: Regression net for text shaping/rendering pipeline interactions between `QTextLayout` and `QGlyphRun`, including retrieval API contracts (`RetrieveGlyphIndexes`, `RetrieveStringIndexes`, etc.).
- **Risks**:
  - Hardcoded glyph IDs (`233`, `71`, `74`, etc.) are tightly coupled to `Ligatures.otf` internals.
  - Platform-dependent shaping/fallback behavior appears in `defaultIgnorables()` comments; test already tolerates some variance.
  - `mixedScripts()` depends on Korean fonts existing; can skip in minimal environments.
  - Pixel equality comparisons can be sensitive to rendering backend differences, though same-process paired draws reduce this.
- **Study notes**:
  - Good reference for expected semantics of `QTextLayout::glyphRuns(from, length, flags)` slicing behavior.
  - `setRawData()` and copy/detach tests clarify ownership/implicit-sharing expectations for glyph buffers.
  - `defaultIgnorables()` and `objectReplacementCharacter()` capture edge-case shaping behavior worth preserving in future refactors.

