# Research: sources/desktop/qtbase/tests/auto/gui/util/qtexturefilereader/tst_qtexturefilereader.cpp

Source group: `group-016314-039e1f6740af`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/gui/util/qtexturefilereader/CMakeLists.txt`

**Purpose**
- Defines the `tst_qtexturefilereader` Qt auto-test target and wires in texture test assets.

**Important symbols / configuration**
- Conditional standalone setup:
  - If not building inside full Qt tree, sets `cmake_minimum_required(3.16)`, creates project, and `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
- `qtexturefilereader_resource_files`:
  - Enumerates `.ktx`, `.astc`, `.pkm`, and one invalid texture file used by tests.
- `qt_internal_add_test(tst_qtexturefilereader ...)`:
  - Sources: `tst_qtexturefilereader.cpp`
  - Libraries: `Qt::Gui`, `Qt::GuiPrivate`
  - Data delivery: `TESTDATA` + `BUILTIN_TESTDATA` (enables resource-style access like `:/texturefiles/...` in test code).

**Dependencies**
- Qt internal CMake test macros (`qt_internal_add_test`).
- `Qt::GuiPrivate` indicates use of private API (`qtexturefilereader_p.h` in test source).

**Integration role**
- Build-system bridge between texture fixture files and runtime test logic; without this file/data wiring, test cases in C++ cannot open the expected `:/texturefiles/*` resources.

**Risks**
- Tight coupling to exact fixture filenames/paths; renames break tests silently at runtime.
- Private Qt API linkage may break across internal refactors.

**Study notes**
- `BUILTIN_TESTDATA` is critical to understand why `QFile(":/...")` works in the test.
- File list maps directly to rows and scenarios in `checkHandlers_data`, `checkMetadata`, and `checkInvalid`.

---

### FILE: `sources/desktop/qtbase/tests/auto/gui/util/qtexturefilereader/tst_qtexturefilereader.cpp`

**Purpose**
- Verifies `QTextureFileReader` can parse multiple texture container formats and edge cases (valid data, metadata extraction, invalid input robustness).

**Important symbols / configuration**
- Test class: `tst_qtexturefilereader` (`QObject`, `Q_OBJECT`) with slots:
  - `checkHandlers_data()` sets table-driven fixtures.
  - `checkHandlers()` executes parser checks per row.
  - `checkMetadata()` validates KTX key/value metadata parsing.
  - `checkInvalid()` ensures invalid input does not crash and yields empty metadata.
- Data columns in `checkHandlers_data`:
  - `fileName`, `size`, `glFormat`, `glInternalFormat`, `glBaseInternalFormat` (declared), `levels`, `faces`, `dataOffsets`, `dataLengths`.
- Covered formats/files:
  - PKM (`pattern.pkm`), KTX (`car*.ktx`, cubemap), ASTC (`newlogo*.astc`), invalid KTX.
- Main validation API usage:
  - `QTextureFileReader::canRead()`, `read()`
  - `QTextureFileData::{isNull,isValid,size,glFormat,glInternalFormat,numLevels,numFaces,dataOffset,dataLength,keyValueMetadata}`

**Dependencies**
- Private header: `<private/qtexturefilereader_p.h>` (non-public Qt API).
- Qt Test framework: `<QTest>`, `QTEST_MAIN`.
- `QFile` + Qt resource system (`:/texturefiles/...`).

**Integration role**
- Acts as regression coverage for GUI texture-loading internals: format header interpretation, mip level accounting, cubemap face metadata, byte offsets/lengths, and malformed-file handling.

**Risks**
- `glBaseInternalFormat` is populated in test data but never fetched/asserted in `checkHandlers()`; potential coverage gap.
- Assertions rely on exact byte offsets/lengths; parser implementation or fixture regeneration changes can cause brittle failures.
- `checkInvalid()` only checks metadata emptiness and non-crash, not explicit invalid-state flags.

**Study notes**
- Strong example of Qt table-driven tests (`addColumn`/`addRow` + `QFETCH`).
- Offset/length checks imply expected packed layout behavior per mip level; useful when tracing parser changes.
- Metadata expectations include embedded NUL bytes (`"1\x0000"` etc.), showing parser preserves raw value payloads rather than treating them as plain text.

