# Research: sources/desktop/qtbase/tests/auto/corelib/serialization/qtextstream/test/CMakeLists.txt

Source group: `group-015374-e1f19eb08bc2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/serialization/qtextstream/test/CMakeLists.txt`

### Purpose
Defines the `tst_qtextstream` auto-test target in Qt’s `qtbase` test suite, including source file, runtime test data, resource packaging, conditional behavior for ASan, and optional process-related test dependencies.

### Important Symbols / Configuration
- `test_data` list:
  - Includes text fixtures (`rfc3261.txt`, `task113817.txt`), resource descriptors (`qtextstream.qrc`, `qtextstream_integrity.qrc`), test source, and `resources` directory.
- `qt_internal_add_test(tst_qtextstream ...)`:
  - `OUTPUT_DIRECTORY` set to parent of current binary dir (`.../../`).
  - `SOURCES` points to `../tst_qtextstream.cpp`.
  - `LIBRARIES`: `Qt::Network`, `Qt::TestPrivate`.
  - `TESTDATA ${test_data}` to ship required runtime files.
  - `QT_TEST_SERVER_LIST "cyrus"` enables/use a named Qt test server setup.
- ASan conditional:
  - `if(QT_FEATURE_sanitize_address)` appends `QTEST_FUNCTION_TIMEOUT=900000` to test environment.
- Resource packaging:
  - `qtextstream_resource_files` includes `../resources/big_endian/` and `../resources/little_endian/`.
  - `qt_internal_add_resource(... PREFIX "/tst_textstream/" BASE ".." FILES ${qtextstream_resource_files})`.
- Process feature conditional:
  - `if(QT_FEATURE_process)` adds dependencies on `stdinProcess`, `readAllStdinProcess`, `readLineStdinProcess`.

### Dependencies
- Build/system macros: `qt_internal_add_test`, `qt_internal_add_resource`.
- Qt libs: `Qt::Network`, `Qt::TestPrivate`.
- Feature gates: `QT_FEATURE_sanitize_address`, `QT_FEATURE_process`.
- External test infra hook: `QT_TEST_SERVER_LIST "cyrus"`.

### Integration Role
Acts as the build-system integration point for qtextstream serialization tests:
- Registers the test target.
- Ensures required fixtures/resources are available at runtime.
- Adapts runtime constraints for sanitizer runs.
- Wires auxiliary helper executables for process-based stdin test paths when supported.

### Risks / Fragility
- Relative paths (`../...`) are sensitive to directory layout changes.
- Test timeout override only under ASan may mask hangs/slowdowns specific to sanitizer mode.
- `QT_FEATURE_process`-guarded dependencies imply partial test behavior on platforms/configurations without process support.
- Dependency on `"cyrus"` test server can fail in environments lacking that server setup.

### Study Notes
- Cross-reference `../tst_qtextstream.cpp` to map which fixtures/resources are actually consumed and how `/tst_textstream/` prefix is resolved in code.
- Verify what `stdinProcess` / `readAllStdinProcess` / `readLineStdinProcess` targets are defined in nearby test infrastructure to understand process I/O coverage boundaries.
- Check Qt CI/test docs for semantics of `QT_TEST_SERVER_LIST` and expected provisioning of `"cyrus"`.

