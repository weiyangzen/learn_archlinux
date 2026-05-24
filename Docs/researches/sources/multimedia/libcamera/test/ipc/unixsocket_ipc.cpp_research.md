# Research: sources/multimedia/libcamera/test/ipc/unixsocket_ipc.cpp

Source group: `group-025473-48fa2eb86f34`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/libcamera/test/ipc/meson.build`

- **Purpose**: Defines IPC-related test executables and registers them in Meson’s `ipc` test suite.
- **Important symbols/config**:
  - `ipc_tests`: table of test targets:
    - `unixsocket_ipc` from `unixsocket_ipc.cpp`
    - `unixsocket` from `unixsocket.cpp`
  - Per-target build config:
    - `dependencies : libcamera_private`
    - `link_with : test_libraries`
    - `include_directories : test_includes_internal`
  - `test(..., suite : 'ipc')` integrates each binary into test selection/filtering.
- **Dependencies**: Relies on globally defined Meson variables (`libcamera_private`, `test_libraries`, `test_includes_internal`) from the broader test build setup.
- **Integration role**: Build-system entry point that turns source files into runnable tests and wires them into CI/local `meson test` flows.
- **Risks**:
  - Missing/renamed globals or source files will break configuration/build.
  - No per-test custom args/timeouts here; defaults must be sufficient.
- **Study notes**:
  - This file is declarative; behavior is in the two C++ test files.
  - `foreach` pattern is reusable for adding new IPC tests consistently.

---

## FILE: `sources/multimedia/libcamera/test/ipc/unixsocket.cpp`

- **Purpose**: Low-level IPCUnixSocket functional test validating payload data handling, FD passing, FD order, request/response behavior, and shutdown between a parent (“master”) and fork+exec child (“slave”).
- **Important symbols/config**:
  - Command protocol bytes: `CMD_CLOSE`, `CMD_REVERSE`, `CMD_LEN_CALC`, `CMD_LEN_CMP`, `CMD_JOIN`.
  - `calculateLength(int fd)`: helper using `lseek` to compute file length.
  - `UnixSocketTestSlave`:
    - Binds socket FD, event-loop reads (`readyRead`), executes command switch, sends responses.
    - `CMD_JOIN` concatenates received FD contents into a temp file and returns resulting FD.
  - `UnixSocketTest`:
    - Process lifecycle: `slaveStart()` (`fork` + `execl(self(), ..., fd)`), `slaveStop()` (`waitpid`).
    - Test cases: `testReverse`, `testEmptyFail`, `testCalc`, `testCmp`, `testFdOrder`.
    - `call()` implements sync-style round trip via event loop + 2s timeout.
- **Dependencies**:
  - libcamera base event system: `EventDispatcher`, `Thread`, `Timer`.
  - Internal IPC primitive: `IPCUnixSocket`.
  - Test utilities: `Test` base and `test::createTemporaryFile()`.
  - POSIX process/file APIs (`fork`, `exec`, `dup`, `lseek`, `read`, `write`, `waitpid`).
- **Integration role**:
  - Validates transport semantics beneath higher-level IPC abstractions.
  - Exercises mixed payload modes: data-only, FD-only, and data+FD.
  - Confirms child process behavior through real process boundary, not in-process mocks.
- **Risks**:
  - Potential FD leak on early-return error paths (e.g., partial setup failures).
  - `CMD_LEN_CMP` assumes message has enough bytes for `int`; malformed payload would be unsafe (acceptable in trusted test path).
  - `calculateLength` uses `int` from `lseek`; large files could overflow in theory.
  - Timeout/event-loop assumptions may be flaky under heavy load.
- **Study notes**:
  - Good reference for raw `IPCUnixSocket::Payload` contract (`data` + `fds`).
  - Demonstrates why `TEST_REGISTER()` is avoided: binary dual-role client/server.
  - `prepareFDs()` using `self()` file as deterministic FD content source is a practical pattern.

---

## FILE: `sources/multimedia/libcamera/test/ipc/unixsocket_ipc.cpp`

- **Purpose**: Higher-level IPC test for `IPCPipeUnixSocket` and `IPCMessage` semantics (sync call with cookie, async update, serialization/deserialization).
- **Important symbols/config**:
  - Commands: `CmdExit`, `CmdGetSync`, `CmdSetAsync`.
  - State constants: `kInitialValue = 1337`, `kChangedValue = 9001`.
  - `UnixSocketTestIPCSlave`:
    - Receives raw payload, wraps in `IPCMessage`.
    - `CmdGetSync`: echoes cookie in response header and returns serialized `int32_t`.
    - `CmdSetAsync`: updates internal value from serialized payload.
    - `CmdExit`: terminates loop.
  - `UnixSocketTestIPC`:
    - Creates `IPCPipeUnixSocket("", self().c_str())`.
    - `getValue()` via `sendSync`.
    - `setValue()` and `exit()` via `sendAsync`.
    - Verifies initial value, changed value, and graceful exit command.
- **Dependencies**:
  - Internal IPC stack: `IPCPipe`, `IPCPipeUnixSocket`, `IPCMessage`.
  - Serialization: `IPADataSerializer<int32_t>`.
  - libcamera event/thread base and test harness.
  - POSIX runtime for child process startup conventions.
- **Integration role**:
  - Bridges transport and RPC-like layer validation.
  - Confirms sync/async APIs and message header cookie behavior work end-to-end with a real spawned peer.
- **Risks**:
  - Minimal validation of malformed message payloads/unknown commands.
  - `main()` argument contract is positional (`argc == 3`, FD in `argv[2]`); fragile if launcher behavior changes.
  - Assumes serializer and endian/format expectations are consistent on both ends (same binary in test, so controlled).
- **Study notes**:
  - Useful exemplar of migrating from raw payload IPC to `IPCMessage` + serializer-based typed data.
  - Tests only a scalar payload path; complex structs/FD-attached messages are covered elsewhere (or need additional tests).

