# Research: sources/desktop/qtbase/tests/auto/corelib/io/qprocess/testSoftExit/CMakeLists.txt

Source group: `group-015217-4f79efa1b492`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/qtbase/tests/auto/corelib/io/qprocess/testSoftExit/CMakeLists.txt`
**Purpose**
Builds a small helper executable `testSoftExit` used by Qt’s `QProcess` auto-tests to exercise “soft exit” behavior on different OSes.

**Important symbols / configuration**
- `qt_internal_add_executable(testSoftExit ...)`
  - Creates test binary.
  - `OUTPUT_DIRECTORY "${CMAKE_CURRENT_BINARY_DIR}/"` keeps artifact in the test build dir.
  - `CORE_LIBRARY None` indicates no Qt Core linkage requirement for this tiny helper.
- `qt_internal_extend_target(... CONDITION WIN32 ...)`
  - Adds `main_win.cpp` and links `user32`.
- `qt_internal_extend_target(... CONDITION UNIX ...)`
  - Adds `main_unix.cpp`.

**Dependencies**
- Qt internal CMake API (`qt_internal_add_executable`, `qt_internal_extend_target`).
- Platform split:
  - Windows: Win32 `user32`.
  - Unix: libc/POSIX APIs only.

**Integration role**
Provides the per-platform subprocess fixture that higher-level `QProcess` tests launch and terminate to validate graceful/soft termination logic.

**Risks / caveats**
- Platform-conditional sources mean behavior differs intentionally; tests relying on exact semantics must account for that.
- `CORE_LIBRARY None` is deliberate; accidental future Qt dependency could alter startup/runtime behavior and test fidelity.

**Study notes**
- This file is only wiring; the actual soft-exit semantics are encoded in `main_unix.cpp` / `main_win.cpp`.
- `OUTPUT_DIRECTORY` suggests test harness expects local executable discovery from build dir.

---

### `sources/desktop/qtbase/tests/auto/corelib/io/qprocess/testSoftExit/main_unix.cpp`
**Purpose**
Implements Unix-side helper process that ignores `SIGTERM`, announces readiness, then stays alive briefly.

**Important symbols / behavior**
- `sigaction(SIGTERM, ...)` with `sa_handler = SIG_IGN`
  - Explicitly ignores termination signal often used for “soft kill”.
- Prints `"Ready\n"` and flushes stdout
  - Synchronization point for parent test to know process is running.
- `for (int i = 0; i < 5; ++i) sleep(1);`
  - Keeps process alive ~5 seconds unless killed by stronger signal.

**Dependencies**
- POSIX headers/APIs: `sigaction`, `sleep`.
- C stdio for deterministic output (`printf`, `fflush`).

**Integration role**
Acts as a deterministic target for `QProcess` tests verifying behavior when a child does not comply with soft termination (`SIGTERM` ignored).

**Risks / caveats**
- Time-based loop can be sensitive to scheduling delays under heavy CI load (though coarse 5s window is usually tolerant).
- Only `SIGTERM` is ignored; other signals (e.g., `SIGKILL`) still terminate immediately, which is likely intended for escalation-path tests.

**Study notes**
- Readiness line + flush is critical to avoid race conditions in parent test orchestration.
- No error checks on `sigaction`; tests assume normal environment.

---

### `sources/desktop/qtbase/tests/auto/corelib/io/qprocess/testSoftExit/main_win.cpp`
**Purpose**
Implements Windows-side helper process that runs a message loop, emits readiness text, and exits when it receives close semantics.

**Important symbols / behavior**
- Prints `"Ready\n"` and flushes stdout for parent synchronization.
- `MSG msg; while (GetMessage(&msg, NULL, 0, 0)) { ... }`
  - Standard message loop keeps process alive.
- On `WM_CLOSE`, calls `PostQuitMessage(0)`.
- Returns `int(msg.wParam)` as process exit code.

**Dependencies**
- Win32 API (`windows.h`), especially message-pump functions.
- `user32` linkage configured in CMake.

**Integration role**
Serves as Windows fixture for `QProcess` soft-termination testing where GUI/message-loop-driven close behavior is relevant instead of POSIX signal semantics.

**Risks / caveats**
- Behavior depends on messages being delivered; if parent/test does not trigger close-related messaging correctly, process may stay alive.
- Exit code derives from final message `wParam`; test expectations must tolerate platform-specific exit-code source.

**Study notes**
- Unlike Unix variant, no signal handling; it models cooperative shutdown via window/message system.
- `GetMessage` loop design suggests tests may use mechanisms equivalent to close events rather than force-kill first.

