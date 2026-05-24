# Research: sources/desktop/qtbase/tests/auto/corelib/io/qprocess/testProcessEchoGui/CMakeLists.txt

Source group: `group-015208-243b8cdf9084`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/io/qprocess/testProcessEchoGui/CMakeLists.txt`

**Purpose**
Builds a small Windows GUI test helper executable named `testProcessEchoGui` for Qt `QProcess` auto-tests.

**Important symbols / configuration**
- `qt_internal_add_executable(testProcessEchoGui ...)`
- `GUI`: marks it as a GUI-subsystem app (no console entrypoint expected).
- `OUTPUT_DIRECTORY "${CMAKE_CURRENT_BINARY_DIR}/"`: keeps binary in current test build dir.
- `CORE_LIBRARY None`: avoids linking Qt Core as a normal Qt app dependency.
- `SOURCES main_win.cpp`: single-source helper.
- `target_link_libraries(... PRIVATE user32)`: explicit Win32 UI/system lib link.

**Dependencies**
- Qt internal CMake API (`qt_internal_add_executable`).
- Windows platform/toolchain.
- `user32` system library.

**Integration role**
Provides a platform-specific child process binary used by `QProcess` tests to validate behavior with GUI-subsystem processes and stdio handling on Windows.

**Risks / caveats**
- Windows-only assumptions; not portable.
- Relies on Qt internal CMake macro behavior (not a public CMake API).
- GUI subsystem can affect inherited std handles in some environments, which is likely intentional for test coverage.

**Study notes**
- `CORE_LIBRARY None` is a strong signal this is a minimal harness, not a Qt runtime app.
- `GUI` + WinMain source pairing is deliberate for subsystem-specific `QProcess` regression coverage.

---

### FILE: `sources/desktop/qtbase/tests/auto/corelib/io/qprocess/testProcessEchoGui/main_win.cpp`

**Purpose**
Implements a minimal Win32 GUI-entry child process that echoes stdin bytes to both stdout and stderr until termination conditions are met.

**Important symbols / behavior**
- `int APIENTRY WinMain(...)`: GUI subsystem entrypoint (not `main`).
- `GetStdHandle(STD_INPUT_HANDLE / STD_OUTPUT_HANDLE / STD_ERROR_HANDLE)`: obtains inherited standard handles.
- Infinite loop:
  - `ReadFile(hStdin, &c, 1, &read, 0)` reads one byte.
  - Breaks on read failure, EOF (`read == 0`), `'q'`, or `'\0'`.
  - `WriteFile` sends byte to both stdout and stderr.

**Dependencies**
- `<windows.h>` only; no Qt includes.
- Win32 APIs: `GetStdHandle`, `ReadFile`, `WriteFile`.

**Integration role**
Acts as deterministic I/O echo fixture for `QProcess` tests, especially validating:
- stdin write/read piping,
- simultaneous stdout/stderr capture,
- process termination control via sentinels (`q`, NUL).

**Risks / caveats**
- No error checking on `WriteFile` results (`wrote` ignored).
- Byte-by-byte I/O is intentionally simple but inefficient (acceptable for tests).
- Behavior depends on valid inherited std handles in GUI process context.
- Sentinel-based exit (`q`) can truncate payloads containing that byte.

**Study notes**
- This binary is intentionally “non-Qt” to isolate process/OS behavior from Qt runtime effects.
- Using WinMain ensures test coverage for GUI-subsystem process semantics that differ from console apps.

