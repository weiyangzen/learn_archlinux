# Research: sources/multimedia/libcamera/test/log/log_process.cpp

Source group: `group-025475-fac1dde192f2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/libcamera/test/log/log_api.cpp`

**Purpose**
- Validates libcamera logging API behavior in-process: category severity parsing, output routing (file/stream), and target switching.

**Important symbols / configuration**
- `LOG_DEFINE_CATEGORY(...)`: declares test categories (`LogAPITest`, `Cat0`..`Cat4`).
- `logSetLevel(category, level)`: runtime severity control; exercised in `doLogging()`.
- `LIBCAMERA_LOG_LEVELS` env var: set in `testEnvLevels()` with mixed valid/invalid values to test parser robustness and precedence.
- `logSetTarget(...)`, `logSetFile(...)`, `logSetStream(...)`: sink/target APIs under test.
- `verifyOutput(istream&)`: asserts only expected log lines (`good 1`, `good 3`, `good 5`) are emitted.

**Dependencies**
- Public logging headers: `<libcamera/base/log.h>`, `<libcamera/logging.h>`.
- Test infrastructure: `"test.h"` (`Test`, `TestPass/TestFail`, temp-file helper).
- POSIX I/O: `read`, `lseek`, `/proc/self/fd/...`, env manipulation.

**Integration role**
- Registered via `TEST_REGISTER(LogAPITest)` and run in libcamera test suite.
- Acts as API-level regression coverage for logging severity filtering and destination plumbing.

**Risks / edge cases**
- `verifyOutput()` assumes each emitted line ends with digit marker; format changes could break test even if filtering still works.
- `/proc/self/fd/<fd>` reliance is Linux-specific.
- Uses global logging state/environment; parallel test execution could cause interference if not isolated.

**Study notes**
- Good reference for expected severity mapping from string/numeric env config.
- Shows intended behavior when invalid level tokens coexist with valid ones for same category.

---

## FILE: `sources/multimedia/libcamera/test/log/log_process.cpp`

**Purpose**
- Verifies logging from an isolated child process and parent-side observation of process exit + logged content.

**Important symbols / configuration**
- `LogProcessTestChild::run(status, num)`: child path; sets unique `/tmp/libcamera.worker.test.<num>.log`, writes warning message, returns requested status.
- `Process proc_` + `finished` signal: async subprocess lifecycle handling in parent.
- Event loop usage: `Thread::current()->eventDispatcher()` with `Timer`-bounded wait (`2s`).
- Single-binary dual role in `main(argc, argv)`: `argc==3` => child mode, else parent test mode.

**Dependencies**
- libcamera internals/base: `internal/process.h`, `event_dispatcher`, `thread`, `timer`, logging headers.
- POSIX file APIs: `open/read/close/unlink`.
- STL: random ID generation, argument/string handling.

**Integration role**
- Complements `log_api` by testing cross-process behavior, not just in-process routing.
- Explicitly avoids `TEST_REGISTER()` because executable must self-spawn in alternate mode.

**Risks / edge cases**
- Hardcoded `/tmp` path and filename scheme; potential collisions or permission/environment issues.
- Event loop waits for timeout duration rather than explicit completion break; slower/loaded environments may affect determinism.
- `random_device` quality/availability can vary by platform.

**Study notes**
- Useful example of libcamera test pattern for parent/child in one executable.
- Demonstrates using exit code passthrough plus log-content verification for child work validation.

---

## FILE: `sources/multimedia/libcamera/test/log/meson.build`

**Purpose**
- Declares and registers log-related test executables in Meson.

**Important symbols / configuration**
- `log_test` array defines test metadata:
  - `log_api` → `log_api.cpp`
  - `log_process` → `log_process.cpp`
- Loop creates each `executable(...)` with:
  - `dependencies : libcamera_private`
  - `link_with : test_libraries`
  - `include_directories : test_includes_internal`
- Registers each via `test(..., suite : 'log', should_fail : ...)`.

**Dependencies**
- Build-system variables provided by surrounding test/build setup (`libcamera_private`, `test_libraries`, `test_includes_internal`).

**Integration role**
- Wires both binaries into the `log` test suite for automated execution.
- Supports optional per-test `should_fail` metadata via `test.get(...)`.

**Risks / edge cases**
- No per-test special env setup here; runtime assumptions (e.g., `/tmp`, `/proc/self/fd`) must be satisfied by test environment.
- `log_process`’s dual-role executable behavior depends on argv contract remaining stable.

**Study notes**
- Minimal, table-driven Meson pattern: easy to extend with additional log tests by appending entries to `log_test`.

