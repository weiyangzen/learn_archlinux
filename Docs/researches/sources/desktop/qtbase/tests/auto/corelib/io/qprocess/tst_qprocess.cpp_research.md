# Research: sources/desktop/qtbase/tests/auto/corelib/io/qprocess/tst_qprocess.cpp

Source group: `group-015192-536b4a4ca59b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/corelib/io/qprocess/.gitignore`

**Purpose**
- Ignores built helper executables/directories and runtime data artifacts produced by the `qprocess` autotest suite.

**Important entries**
- Ignores `tst_qprocess` (main test binary) and many helper binaries (e.g., `testProcessEcho/*`, `testDetached/*`, `fileWriterProcess/*`).
- Includes paths with spaces (`test Space In Name/`, `testProcessSpacesArgs/one space`, `two space s`) to support argument/path edge-case tests.
- Ignores `data` output directory.

**Integration role**
- Keeps test build/run outputs out of source control so repeated local/CI test runs do not dirty the tree.

**Risks / study notes**
- Manual list can drift from `CMakeLists.txt` subdirectories (new helpers may be missed).
- Space-containing paths are intentional and should not be “cleaned up”; they are test coverage inputs.


## FILE: `sources/desktop/qtbase/tests/auto/corelib/io/qprocess/CMakeLists.txt`

**Purpose**
- Declares the test composition for Qt `QProcess` autotests and helper executables.

**Important symbols/config**
- Standalone test bootstrap:
  - `if(NOT QT_BUILD_STANDALONE_TESTS AND NOT QT_BUILDING_QT)` then `find_package(Qt6BuildInternals ... STANDALONE_TEST)`.
- Core structure:
  - `add_subdirectory(...)` for many helper test apps plus the main `test` directory.
- Platform/feature gating:
  - `if(TARGET Qt::Widgets)` includes GUI process tests.
  - `if(WIN32)` adds Windows-specific helpers.
  - `if(UNIX)` adds Unix process parameter tests.

**Dependencies**
- Qt CMake internals (`Qt6BuildInternals`), Qt Widgets target presence, and OS macros.

**Integration role**
- Orchestrates building the full helper-process matrix that `tst_qprocess.cpp` launches during runtime.

**Risks / study notes**
- Adding a new runtime helper requires both CMake inclusion and `.gitignore` sync.
- Conditional inclusion means test coverage differs across build configs/platforms by design.


## FILE: `sources/desktop/qtbase/tests/auto/corelib/io/qprocess/crasher.h`

**Purpose**
- Provides a deterministic cross-platform crash primitive for crash-handling tests.

**Important symbols/config**
- Namespace: `tst_QProcessCrash`.
- `crash()` picks architecture/compiler-specific illegal-instruction/trap mechanisms:
  - MSVC x86/x64: `__ud2()`
  - MSVC ARM64: `__debugbreak()`
  - Clang/GCC builtin: `__builtin_trap()`
  - GCC asm x86/x64: `asm("ud2")`
  - Fallback: `raise(SIGILL)`
- `crashFallback(volatile int *ptr = nullptr)` does null dereference if prior trap path did not terminate.

**Dependencies**
- Compiler/arch macros, optional intrinsics, POSIX signal handling.

**Integration role**
- Used by `tst_qprocess.cpp` child-modifier crash tests to validate `QProcess` crash detection and exit status mapping.

**Risks / study notes**
- Behavior may vary under sanitizers, emulators, or crash-reporting wrappers.
- Fallback null write is intentionally unsafe; only suitable for controlled test code paths.


## FILE: `sources/desktop/qtbase/tests/auto/corelib/io/qprocess/tst_qprocess.cpp`

**Purpose**
- Main QtTest suite for `QProcess`, covering lifecycle, I/O, environment, channels, detaching, error paths, threading, and platform-specific process semantics.

**Important symbols/config**
- Test class: `tst_QProcess` with extensive `private slots` test matrix.
- Setup:
  - `initTestCase()` skips under `QT_ASAN_ENABLED`, validates temp dir, `chdir`s to testdata path, probes Linux `vfork/pidfd` behavior.
- Platform partitions:
  - `#if Q_OS_WIN`: named pipe state, `.bat` behavior, native args, CreateProcess modifiers.
  - `#if Q_OS_UNIX`: child process modifiers, Unix process flags (`UseVFork`, `CloseFileDescriptors`, `ResetSignalHandlers`, etc.), signal/core-dump interactions.
- Helper types:
  - `SoftExitProcess`, `TestThread`, `BlockOnReadStdOut`, `DisableCrashLogger`.
- Uses Qt signal/slot observation heavily (`QSignalSpy`) and event-loop timing (`QTestEventLoop`, `QTRY_*`).

**Dependencies**
- Qt Core/Test/Network APIs plus private Unix Qt internals (`qcore_unix_p.h`), OS syscalls/signals (`waitid`, `sigaction`, `rlimit`, `kill`, etc.), and many helper executables built from sibling subdirs.

**Integration role**
- End-to-end validator for `QProcess` behavior across normal and adversarial conditions; acts as regression net for API contracts and OS-specific implementation details.

**Key risks**
- Flakiness from timing/race-heavy tests (timeouts, async signal delivery, process scheduling).
- Environment-sensitive behavior (ASAN, emulation, OS crash reporters, PATH/CWD semantics, resource limits).
- Cross-platform divergence is intentional but increases maintenance complexity.
- Relies on helper binaries and current-directory assumptions; misconfigured testdata path breaks large portions.

**Study notes**
- Read by feature cluster: start/stop basics -> channels/buffering -> env/file redirection -> detach -> threading -> Unix/Windows specialties.
- The comments document historical bug classes (deadlocks, EINTR behavior, signal-handler resets); treat them as regression intent, not incidental test logic.
- Exit-code mapping in forwarding tests is encoded in helper contract; useful when triaging failures quickly.

