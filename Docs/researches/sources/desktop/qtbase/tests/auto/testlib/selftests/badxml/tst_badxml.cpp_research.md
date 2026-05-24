# Research: sources/desktop/qtbase/tests/auto/testlib/selftests/badxml/tst_badxml.cpp

Source group: `group-016496-32f3078bfb74`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/badxml/CMakeLists.txt`

**Purpose**
- Defines the `badxml` selftest executable used to validate Qt TestLib XML logging behavior with problematic text.

**Important configuration**
- `qt_internal_add_executable(badxml ...)`:
  - `NO_INSTALL`: test-only binary, not installed.
  - `EXCEPTIONS`: enables exception support for this target.
  - `OUTPUT_DIRECTORY ${CMAKE_CURRENT_BINARY_DIR}`: keeps output local to test build dir.
  - `SOURCES tst_badxml.cpp`.
  - `LIBRARIES Qt::CorePrivate Qt::Test`.
- `qt_internal_apply_testlib_coverage_options(badxml)`: applies internal coverage flags for test instrumentation.

**Dependencies**
- Public test framework: `Qt::Test`.
- Internal/private QtCore API: `Qt::CorePrivate` (required by `qmetaobjectbuilder_p.h` usage in source).

**Integration role**
- Part of `qtbase/tests/auto/testlib/selftests`; likely invoked by higher-level selftest harness to assert XML output correctness.

**Risks / notes**
- Dependency on private Qt API (`CorePrivate`) increases fragility across internal refactors.
- Internal CMake macros (`qt_internal_*`) indicate this is tightly coupled to Qt’s own build system, not portable as-is.


## FILE: `sources/desktop/qtbase/tests/auto/testlib/selftests/badxml/tst_badxml.cpp`

**Purpose**
- Stress-tests TestLib XML output escaping/encoding with strings containing XML-sensitive sequences (`<`, `>`, `"`, `]]>`), plus failure/benchmark/message paths.

**Important symbols and behavior**
- `class tst_BadXml : QObject` test slots:
  - `badDataTag[_data]`: data-driven pass/fail rows using bad strings; emits debug + benchmark + optional failure.
  - `badMessage[_data]`: logs each bad string via `qDebug`.
  - `failWithNoFile`: `QTest::qFail(..., 0, 0)` to test failure reporting without file/line.
  - `encoding`: checks UTF-8 output path (skips non-XML runs).
  - `badStrings()`: canonical problematic string corpus.
- `tst_BadXmlSub` + `QMetaObjectBuilder`:
  - Overrides `metaObject()` to change runtime class name to a chosen bad string.
  - Enables testing XML handling of testcase/class names, not just message payloads.
- `main(...)`:
  - Parses custom `-badstring <idx>` option.
  - Removes that option from args passed to `QTest::qExec`.
  - Forces `-eventcounter` and `-iterations 1` (ensures benchmark output with minimal runtime).
  - Runs either normal `tst_BadXml` or subclass with injected class name.

**Dependencies**
- `QCoreApplication`, `QStringList`, `QTest`.
- Private header: `<private/qmetaobjectbuilder_p.h>` (drives need for `Qt::CorePrivate` link).
- Implicit integration with TestLib output formats (`-xml` path expected by encoding test).

**Integration role**
- A focused selftest binary used by other selftests/tools that parse Qt Test XML output; validates escaping across:
  - data tags / test names,
  - free-form messages,
  - benchmark result sections,
  - non-ASCII encoding scenarios.

**Risks**
- Uses private API + manual `free(mo)` ownership pattern; safe here but brittle if allocation semantics change.
- `encoding()` behavior depends on presence of `xml` argument substring, so invocation contract matters.
- `qDebug("%s", message.constData())` assumes byte strings are printable C strings (fine for current fixtures, but NUL bytes would truncate).

**Study notes**
- Repro focus should include XML mode and each bad string index (`-badstring 0..N-1`).
- The key trick is runtime class-name mutation to force “bad XML” tokens into metadata fields that normal test data cannot easily target.

