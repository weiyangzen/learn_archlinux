# Research: sources/desktop/qtbase/tests/auto/gui/kernel/qclipboard/paster/CMakeLists.txt

Source group: `group-016188-dbe6ed01fee3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/gui/kernel/qclipboard/paster/CMakeLists.txt`

**Purpose**
- Defines a small test helper executable `paster` used by Qt clipboard auto-tests.

**Important symbols / configuration**
- `set(args OUTPUT_DIRECTORY "${CMAKE_CURRENT_BINARY_DIR}")`: ensures test helper binary lands in the test build dir.
- `qt_internal_add_executable(paster ...)`: Qt-internal build macro to register executable.
- `SOURCES main.cpp`: single-source helper.
- `LIBRARIES Qt::Gui`: links GUI module for `QGuiApplication` and clipboard access.

**Dependencies**
- Build-system dependency on Qt’s internal CMake API (`qt_internal_add_executable`).
- Runtime/library dependency on `Qt::Gui`.

**Integration role**
- Produces a dedicated binary likely invoked by surrounding clipboard test cases to validate clipboard content (text/image) in a separate process.

**Risks**
- Uses Qt internal CMake macro, so external/non-Qt build contexts may not be compatible.
- Output path assumptions may matter for tests that spawn this helper by relative path.

**Study notes**
- Check parent test CMake and test driver code to see how `paster` is launched and what arguments are passed.
- Confirm whether multi-config generators (Debug/Release) affect helper lookup despite `OUTPUT_DIRECTORY`.

---

### FILE: `sources/desktop/qtbase/tests/auto/gui/kernel/qclipboard/paster/main.cpp`

**Purpose**
- CLI test utility that reads clipboard data and returns status codes for automated verification:
  - text equality check via `--text <value>`
  - hard-coded image check via `--image`

**Important symbols / behavior**
- `QGuiApplication app(argc, argv);`: required for clipboard access in GUI stack.
- `QCommandLineParser` with:
  - `--text` option: expected clipboard text.
  - `--image` flag: run image assertions.
- Clipboard access guarded by `#ifndef QT_NO_CLIPBOARD`.
- Image assertions (`--image`):
  - size must be `100x100` → return `1` on mismatch.
  - pixel `(0,0)` alpha must be `0` (transparent) → return `2` otherwise.
  - pixel `(1,0)` must equal `QColor(Qt::blue).rgba()` → return `3` otherwise.
  - success returns `0`.
- Text assertions (`--text` non-empty):
  - returns `0` if exact match, else `1`.
- No usable option path returns `-2`.

**Dependencies**
- QtGui: `QGuiApplication`, `QClipboard`, `QImage`, `QColor`.
- QtCore: `QStringList`, `QCommandLineParser`, `QCoreApplication::arguments`.
- Platform clipboard backend behavior influences runtime results.

**Integration role**
- Acts as a deterministic checker process for `qclipboard` tests, likely used to validate cross-process clipboard persistence/format conversion.

**Risks**
- Image check is intentionally strict and brittle to backend/format conversion differences (comment notes Windows transparent pixel RGB conversion to `0xFF`).
- Requires functional GUI/clipboard environment; headless CI or missing clipboard service can cause failures.
- `--text` check is skipped if provided value is empty (`!expected.isEmpty()`), so empty-string validation is not covered.
- Return code `-2` for invalid usage is nonstandard but test harness may depend on it.

**Study notes**
- Map return codes to expectations in the parent test (`qclipboard` auto-test) for failure diagnostics.
- Verify how tests seed clipboard image/text before invoking this helper.
- Investigate platform-specific branches in calling tests for known clipboard backend quirks.

