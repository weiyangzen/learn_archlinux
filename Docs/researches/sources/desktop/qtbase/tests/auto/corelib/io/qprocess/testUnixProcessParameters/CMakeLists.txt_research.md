# Research: sources/desktop/qtbase/tests/auto/corelib/io/qprocess/testUnixProcessParameters/CMakeLists.txt

Source group: `group-015219-40c5aea51efd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/corelib/io/qprocess/testUnixProcessParameters/CMakeLists.txt`

**Purpose**
- Builds a small test helper executable `testUnixProcessParameters` for Qt `QProcess` Unix-parameter tests.

**Important symbols / configuration**
- `qt_internal_add_executable(testUnixProcessParameters ...)`
- `OUTPUT_DIRECTORY "${CMAKE_CURRENT_BINARY_DIR}/"` keeps the binary in the test build dir.
- `CORE_LIBRARY None` indicates no Qt Core linkage for this target (minimal external helper style).
- `SOURCES main.cpp` single-source utility program.

**Dependencies**
- Qt internal CMake API (`qt_internal_add_executable`).
- `main.cpp` as the only implementation unit.

**Integration role**
- Produces the process-under-test binary that parent Qt autotests can launch with different argv commands to validate Unix process setup behavior.

**Risks / caveats**
- Uses Qt internal build macro; portability depends on Qt’s build system context.
- If output path conventions change, test discovery/launch logic elsewhere may break.

**Study notes**
- This file is intentionally minimal; most behavior is encoded as runtime subcommands in `main.cpp`.


### FILE: `sources/desktop/qtbase/tests/auto/corelib/io/qprocess/testUnixProcessParameters/main.cpp`

**Purpose**
- Command-dispatch helper process for validating Unix process attributes after spawn (IDs, signals, FDs, tty/session, core dump limits).

**Important symbols / behavior**
- Entry: `int main(int argc, char **argv)`.
- Dispatch key: `std::string_view cmd = argv[1]`.
- Subcommands:
  - `reset-ids`: checks `getuid()==geteuid()` and `getgid()==getegid()`.
  - `reset-sighand`: verifies empty signal mask and `SIGUSR1` at `SIG_DFL`.
  - `ignore-sigpipe`: verifies `SIGPIPE` handler is `SIG_IGN`.
  - `file-descriptors`: expects provided FD to be closed (`close(fd)` → `EBADF`).
  - `file-descriptors2`: checks one FD open and one closed; prints diagnostics but always returns success.
  - `noctty`: expects opening `/dev/tty` to fail.
  - `no-coredumps`: expects `RLIMIT_CORE.rlim_cur == 0`.
  - `setsid`: expects process group ID equals PID (session/group setup check).
- Fallback: unknown command prints error and exits failure.

**Dependencies**
- POSIX/Linux APIs: `unistd.h`, `signal.h`, `fcntl.h`, `sys/resource.h`, `errno.h`, etc.
- C runtime (`stdio`, `stdlib`, `string.h`) plus C++ `string_view`.

**Integration role**
- Acts as a deterministic probe process for higher-level `QProcess` tests that manipulate Unix process parameters and verify effects via exit code + stderr diagnostics.

**Risks / caveats**
- Unix-specific assumptions (`/dev/tty`, `RLIMIT_CORE`, signal semantics) limit cross-platform behavior.
- `file-descriptors2` always exits success even when checks fail (diagnostics only), so callers must inspect stderr if strict validation is needed.
- Minimal argv length checks per subcommand; malformed invocation can read missing args.

**Study notes**
- Pattern is “single binary, multiple probes via argv,” useful for spawn-time behavior tests where parent process cannot directly introspect child setup.
- `errno`-driven checks (`EBADF`) are central to FD-state assertions.

