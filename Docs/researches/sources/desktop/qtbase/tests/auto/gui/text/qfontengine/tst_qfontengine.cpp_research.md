# Research: sources/desktop/qtbase/tests/auto/gui/text/qfontengine/tst_qfontengine.cpp

Source group: `group-016282-943b0e3c7782`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/gui/text/qfontengine/CMakeLists.txt`

**Purpose**
Defines the `tst_qfontengine` auto test target and wires font test assets into the test runtime.

**Important symbols / configuration**
- Standalone gating:
  - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` sets up `cmake_minimum_required`, `project(...)`, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
- Resource aliasing:
  - `set_source_files_properties(... QT_RESOURCE_ALIAS ...)` for:
    - `test.ttf`
    - `testfont.ttf`
    - `testfont_variable.ttf`
- Test target:
  - `qt_internal_add_test(tst_qfontengine ...)`
  - `TESTDATA` uses `testfonts_resource_files`
  - `LIBRARIES`: `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`
  - `BUILTIN_TESTDATA` indicates bundled test data handling.

**Dependencies**
- Qt internal test build macros and Qt6 build internals.
- Private Qt modules (`CorePrivate`, `GuiPrivate`) indicate internal API test coupling.

**Integration role**
This file is the build-system entrypoint that ensures the C++ test can load deterministic font fixtures and link internal font engine APIs.

**Risks**
- Reliance on private libs/macros can break with internal refactors.
- Relative resource paths (`../../../shared/resources/...`) are layout-sensitive.

**Study notes**
- `BUILTIN_TESTDATA` + `QFINDTESTDATA` behavior is key to understanding how font files are located at runtime across build modes.


### FILE: `sources/desktop/qtbase/tests/auto/gui/text/qfontengine/tst_qfontengine.cpp`

**Purpose**
Validates low-level `QFontEngine` behavior (glyph count/index/name lookup and reverse lookup) across platform font backends, using deterministic embedded test fonts (or system fonts in benchmark mode).

**Important symbols / configuration**
- `tst_QFontEngine` test class with Qt Test slots:
  - data setup: `initTestCase_data`, `data`
  - lifecycle: `init`, `cleanup`, `setupApplication`
  - checks: `glyphCount`, `glyphIndex`, `glyphName`, `findGlyph`
- `Candidate` struct encapsulates a test row:
  - `rowName` format: `"glyphName@family"`
  - expected values: glyph count, Unicode codepoint (`ucs4`), glyph index.
  - helpers: `familyName()`, `glyphName()`, `font()`, `isFontAvailable()`, `fontEngine()`.
- Backend matrix (`initTestCase_data`):
  - Windows: DirectWrite, GDI, FreeType
  - Darwin: CoreText, FreeType
  - Else: FreeType
- Test fonts loaded in `init()` via `QFontDatabase::addApplicationFont(QFINDTESTDATA(...))`:
  - `QtsSpecialTestFont`, `QtBidiTestFont`, `QtTestVariableFont`
- Uses private API:
  - `QFontPrivate::get(...)->engineForScript(...)`
  - `<QtGui/private/qfontengine_p.h>`, `<QtGui/private/qfont_p.h>`
- Dual-use source pattern:
  - Conditional compile with `QFONTENGINE_BENCHMARK` / `QFONTENGINE_COMMON` so benchmark project can share class/setup.

**Dependencies**
- Qt Test (`QTest`), GUI stack (`QGuiApplication`, `QFontDatabase`, `QFontInfo`).
- Internal/private QtGui font engine interfaces.
- Runtime availability of specified test fonts or optional system fonts in benchmark mode.

**Integration role**
Acts as a cross-backend regression test for font engine contract correctness, verifying backend-selected `QFontEngine::Type` and consistent glyph mapping semantics across loaded fonts.

**Risks**
- Backend-sensitive behavior can be platform/version fragile.
- Comment notes variable font family enumeration inconsistency (macOS vs Windows), potential known bug area.
- `data()` comment indicates it runs once per test function even with global engine variations; this can hide assumptions about per-engine row generation.
- Benchmark-mode reliance on external/system icon fonts is inherently unstable over time.

**Study notes**
- `NoFontMerging` is intentional to avoid fallback glyph resolution contaminating expected indices.
- Edge coverage includes:
  - `.notdef`
  - UCS-4 > `0xFFFF` (`0x1034A`)
  - invalid glyph index/name behavior (`max glyph_t`, nonexistent glyph name).
- `setupApplication()` dynamically constructs `-platform ...:fontengine=...` args to force backend selection, which is central to how per-engine validation is achieved.

