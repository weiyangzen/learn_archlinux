# Research: sources/desktop/qtbase/tests/auto/corelib/io/qfileselector/platforms/+wasm/test2

Source group: `group-015172-5aa063b8a43e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/io/qfileselector/platforms/+wasm/test`

- **Purpose**
  - Zero-byte testdata fixture used by `tst_qfileselectors` to represent a platform-selected variant under selector directory `+wasm`.
  - Exists so `QFileSelector` can resolve `:/platforms/test` (and related selector chains) to a valid wasm-specific path during tests.

- **Important symbols / configuration**
  - No in-file symbols (empty file).
  - Path name is the configuration: `platforms/+wasm/test` where `+wasm` is the selector token.
  - Registered in `qfileselector_resource_files` in `CMakeLists.txt`, then bundled as `BUILTIN_TESTDATA`.

- **Dependencies**
  - Consumed by `tst_qfileselector.cpp` via `QFileSelector`/`QFileSelectorPrivate::platformSelectors()`.
  - Depends on Qt test resource packaging (`qt_internal_add_test(... TESTDATA ... BUILTIN_TESTDATA)`).

- **Integration role**
  - Participates in platform selector resolution matrix alongside other platform files (`+unix`, `+emscripten`, etc.).
  - Helps validate selector precedence/path concatenation logic rather than file contents.

- **Risks**
  - Renaming/removing breaks expected resource-path existence and can cause selector fallback behavior to mask regressions.
  - Because content is empty, tests validate selection path, not payload correctness.

- **Study notes**
  - To understand expected resolution order for wasm, read `basicTest_data()` and compare with sibling fixtures such as `platforms/+unix/+emscripten/+wasm/test`.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/io/qfileselector/platforms/+wasm/test2`

- **Purpose**
  - Zero-byte fixture for the `test2` variant under `+wasm`, used to exercise alternate platform-selection cases (notably “last selector” style expectations in `basicTest_data()`).

- **Important symbols / configuration**
  - No in-file symbols (empty file).
  - Selector-bearing resource path `platforms/+wasm/test2` is the key artifact.
  - Included in `qfileselector_resource_files` and compiled into test resources.

- **Dependencies**
  - Used indirectly by `QFileSelector::select()` tests in `tst_qfileselector.cpp`.
  - Coupled to platform selector list emitted by Qt runtime/platform macros.

- **Integration role**
  - Complements `.../+wasm/test` so both `test` and `test2` selection cases have wasm-specific candidates.
  - Part of cross-platform fixture parity (many platforms define both `test` and `test2`).

- **Risks**
  - Missing fixture can silently alter fallback target (`:/platforms/test2` or another selector), reducing confidence in wasm path coverage.
  - Empty-body fixtures cannot detect content-level regressions.

- **Study notes**
  - When debugging failures, verify resource embedding first (`CMakeLists.txt` testdata list), then inspect selector order logic in `basicTest_data()`.

