# Research: sources/desktop/qtbase/tests/auto/corelib/io/qprocess/testProcessHang/CMakeLists.txt

Source group: `group-015211-3aef86f2710a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/qtbase/tests/auto/corelib/io/qprocess/testProcessHang/CMakeLists.txt`

**Purpose**
- Defines a small helper executable `testProcessHang` used by Qt’s `QProcess` auto-tests.
- Places output in the current binary dir so tests can locate/run it predictably.

**Important symbols / configuration**
- `qt_internal_add_executable(testProcessHang ...)`: Qt-internal CMake API for test helper binaries.
- `CORE_LIBRARY None`: avoids linking a Qt core library target for this simple native helper.
- `SOURCES main.cpp`: single-source test program.

**Dependencies**
- CMake + Qt’s internal build macros (`qt_internal_add_executable`).
- `main.cpp` in the same directory.

**Integration role**
- Produces a deterministic “hung process” binary for higher-level `QProcess` behavior tests (timeouts, kill/terminate handling, blocking edge cases).

**Risks**
- Being an internal macro, behavior depends on Qt build system conventions.
- Output-path assumptions must match the calling test logic.

**Study notes**
- This file is intentionally minimal: almost all behavior is delegated to `main.cpp`.
- Good anchor point to trace where `testProcessHang` is invoked in surrounding `qprocess` tests.

---

## `sources/desktop/qtbase/tests/auto/corelib/io/qprocess/testProcessHang/main.cpp`

**Purpose**
- Implements a cross-platform process that signals readiness, then hangs forever.
- Simulates a non-exiting child process for `QProcess` test scenarios.

**Important symbols / configuration**
- `sleepForever()` abstraction:
  - Windows: `Sleep(INFINITE)` from `windows.h`.
  - Non-Windows: `pause()` from `unistd.h`.
- Startup signaling:
  - `puts("ready."); fflush(stdout);`
  - `fprintf(stderr, "ready.\n"); fflush(stderr);`
- `main()` never exits under normal test flow.

**Dependencies**
- C stdio (`stdio.h`) for output/flush.
- Platform APIs:
  - Windows Sleep API.
  - POSIX `pause()`.

**Integration role**
- Child fixture process for tests that need a reliably hung target while still confirming startup via both stdout and stderr.
- Dual-stream readiness helps validate stream handling and synchronization in parent tests.

**Risks**
- Intentionally infinite wait can stall tests if parent-side timeout/cleanup is broken.
- `pause()` returns on signal; behavior then depends on signal/test harness interactions.
- Platform macro checks are broad but conventional; unusual toolchains may need attention.

**Study notes**
- Flushing both streams is critical: parent tests can wait for “ready” without line-buffering ambiguity.
- This is a deterministic hang primitive, not a functional app; lifecycle control must come from the test harness.

