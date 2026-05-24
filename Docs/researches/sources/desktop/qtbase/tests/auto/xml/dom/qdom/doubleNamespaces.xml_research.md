# Research: sources/desktop/qtbase/tests/auto/xml/dom/qdom/doubleNamespaces.xml

Source group: `group-016847-80b6d506ca55`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/xml/dom/qdom/.gitattributes`
- **Purpose:** Forces specific XML fixtures to be checked out without CRLF normalization (`-crlf`) so byte/line-ending-sensitive XML serialization/parsing tests stay stable.
- **Important symbols/configuration:** Per-file attributes on `doc05.xml`, `doc_euc-jp.xml`, `doc_iso-2022-jp.xml`, `doc_utf-8.xml`.
- **Dependencies:** Git attribute handling during checkout/commit.
- **Integration role:** Protects `toString`/encoding regression tests from platform line-ending drift.
- **Risks:** If removed/changed, Windows checkout behavior can silently alter expected test inputs.
- **Study notes:** This is test determinism infrastructure, not runtime Qt logic.

---

### FILE: `sources/desktop/qtbase/tests/auto/xml/dom/qdom/.gitignore`
- **Purpose:** Ignores local test binary artifact `tst_qdom`.
- **Important symbols/configuration:** Single ignore rule: `tst_qdom`.
- **Dependencies:** Git ignore rules.
- **Integration role:** Keeps build outputs out of version control noise.
- **Risks:** Minimal; only affects repo cleanliness.
- **Study notes:** Confirms test target name used by build system.

---

### FILE: `sources/desktop/qtbase/tests/auto/xml/dom/qdom/CMakeLists.txt`
- **Purpose:** Defines Qt autotest target for QDom behavior and registers XML test data.
- **Important symbols/configuration:**
  - Standalone test bootstrap path (`Qt6BuildInternals`, `STANDALONE_TEST`).
  - `file(GLOB_RECURSE test_data_glob testdata/*)` plus explicit `doubleNamespaces.xml`, `umlaut.xml`.
  - `qt_internal_add_test(tst_qdom ...)`.
  - Linked libs: `Qt::Xml`, `Qt::XmlPrivate`, `Qt::TestPrivate`.
- **Dependencies:** Qt internal CMake APIs, Qt XML module/private APIs, Qt test framework.
- **Integration role:** Connects source test code + fixtures into CI/autotest execution.
- **Risks:** `GLOB_RECURSE` can hide missing explicit file tracking; private library deps (`Qt::XmlPrivate`) are unstable by design.
- **Study notes:** The explicit append of non-`testdata/` XML files explains why those fixtures are beside the source file.

---

### FILE: `sources/desktop/qtbase/tests/auto/xml/dom/qdom/doubleNamespaces.xml`
- **Purpose:** Fixture for namespace serialization behavior when multiple prefixed attributes exist.
- **Important symbols/configuration:** `<a xmlns:p="NS"><b p:c="" p:d=""/></a>`.
- **Dependencies:** Consumed by `doubleNamespaceDeclarations()` in `tst_qdom.cpp`.
- **Integration role:** Verifies output places namespace declaration correctly and avoids duplicate namespace declaration bugs.
- **Risks:** Small textual changes can invalidate exact-string comparison expectations.
- **Study notes:** Designed to exercise prefix reuse across multiple attributes on one element.

---

### FILE: `sources/desktop/qtbase/tests/auto/xml/dom/qdom/tst_qdom.cpp`
- **Purpose:** Comprehensive regression and conformance test suite for `QDomDocument`/DOM APIs: parsing, serialization, namespaces, node ownership, iterators, DTD handling, invalid-data policies, and historical QTBUG regressions.
- **Important symbols/configuration:**
  - Test class: `tst_QDom` with many `private slots` test cases.
  - Parse options under test: `QDomDocument::ParseOption::{Default, UseNamespaceProcessing, PreserveSpacingOnlyNodes}`.
  - Invalid-data policy coverage: `QDomImplementation::{AcceptInvalidChars, DropInvalidChars, ReturnNullNode}`.
  - Helpers:
    - `isDeepEqual()/compareDocuments()` for semantic equivalence.
    - `compareNodes()` for shallow/deep node comparison.
    - `findDomNode()` path-based traversal utility.
    - `hasAttributesHelper()` recursive consistency check.
  - Internal/private API usage: `#include <QtXml/private/qdom_p.h>` and direct `impl`/refcount checks in a few tests.
- **Dependencies:**
  - Qt modules: `QtCore`, `QtXml`, `QtTest`.
  - Private/internal Qt headers and test-private helpers.
  - External fixtures via `QFINDTESTDATA(...)` (encodings, nested SVG, namespace files, codec lists).
- **Integration role:** Guards behavior compatibility of Qt DOM layer, especially around historical bugs and API overload correctness. Acts as a specification-like contract for many edge cases.
- **Risks:**
  - Some tests intentionally rely on legacy or transitional behavior (e.g., deprecated overloads, unopened `QIODevice` warning path, known expected fail in newline normalization).
  - Usage of private internals (`list.impl`, refcounts) can be brittle across internal refactors.
  - A few tests assert exact serialized strings, sensitive to formatting/ordering changes.
  - `checkIntOverflow()` is intentionally disabled (manual-only), so that risk path isn’t continuously covered.
- **Study notes:**
  - High-value clusters to read first:
    1. `setContent*`/`parseOptions`/`parseResult` for parser API surface.
    2. `toString_*`, `save*`, `serialize*` for round-trip and output invariants.
    3. Namespace/DTD tests for standards-adjacent behavior.
    4. Iterator/list tests for container semantics and C++ iteration support.
  - The file mixes strict correctness checks with backward-compatibility assertions, so failures need classification: spec issue vs compatibility break.

---

### FILE: `sources/desktop/qtbase/tests/auto/xml/dom/qdom/umlaut.xml`
- **Purpose:** Encoding-sensitive fixture containing a German umlaut in element name.
- **Important symbols/configuration:**  
  `<!DOCTYPE test>` + `<germanÃ¼umlaut/>` (mojibake-looking representation in file).
- **Dependencies:** Included in CMake test data list; related to umlaut/encoding tests in `tst_qdom.cpp`.
- **Integration role:** Validates non-ASCII handling and round-trip behavior under real file I/O scenarios.
- **Risks:** If file encoding changes implicitly (editor/git settings), test intent may change from “specific byte sequence” to “correct Unicode literal” or vice versa.
- **Study notes:** Treat this as an encoding fixture first; avoid normalizing text without confirming expected byte-level behavior.

