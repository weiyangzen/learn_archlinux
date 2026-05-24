# Research: sources/desktop/qtbase/tests/auto/network/socket/qtcpserver/crashingServer/CMakeLists.txt

Source group: `group-016376-cec4886a35ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/qtbase/tests/auto/network/socket/qtcpserver/crashingServer/CMakeLists.txt`

- **Purpose**: Defines a small test helper executable named `crashingServer` used by Qt network socket tests.
- **Important build symbols/config**:
  - `qt_internal_add_executable(crashingServer ...)` creates an internal test binary.
  - `OUTPUT_DIRECTORY "${CMAKE_CURRENT_BINARY_DIR}/"` ensures the helper lands in the test build dir for easy invocation by the parent test.
  - Sources include:
    - `main.cpp` (server behavior)
    - `../../../../../shared/disablecoredumps.cpp` (shared test utility, likely to suppress core dumps during intentional crash scenarios).
  - Links `Qt::Network`.
- **Dependencies**:
  - Qt internal CMake API (`qt_internal_add_executable`).
  - Qt Network module at link time.
  - Shared test utility source outside this folder.
- **Integration role**: Acts as an auxiliary process for `QTcpServer` test flows where the tested behavior requires a server process that crashes after accepting/awaiting a connection.
- **Risks/notes**:
  - Relative path to `disablecoredumps.cpp` is brittle if directory structure changes.
  - Internal Qt CMake macro ties this to Qt’s in-tree test infrastructure.

## FILE: `sources/desktop/qtbase/tests/auto/network/socket/qtcpserver/crashingServer/main.cpp`

- **Purpose**: Implements a deliberately crashing localhost TCP server for automated test scenarios.
- **Runtime flow**:
  - Starts `QCoreApplication`.
  - Parses port from `argv[1]`.
  - Binds `QTcpServer` on `QHostAddress::LocalHost`.
  - On listen success: prints `Listening`, waits up to 5s for a connection, then calls `qFatal("Crash")` to terminate intentionally.
  - On listen failure: prints error; on Linux + `AddressInUseError`, attempts diagnostic handoff to `ss -nap sport = <port>` via `execvp`.
- **Important symbols/configuration**:
  - `QTcpServer::listen`, `server.errorString()`, `server.serverError()`.
  - Error comparison against `QTcpSocket::AddressInUseError`.
  - Linux-only diagnostic block with `dup2` and `execvp`.
  - `waitForNewConnection(5000)` hardcoded timeout.
- **Dependencies**:
  - Qt Core (`QCoreApplication`, `QByteArrayView`).
  - Qt Network (`QTcpServer`, `QTcpSocket`, `QHostAddress`).
  - POSIX APIs on Unix/Linux (`dup2`, `execvp`, `unistd.h`).
  - External tool `ss` expected in `PATH` for Linux diagnostics.
- **Integration role**: External fixture process for tests that need deterministic server lifecycle and crash behavior (likely validating client/server robustness across peer termination).
- **Risks**:
  - Argument guard appears incorrect: `if (argc < 1)` should normally be `argc < 2` before reading `argv[1]`; current code can read missing argument and fail unpredictably.
  - `ss` execution replaces process image; diagnostic path behavior differs significantly by platform.
  - Hardcoded 5s wait may create timing sensitivity in slow CI environments.
- **Study notes**:
  - This helper is intentionally hostile (forced crash), so abnormal termination is expected behavior, not a bug in test context.
  - Localhost-only binding reduces external interference and keeps test scope local.

