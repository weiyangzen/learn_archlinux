# Research: sources/gaming/wine/programs/tasklist/tests/Makefile.in

Source group: `group-020430-8acfe72415f2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/programs/tasklist/tests/Makefile.in`

- **Purpose**: Declares the Wine test target for `tasklist` and lists its test source file.
- **Important symbols/config**:
  - `TESTDLL = tasklist.exe`: builds the test module under the `tasklist.exe` test identity.
  - `SOURCES = tasklist.c`: single test implementation unit.
- **Dependencies**: Relies on Wine’s build/test infrastructure conventions for `TESTDLL` + `SOURCES`.
- **Integration role**: Entry point for compiling and registering the `tasklist` tests in the Wine test suite.
- **Risks**:
  - Minimal file; main risk is mismatch between declared test binary/source and actual expected test harness naming.
- **Study notes**:
  - This file is purely wiring; behavioral coverage is entirely in `tasklist.c`.

## FILE: `sources/gaming/wine/programs/tasklist/tests/tasklist.c`

- **Purpose**: Black-box CLI tests for `tasklist.exe`, validating exit codes and output formatting/filter behavior via spawned subprocess execution.
- **Important symbols/config**:
  - `MAX_BUFFER`, `stdout_buffer`, `stderr_buffer`, `stdout_size`, `stderr_size`: shared capture buffers/state for child process output.
  - `read_all_from_handle(...)`: drains a pipe fully; hard-fails test on buffer overflow (`ok(FALSE, "Insufficient buffer.")`).
  - `run_tasklist` macro + `_run_tasklist(...)`: standardized invocation wrapper capturing stdout/stderr and asserting expected exit code.
  - Test cases:
    - `test_basic()`: default output and `/?`.
    - `test_no_header()`: `/nh` suppresses headers.
    - `test_format()`: `/fo` validation (`TABLE`, `CSV`, `LIST`, invalid/missing cases).
    - `test_filter()`: `/fi` filter semantics for `IMAGENAME` and `PID` with operators `eq/ne/gt/lt/ge/le`, plus multi-filter conjunction.
  - `START_TEST(tasklist)`: locale gate; skips unless UI language primary ID is English.
- **Dependencies**:
  - Win32 APIs: `CreateProcessA`, `CreatePipe`, `ReadFile`, `WaitForSingleObject`, `GetExitCodeProcess`, process/module query APIs.
  - `psapi.h`: `GetModuleBaseNameA` for deriving current image name in filter tests.
  - Wine test framework: `wine/test.h` (`ok`, `ok_`, `skip`, `START_TEST`, `ARRAY_SIZE`).
- **Integration role**:
  - Verifies Wine’s `tasklist` user-visible CLI compatibility against expected Windows-like behavior, especially parsing and output contracts consumed by scripts/tools.
- **Risks**:
  - **Locale fragility**: Explicitly English-only; output string matching depends on exact English headers.
  - **Formatting brittleness**: strict `strstr` checks on full header lines/CRLF can break on minor spacing or line-ending deviations.
  - **Buffer ceiling**: fixed 64 KiB capture can truncate/fail in process-heavy environments.
  - **Process launch assumptions**: no explicit assertion that `CreateProcessA` succeeded before pipe reads/wait.
- **Study notes**:
  - The tests emphasize observable CLI contract, not internal implementation.
  - Filter tests intentionally use live current process metadata (`PID`, module basename) to avoid hardcoded process assumptions.
  - Multi-`/fi` test indicates expected AND semantics across filters.

