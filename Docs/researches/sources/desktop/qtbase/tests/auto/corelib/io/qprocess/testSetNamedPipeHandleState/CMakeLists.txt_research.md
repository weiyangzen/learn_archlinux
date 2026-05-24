# Research: sources/desktop/qtbase/tests/auto/corelib/io/qprocess/testSetNamedPipeHandleState/CMakeLists.txt

Source group: `group-015215-dc6124187ef5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/io/qprocess/testSetNamedPipeHandleState/CMakeLists.txt`

**Purpose**
- Defines a small test helper executable `testSetNamedPipeHandleState` for Qt’s `qprocess` auto tests.

**Important symbols / configuration**
- `qt_internal_add_executable(testSetNamedPipeHandleState ...)`
  - `OUTPUT_DIRECTORY "${CMAKE_CURRENT_BINARY_DIR}/"` keeps binary in the local test build dir.
  - `CORE_LIBRARY None` indicates this helper does not link QtCore as a normal Qt app would.
  - `SOURCES main.cpp` single-source helper.
- `target_link_libraries(... PRIVATE kernel32.lib)` explicitly links Win32 API library needed by `SetNamedPipeHandleState`/`GetStdHandle`.

**Dependencies**
- Qt internal CMake API (`qt_internal_add_executable`).
- Windows system import library: `kernel32.lib`.

**Integration role**
- Produces a platform-specific helper binary likely launched by surrounding `qprocess` tests to validate stdin named-pipe behavior on Windows.

**Risks**
- Hard Windows dependency (`kernel32.lib`) makes this target non-portable by design.
- Relies on Qt internal build macros; reuse outside Qt’s build system is limited.

**Study notes**
- `CORE_LIBRARY None` is notable: this is closer to a raw OS-level probe tool than a Qt runtime test app.


### FILE: `sources/desktop/qtbase/tests/auto/corelib/io/qprocess/testSetNamedPipeHandleState/main.cpp`

**Purpose**
- Minimal Windows probe program: attempts to apply byte/wait mode to `STD_INPUT_HANDLE` via `SetNamedPipeHandleState`.

**Important symbols / configuration**
- `DWORD mode = PIPE_TYPE_BYTE | PIPE_READMODE_BYTE | PIPE_WAIT;`
- `SetNamedPipeHandleState(GetStdHandle(STD_INPUT_HANDLE), &mode, NULL, NULL)`
- Exit behavior:
  - returns `0` on success.
  - returns `GetLastError()` on failure.

**Dependencies**
- `<windows.h>` only.
- Win32 APIs: `GetStdHandle`, `SetNamedPipeHandleState`, `GetLastError`.

**Integration role**
- Acts as an externally executed oracle/helper for Qt `QProcess` tests, exposing success/failure through process exit code for parent test assertions.

**Risks**
- Assumes stdin is a valid pipe handle suitable for `SetNamedPipeHandleState`; in other stdin contexts this call can fail by design.
- Error is surfaced only as numeric exit code (no textual diagnostics), so higher-level tests must interpret Windows error codes.

**Study notes**
- Very intentional minimalism: no Qt usage, no logging, single syscall path, making it stable for process-level behavior checks.

