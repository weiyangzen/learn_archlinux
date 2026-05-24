# Research: sources/desktop/qtbase/tests/auto/other/qcomplextext/android_testdata.qrc

Source group: `group-016439-cf3bd53d31c3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/other/qcomplextext/.gitignore`
- **Purpose:** Ignores the built test executable `tst_qcomplextext` in this test directory.
- **Important symbols/config:** Single ignore entry: `tst_qcomplextext`.
- **Dependencies:** Depends on build output naming convention matching this binary name.
- **Integration role:** Keeps local build artifacts out of version control for this specific auto-test.
- **Risks:** If target name changes, ignore rule may become stale and artifacts may appear in `git status`.
- **Study notes:** Very minimal, but confirms the canonical test binary name used by this folder.

### `sources/desktop/qtbase/tests/auto/other/qcomplextext/CMakeLists.txt`
- **Purpose:** Defines and configures the `tst_qcomplextext` Qt auto-test target and its test data handling.
- **Important symbols/config:** `qt_internal_add_test(tst_qcomplextext ...)`, `LIBRARIES` includes `Qt::CorePrivate`, `Qt::Gui`, `Qt::GuiPrivate`; `TESTDATA` includes `data`; Android resource embedding via `qt_internal_add_resource`; conditional `BUILTIN_TESTDATA` define via `qt_internal_extend_target(... CONDITION builtin_testdata ...)`.
- **Dependencies:** Qt internal build system macros, Qt private modules (`CorePrivate`, `GuiPrivate`), and data files under `data/`.
- **Integration role:** Bridges the test source with Qt’s CI/build framework and ensures data availability across normal and Android environments.
- **Risks:** Private Qt libs indicate internal API coupling; Android path relies on resource packaging consistency; `builtin_testdata` behavior is externally controlled and can change test I/O mode.
- **Study notes:** Good example of dual-path test data provisioning (filesystem + resource embedding).

### `sources/desktop/qtbase/tests/auto/other/qcomplextext/android_testdata.qrc`
- **Purpose:** Declares Android-embedded test resources for bidi conformance files.
- **Important symbols/config:** `<qresource prefix="/android_testdata">` with `data/BidiCharacterTest.txt` and `data/BidiTest.txt`.
- **Dependencies:** Qt resource system (`RCC`) and the two data files’ existence/paths.
- **Integration role:** Supports mobile execution where direct filesystem-based test data lookup may be unavailable.
- **Risks:** Path drift between `.qrc`, `CMakeLists.txt`, and actual files can silently break runtime lookup.
- **Study notes:** Mirrors the Android-specific resource list in CMake; consistency between both is critical.

### `sources/desktop/qtbase/tests/auto/other/qcomplextext/bidireorderstring.h`
- **Purpose:** Provides static bidi test vectors mapping logical input to expected visual output with base paragraph direction.
- **Important symbols/config:** `struct LV { name, logical, visual, basicDir }`; global `logical_visual[]`; sentinel terminator `{ 0, 0, 0, QChar::DirON }`.
- **Dependencies:** `QChar::Direction` enums from Qt; UTF-8 byte-escaped multilingual samples (Hebrew/Arabic/etc.), explicit embedding/override markers, bracket-pair edge cases.
- **Integration role:** Primary dataset for parameterized tests in `tst_qcomplextext.cpp` (`bidiReorderString_*`, cursor movement data feeds).
- **Risks:** Large hand-maintained corpus is error-prone; escaped-byte readability is low; expectations may drift from Unicode bidi spec updates.
- **Study notes:** Dataset is broad and intentionally stress-heavy (neutral chars, numbers, punctuation, embedding/override controls, brackets, mixed scripts).

### `sources/desktop/qtbase/tests/auto/other/qcomplextext/tst_qcomplextext.cpp`
- **Purpose:** Implements Qt auto-tests for complex text bidi reordering, cursor movement semantics, and conformance against Unicode bidi data files.
- **Important symbols/config:** Test class `tst_QComplexText`; slots `bidiReorderString*`, `bidiCursor*`, `bidiCharacterTest`, `bidiTest`; helper `testBidiString(...)`; mapper `unicodeForDirection(...)`; uses `QTEST_MAIN`.
- **Dependencies:** `QTest`, `QTextLayout`, private `QTextEngine` (`<private/qtextengine_p.h>`), `bidireorderstring.h`, test files `data/BidiCharacterTest.txt` and `data/BidiTest.txt`, `QFINDTESTDATA`.
- **Integration role:** Validates internal Qt bidi layout/reorder behavior and regression cases (including a named bug case `qtbug2795`) in automated test runs.
- **Risks:** Uses private API (`QTextEngine`) and fixed-size local arrays (`levels[256]`, `visualOrder[256]`, `levels[1024]`, `visual[1024]`), which assume bounded item counts; potential fragility if shaping/itemization expands. `bidiReorderString_data()` creates `isolateAndBoundary` but does not use it, and adds a row using `data` after sentinel traversal (null logical/visual pointers), which is suspicious and worth targeted verification.
- **Study notes:** Combines high-level cursor API checks with low-level reorder validation, plus parser-driven conformance tests from standard bidi test vectors.

