# Research: sources/desktop/qtbase/tests/auto/corelib/kernel/qmimedata/tst_qmimedata.cpp

Source group: `group-015289-0ac5340ececc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## File: `sources/desktop/qtbase/tests/auto/corelib/kernel/qmimedata/CMakeLists.txt`

**Purpose**
Defines the `tst_qmimedata` auto-test target for QtBase, with support for both in-tree Qt builds and standalone test builds.

**Important Symbols / Configuration**
- `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)`: standalone fallback path.
- `cmake_minimum_required(VERSION 3.16)` / `project(tst_qmimedata LANGUAGES CXX)`: local project bootstrap when not in main Qt build.
- `find_package(Qt6BuildInternals REQUIRED COMPONENTS STANDALONE_TEST)`: pulls Qt test infra for standalone mode.
- `qt_internal_add_test(tst_qmimedata ...)`: registers the test executable.
- `SOURCES`: `tst_qmimedata.cpp`
- `LIBRARIES`: `Qt::Gui` (needed because `QMimeData`, `QImage`, `QColor` are in QtGui).

**Dependencies**
- CMake 3.16+
- Qt build internals (`Qt6BuildInternals`)
- Qt Gui module linkage

**Integration Role**
Build-system glue that makes this test runnable under Qt’s CI/test harness and independently by developers.

**Risks**
- Tight coupling to `qt_internal_add_test` and Qt internal build macros; portability outside Qt ecosystem is low.
- Missing/changed `Qt6BuildInternals` component names would break standalone setup.

**Study Notes**
- This file is minimal and stable; most behavioral meaning lives in `tst_qmimedata.cpp`.
- Good reference for pattern used by many Qt auto-tests: conditional standalone bootstrap + `qt_internal_add_test`.

---

## File: `sources/desktop/qtbase/tests/auto/corelib/kernel/qmimedata/tst_qmimedata.cpp`

**Purpose**
Unit test suite validating `QMimeData` behavior for common MIME payload types and state transitions (`set`, `query`, `clear`, `remove`, format coexistence).

**Important Symbols / Test Coverage**
- Test class: `tst_QMimeData : QObject` with private slots as test cases.
- `QTEST_APPLESS_MAIN(tst_QMimeData)`: app-less QtTest runner.
- Helper subclass `TstMetaData : QMimeData` exposes protected `retrieveData` for integrity checks.
- Key tested APIs:
  - Core lifecycle: `clear`, `removeFormat`, `formats`, `hasFormat`, `data`
  - Text/HTML/Markdown: `setText`, `text`, `setHtml`, `html`, `hasHtml`
  - Color/Image: `setColorData`, `colorData`, `hasColor`, `setImageData`, `imageData`, `hasImage`
  - URLs: `setUrls`, `urls`, `hasUrls`, text projection from URLs
- Notable edge behavior:
  - `text/uri-list` normalization: setting list without trailing CRLF is expected to read back with normalized CRLF.
  - `setUrls` test verifies round-trip safety when rewriting each existing format via `setData(format, data(format))`.

**Dependencies**
- QtTest (`<QTest>`) assertions/macros: `QVERIFY`, `QCOMPARE`.
- QtGui/Core types: `QMimeData`, `QColor`, `QImage`, `QUrl`, `QVariant`, `QByteArray`, `QMetaType`.

**Integration Role**
Acts as regression guard for `QMimeData` contract used by clipboard/drag-and-drop/data-transfer paths across Qt GUI stack.

**Risks / Gaps**
- Focuses on API-level semantics, not platform clipboard backends or cross-process interop.
- Uses simple payloads; does not stress large binary data, malformed MIME values, encoding corner cases, or concurrency.
- Ordering assumptions in `formats()` are tested; if implementation legitimately changes order, tests may fail despite functional equivalence.

**Study Notes**
- Good map of expected `QMimeData` invariants:
  - independent coexistence of multiple MIME formats,
  - clear/reset semantics,
  - convenience APIs (`setText`, `setHtml`, `setUrls`) syncing with raw MIME storage.
- `TstMetaData::retrieveData` exposure is key for understanding internal data validity checks beyond public API views.

