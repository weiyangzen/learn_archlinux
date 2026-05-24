# Research: sources/multimedia/libcamera/test/process/process_test.cpp

Source group: `group-025477-21721a21862e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/libcamera/test/process/meson.build`

**Purpose**
Defines build + test registration for process-related unit/integration tests in libcamera’s test tree.

**Important symbols/configuration**
- `process_tests`: test manifest list, currently one entry:
  - `name: process_test`
  - `sources: process_test.cpp`
- `executable(...)` uses:
  - `dependencies : libcamera_private`
  - `link_with : test_libraries`
  - `include_directories : test_includes_internal`
- `test(...)` registration:
  - `suite : 'process'`
  - `is_parallel : false` (explicit serialization)

**Dependencies**
- Meson variables supplied by outer test/build context:
  - `libcamera_private`, `test_libraries`, `test_includes_internal`

**Integration role**
- Hooks `process_test.cpp` into the libcamera test harness.
- Places it in the `process` suite and prevents parallel execution, likely to avoid process/event-loop interference in shared CI environments.

**Risks / caveats**
- Relies on externally defined Meson variables; breakage if parent test infrastructure changes.
- `is_parallel : false` can increase test runtime if many tests are added here.

**Study notes**
- Pattern is extensible: append dict entries to `process_tests`.
- Useful reference for how libcamera test binaries are linked with internal/private components.

---

## `sources/multimedia/libcamera/test/process/process_test.cpp`

**Purpose**
Validates basic `libcamera::Process` behavior:
1. `kill()` safety before start.
2. child process launch.
3. asynchronous completion signal handling.
4. normal-exit status + exit code propagation.

**Important symbols/configuration**
- `ProcessTestChild::run(int status)`: sleeps 50ms (`usleep(50000)`) then returns `status`.
- `ProcessTest : public Test`
  - members:
    - `Process proc_`
    - `Process::ExitStatus exitStatus_` (init `NotExited`)
    - `int exitCode_` (init `-1`)
  - `run()` flow:
    - obtains `EventDispatcher` from current thread.
    - connects `proc_.finished` to `procFinished(...)`.
    - calls `proc_.kill()` before start (safety check).
    - starts same binary via `proc_.start(self(), args)` with exit code arg `"42"`.
    - waits up to `2000ms` using `Timer`, pumping events via `dispatcher->processEvents()`.
    - asserts `NormalExit` and exit code match.
- `main(...)` dual-mode entry:
  - `argc == 2`: child mode, returns provided code.
  - otherwise: parent test mode via `Test::execute()`.

**Dependencies**
- libcamera base/event primitives:
  - `event_dispatcher.h`, `thread.h`, `timer.h`, `utils.h`
- internal process API:
  - `"libcamera/internal/process.h"`
- test framework:
  - `"test.h"`
- C++ std + POSIX:
  - `<array>`, `<iostream>`, `<unistd.h>`

**Integration role**
- Exercises process management in realistic parent/child execution within one binary.
- Acts as regression coverage for async process completion signal and exit code handling across event loop dispatch.

**Risks / caveats**
- Timing-sensitive behavior (50ms sleep, 2s timeout) can still be flaky under extreme load.
- Manual event loop pumping assumes dispatcher is functioning in current thread.
- Uses `std::stoi(argv[1])` without explicit error handling in child path (acceptable for controlled test input).

**Study notes**
- Key design choice: avoids `TEST_REGISTER()` because binary must serve as both parent and spawned child.
- Demonstrates canonical libcamera async-test pattern: signal connect + `Timer` bounded wait + event processing loop.

