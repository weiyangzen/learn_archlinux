# Research: sources/desktop/qtbase/tests/auto/network/socket/qlocalsocket/socketprocess/CMakeLists.txt

Source group: `group-016372-18d5aff90fc5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/qtbase/tests/auto/network/socket/qlocalsocket/socketprocess/CMakeLists.txt`

**Purpose**
- Defines a small test helper executable `socketprocess` for Qt local-socket auto tests.

**Important symbols/configuration**
- `qt_internal_add_executable(socketprocess ...)`
- `OUTPUT_DIRECTORY "${CMAKE_CURRENT_BINARY_DIR}/"` keeps binary in the test build dir.
- `SOURCES main.cpp`
- `LIBRARIES Qt::Network Qt::Test`

**Dependencies**
- Build-time/runtime linkage on `Qt::Network` (for `QLocalSocket`/`QLocalServer`) and `Qt::Test` (test infrastructure consistency, even if not directly visible in `main.cpp`).

**Integration role**
- Produces the process binary used by `qlocalsocket` tests to run server/client roles externally (process-level behavior testing, not just in-process API calls).

**Risks**
- Tight coupling to Qt internal build macros (`qt_internal_add_executable`), so portability outside Qt’s build system is limited.
- Output directory assumptions can break test harness discovery if changed.

**Study notes**
- This is intentionally minimal; the test behavior is entirely in `main.cpp`.
- If test runner failures occur (“helper binary not found”), start by checking this target name/output path.

---

### FILE: `sources/desktop/qtbase/tests/auto/network/socket/qlocalsocket/socketprocess/main.cpp`

**Purpose**
- Implements a dual-mode helper process:
  - `--server <n>`: accepts `n` local-socket connections and writes fixed payload.
  - `--client`: connects to server, reads payload, validates content.
- Used to exercise `QLocalSocket`/`QLocalServer` behavior across process boundaries.

**Important symbols/configuration**
- `serverName = "qlocalsocket_autotest"`: fixed local server endpoint.
- `testData = "test"`: expected transferred payload.
- `runServer(int numberOfConnections)`:
  - `removeServer(serverName)` cleanup before bind.
  - `listen(serverName)`, then repeated `waitForNewConnection(30000)`.
  - Writes `testData`, waits for bytes written, checks socket error state.
- `runClient()`:
  - Retry loop for connect (`waitForConnected`) up to ~5s with 500ms backoff.
  - Retries only on `ServerNotFoundError`/`ConnectionRefusedError`.
  - Reads via `readLine()` then compares to `testData`.
- `main(...)`:
  - Strict CLI parsing, numeric conversion for server connection count, explicit failure codes/messages.

**Dependencies**
- Qt core/event pieces: `QCoreApplication`, `QElapsedTimer`, `QEventLoop`, `QTimer`.
- Qt network local IPC: `QLocalServer`, `QLocalSocket`.
- C stdio + process exit codes.

**Integration role**
- Serves as deterministic fixture binary for auto tests, enabling:
  - startup-race handling (client retry),
  - connection acceptance sequencing,
  - write/read correctness checks,
  - error-path signaling via nonzero exit.

**Risks**
- Shared fixed `serverName` can collide with concurrent test runs on same host/session.
- `readLine()` with payload `"test"` (no newline) relies on EOF/availability behavior; works here but is subtly API-sensitive.
- Server allocates `QLocalServer` on heap with `qApp` parent; fine for process-lifetime tests, but sockets from `nextPendingConnection()` are not explicitly cleaned in-loop.
- Blocking waits (`30s`, connect waits) can slow failures.

**Study notes**
- Good example of robust test helper CLI with explicit diagnostics.
- Retry logic pattern (elapsed timer + event loop delay) is useful for flaky startup synchronization.
- Error-state check `socket->error() != UnknownSocketError` after write is a notable invariant being asserted by this test helper.

