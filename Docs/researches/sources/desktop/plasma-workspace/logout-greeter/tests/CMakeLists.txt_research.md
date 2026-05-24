# Research: sources/desktop/plasma-workspace/logout-greeter/tests/CMakeLists.txt

Source group: `group-012670-197d7f3246bd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/plasma-workspace/logout-greeter/tests/CMakeLists.txt`
- **Purpose:** Defines build/test wiring for the logout greeter test executable.
- **Important symbols/configuration:**  
  - `configure_file(config.h.cmake .../config.h)` generates a build-time header with resolved install paths.  
  - `add_executable(logout-greeter-test main.cpp)` creates the test binary.  
  - `target_link_libraries(... Qt::Core Qt::Concurrent)` declares required Qt modules.  
  - `ecm_mark_as_test(logout-greeter-test)` registers it as a test in ECM/CMake test flow.
- **Dependencies:** CMake, ECM macros, Qt Core + Concurrent.
- **Integration role:** Bridges source test code with install-layout-dependent config and test runner registration.
- **Risks:** Test depends on runtime availability of installed greeter binary path; build may succeed while runtime test fails if install layout/env differs.
- **Study notes:** Check where this target is invoked in CTest/CI and whether tests run against build-tree or install-tree artifacts.

### FILE: `sources/desktop/plasma-workspace/logout-greeter/tests/config.h.cmake`
- **Purpose:** Template header that injects the absolute path of the logout greeter executable into test code.
- **Important symbols/configuration:**  
  - `LOGOUT_GREETER_BIN` → `"${CMAKE_INSTALL_FULL_LIBEXECDIR}/ksmserver-logout-greeter"`.
- **Dependencies:** CMake install directory variables; inclusion from generated `config.h`.
- **Integration role:** Provides compile-time constant used by the test process launcher.
- **Risks:** Hard-codes install prefix/libexec location at configure time; relocation or nonstandard runtime layout can break process start.
- **Study notes:** Verify whether packaging/CI ensures this exact path exists when the test executes.

### FILE: `sources/desktop/plasma-workspace/logout-greeter/tests/main.cpp`
- **Purpose:** End-to-end style test harness that launches `ksmserver-logout-greeter`, passes mode-related options, and validates that it writes a result to a pipe.
- **Important symbols/configuration:**  
  - `readFromPipe(int pipe)`: reads one line from pipe FD; exits with failure if open/read yields empty result.  
  - CLI options mirrored into child process args: `--shutdown-allowed`, `--choose`, `--mode`.  
  - Always passes `--mode-fd <fd>` to child for IPC.  
  - Uses `LOGOUT_GREETER_BIN` from generated config header.  
  - `QProcess` error/exit handling forces nonzero app exit on launch/runtime failure.  
  - `QtConcurrent::run` + `QFutureWatcher` prevents blocking main event loop while reading pipe after child exits.
- **Dependencies:** Qt Core (`QCoreApplication`, parser, process, file), Qt Concurrent (`QtConcurrent::run`, `QFutureWatcher`), POSIX `pipe()/close()` and file-descriptor semantics.
- **Integration role:** Validates greeter binary contract: accepts CLI flags and writes selected/initial mode data to provided FD before/at termination.
- **Risks:**  
  - Reads only a single line; additional protocol output is ignored.  
  - No explicit timeout; hangs are possible if process never finishes or pipe read blocks unexpectedly.  
  - Assumes child can access inherited FD and writes newline-terminated content.
- **Study notes:**  
  - Follow how `ksmserver-logout-greeter` implements `--mode-fd` to confirm protocol expectations.  
  - Review CI behavior for headless environments since this launches a greeter binary that may have UI/runtime prerequisites.

