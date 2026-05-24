# Research: sources/desktop/qtbase/tests/auto/corelib/io/qdataurl/arrow-down-16.png

Source group: `group-015101-73728ca2e628`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/corelib/io/qdataurl/CMakeLists.txt`

- **Purpose:** Declares the `tst_qdataurl` Qt auto-test target for `qdataurl` decoding behavior.
- **Important symbols/configuration:**  
  - `qt_internal_add_test(tst_qdataurl ...)` registers the test.  
  - `SOURCES tst_qdataurl.cpp` binds the test implementation.  
  - `LIBRARIES Qt::CorePrivate` links private Core APIs (not public ABI).  
  - `TESTDATA "arrow-down-16.png"` ensures fixture deployment to test runtime.
  - Conditional bootstrap for standalone mode: `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
- **Dependencies:** CMake (>=3.16 in standalone path), Qt6 build internals, Qt Core private module.
- **Integration role:** Connects this test into Qt’s internal test harness and makes image fixture discoverable via Qt test data lookup.
- **Risks:** Reliance on `Qt::CorePrivate` and internal macros can break with internal refactors; standalone/non-standalone path differences may hide config issues.
- **Study notes:** This file is purely build wiring; behavior validation lives entirely in `tst_qdataurl.cpp`.

---

### `sources/desktop/qtbase/tests/auto/corelib/io/qdataurl/arrow-down-16.png`

- **Purpose:** Binary PNG fixture used to validate round-trip/base64 decoding of non-text payloads in `data:` URLs.
- **Important symbols/configuration:** Not source code; file is referenced by `QFINDTESTDATA("arrow-down-16.png")` and `TESTDATA` in CMake.
- **Dependencies:** Test packaging/staging must include this asset; runtime file I/O in test depends on correct path resolution.
- **Integration role:** Provides realistic binary payload for `data:image/png;base64,...` case to verify exact decoded bytes.
- **Risks:** Missing/relocated fixture causes test failure at `QVERIFY(img.open(...))`; any asset change alters expected payload bytes.
- **Study notes:** Serves as a deterministic binary sample; no semantic logic inside the file itself.

---

### `sources/desktop/qtbase/tests/auto/corelib/io/qdataurl/tst_qdataurl.cpp`

- **Purpose:** Data-driven unit test for `qDecodeDataUrl()` parsing/decoding behavior across valid, malformed, and edge-case `data:` URLs.
- **Important symbols/configuration:**  
  - Includes private header: `private/qdataurl_p.h` (tests internal API).  
  - Test class `tst_QDataUrl` with slots `decode_data()` and `decode()`.  
  - `QTest::addColumn` + `QTest::newRow` define parameterized cases (`input`, `result`, `mimeType`, `payload`).  
  - Uses `QUrl`, `qDecodeDataUrl(...)`, and asserts `result/mimeType/payload/nullness`.
- **Dependencies:** Qt Test framework (`QTest`), Qt Core (`QUrl`, `QByteArray`, `QFile`), literals namespace (`Qt::Literals`), testdata PNG fixture.
- **Integration role:** Regression net for parser robustness and compatibility behavior, including:
  - malformed URL rejection (`nonData`, bad host forms, missing comma),
  - MIME/charset handling defaults and case-insensitivity,
  - percent-decoding semantics,
  - tolerant handling of nonsensical charset forms (“don’t crash” expectations),
  - binary base64 image payload decode.
- **Risks:**  
  - Tests encode current permissive behavior (including “nonsense result” rows), which may lock in questionable parsing semantics.  
  - Private API coupling means churn risk when internals change.  
  - MIME normalization expectations are specific; parser refactors may cause broad test updates.
- **Study notes:**  
  - Default MIME expectation is effectively `text/plain;charset=US-ASCII` when unspecified.  
  - Test explicitly treats `QByteArray` nullness as significant (`isNull()` compare), indicating API contract sensitivity beyond content equality.

