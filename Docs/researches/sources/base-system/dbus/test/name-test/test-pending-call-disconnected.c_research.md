# Research: sources/base-system/dbus/test/name-test/test-pending-call-disconnected.c

Source group: `group-001461-9fd1bef8299d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/dbus/test/name-test/.gitignore`
- **Purpose:** Excludes generated test binaries and temporary bus config files from VCS.
- **Important entries:** `/test-*` executables and `/tmp-session-bus.*.conf`.
- **Integration role:** Keeps this test directory clean across local/CI builds for both shell-driven and build-system-driven test runs.
- **Risks:** If new generated artifacts are added but not ignored, repo noise and accidental commits increase.
- **Study notes:** Naming pattern confirms tests are built in-tree in this directory.

### `sources/base-system/dbus/test/name-test/CMakeLists.txt`
- **Purpose:** CMake test wiring for `name-test` suite.
- **Important symbols/config:** `DBUS_INTERNAL_CLIENT_DEFINITIONS`, `DBUS_INTERNAL_LIBRARIES`, `WIN32`, `ENABLE_TRADITIONAL_ACTIVATION`.
- **Dependencies:** Links test executables against internal dbus libs and `dbus-testutils`; uses helper/session test macros (`add_session_test_executable`, `add_helper_executable`, etc.).
- **Integration role:** Defines platform split (`test-autolaunch-win` vs `test-autolaunch`) and gates activation-specific tests.
- **Risks:** Cross-build drift versus Meson if test lists/conditions diverge; `test-thread-init` target name differs from source (`test-threads-init.c`) but appears intentional.
- **Study notes:** Traditional-activation tests are explicitly optional.

### `sources/base-system/dbus/test/name-test/meson.build`
- **Purpose:** Meson equivalent for building/running intrusive `name-test` cases.
- **Important symbols/config:** `intrusive_tests`, `platform_windows`, `platform_unix`, `use_traditional_activation`, `dbus_run_session`, `test_env`, `test_protocol`.
- **Dependencies:** `libdbus`, `libdbus_internal`, `libdbus_testutils`, `dbus_dependencies`; some tests depend on `test_service`/`test_privserver`.
- **Integration role:** Central runner: wraps most tests under temporary session daemon via `dbus_run_session`; separately invokes `run-test.sh` and `run-test-systemserver.sh` on Unix.
- **Risks:** `test-autolaunch` is built but excluded from direct Meson `test()` loop, relying on shell harness; timeout sensitivity (`test-pending-call-timeout` set to 75s).
- **Study notes:** This file is the most complete map of runtime orchestration and dependency ordering.

### `sources/base-system/dbus/test/name-test/run-test-systemserver.sh`
- **Purpose:** TAP-style shell harness validating behavior with a “session-like system” config.
- **Important symbols/config:** `DBUS_TEST_NAME_RUN_TEST_SCRIPT`, `DBUS_TEST_CONFIG_FILE`, `DBUS_TEST_NAME_IN_SYS_RUN_TEST`, `XDG_RUNTIME_DIR`.
- **Dependencies:** `run-with-tmp-session-bus.sh`, `dbus-send`, optional `libtool`, optional `dbus-monitor`.
- **Integration role:** Re-execs inside temp session bus, then runs one negative `dbus-send` call expecting `DBus.Error`.
- **Risks:** Uses temp file `output.tmp` in cwd (collision risk in parallel runs); hardcoded single-test TAP plan must match actual executed tests.
- **Study notes:** Explicitly checks both exit code and output phrase, not just command failure.

### `sources/base-system/dbus/test/name-test/run-test.sh`
- **Purpose:** TAP harness for `test-autolaunch` on Unix.
- **Important symbols/config:** `DBUS_TEST_NAME_RUN_TEST_SCRIPT`, `DBUS_TEST_NAME_IN_RUN_TEST`, `XDG_RUNTIME_DIR`.
- **Dependencies:** `run-with-tmp-session-bus.sh`, built test binary, optional `libtool`, optional `dbus-monitor`.
- **Integration role:** Ensures autolaunch test is run in controlled temporary session bus context.
- **Risks:** Fixed TAP plan `1..1`; if expanded without updating plan, harness output becomes inconsistent.
- **Study notes:** This script is why Meson skips direct execution of `test-autolaunch`.

### `sources/base-system/dbus/test/name-test/test-autolaunch-win.c`
- **Purpose:** Windows-focused autolaunch coverage across scope modes and repeated loops.
- **Important symbols/config:** `use_bus_get`, `add_wait_time`, `RunTestFlags`, `autolaunch_handle`, `_dbus_test_win_*` hooks, `DBUS_TEST_FLAGS_CHECK_MEMORY_LEAKS`.
- **Dependencies:** Internal dbus test APIs (`dbus-test-tap`, `dbus-test`, `test-utils`, internal string helpers), Win32 process APIs (`TerminateProcess`, `CloseHandle`).
- **Integration role:** Validates that autolaunched daemon startup/addressing works for default/custom/install/user scopes and repeated connect/shutdown cycles.
- **Risks:** Hard kill via `TerminateProcess` can hide graceful-shutdown bugs; several fatal paths abort entire test run; global state (`autolaunch_handle`, `use_bus_get`) can complicate future parallelization.
- **Study notes:** Uses explicit command-line injection for autolaunch daemon config (`listen-autolaunch-win.conf`) and checks error/result XOR discipline.

### `sources/base-system/dbus/test/name-test/test-autolaunch.c`
- **Purpose:** Minimal autolaunch sanity check for non-Windows path.
- **Important symbols/config:** `DBUS_ENABLE_X11_AUTOLAUNCH`, `_dbus_read_local_machine_uuid`, `dbus_bus_get(DBUS_BUS_SESSION)`.
- **Dependencies:** Public dbus API plus internal UUID/env helpers.
- **Integration role:** Confirms connection/error consistency and enforces stricter expectation when X11 autolaunch is enabled and `DISPLAY` is set.
- **Risks:** Intentionally tolerant in non-X environments, so it may not fail even if autolaunch is unavailable there.
- **Study notes:** Primary guarantee is internal consistency (`conn` and `error` state), not universal success.

### `sources/base-system/dbus/test/name-test/test-ids.c`
- **Purpose:** Verifies retrieval and format of bus/server IDs.
- **Important symbols/config:** `dbus_connection_get_server_id`, `dbus_bus_get_id`, TAP output with incremental `test_num`.
- **Dependencies:** Session bus connection; skipped under `RUNNING_ON_VALGRIND`.
- **Integration role:** Guards invariant that IDs are present and 32 chars.
- **Risks:** Assumes fixed ID length (32); any protocol-level format change would break test.
- **Study notes:** Emits TAP plan at end (`1..N`) after tests run.

### `sources/base-system/dbus/test/name-test/test-pending-call-disconnected.c`
- **Purpose:** Regression test for pending-call cleanup when connection is closed before reply handling.
- **Important symbols/config:** data-slot APIs (`dbus_*_allocate_data_slot`), `count` ref tracker, `free_data` callbacks.
- **Dependencies:** Private bus connection, EchoService `Exit` call path, pending-call APIs.
- **Integration role:** Validates no leaked slot-attached data for connection/message/pending/reply in disconnect path.
- **Risks:** Minimal error checking for some API returns (assumes slot alloc/send succeed); exits immediately on failures.
- **Study notes:** Core assertion is `count == 0` after full teardown.

### `sources/base-system/dbus/test/name-test/test-pending-call-dispatch.c`
- **Purpose:** Regression for “stuck in poll” issue with multiple pending replies.
- **Important symbols/config:** dual pending calls (`Echo` and DBus `Introspect`), 100-iteration loop, 5-second guard.
- **Dependencies:** Session bus + test echo service; monotonic time helper `_dbus_get_monotonic_time`.
- **Integration role:** Ensures blocking on one pending reply does not deadlock after another consumes socket data.
- **Risks:** Timing-based failure threshold can be flaky under severe load/slow CI.
- **Study notes:** Sends `Exit` to echo service at end to clean test-side service lifecycle.

### `sources/base-system/dbus/test/name-test/test-pending-call-timeout.c`
- **Purpose:** Validates pending-call behavior across timeout values (`-1`, `10000`, `INT_MAX`).
- **Important symbols/config:** `_method_call`, `_run_iteration`, `DelayEcho` method.
- **Dependencies:** Session bus + echo service; pending-call block/reply APIs.
- **Integration role:** Confirms successful completion for default/specific/very-large timeout semantics over repeated iterations.
- **Risks:** Does not assert elapsed time bounds, only success/non-error; could miss subtle timeout-accuracy regressions.
- **Study notes:** Marked slow in Meson suite via higher timeout at harness level.

### `sources/base-system/dbus/test/name-test/test-privserver-client.c`
- **Purpose:** Tests private server connection lifecycle and disconnect signaling.
- **Important symbols/config:** `PRIVSERVER_SERVICE`, `PRIVSERVER_DIED_RULE`, filters for `NameOwnerChanged` and local `Disconnected`.
- **Dependencies:** Session bus, private server test service (`GetPrivateAddress`, `Quit`), internal loop/test utils.
- **Integration role:** Ensures direct private connection reacts correctly when service quits; runs scenarios with/without GUID in address.
- **Risks:** Busy wait loop via `_dbus_loop_iterate` until both flags set can hang if expected signals are missed.
- **Study notes:** Repeats with `dbus_shutdown()` between runs to stress reinit/teardown stability.

### `sources/base-system/dbus/test/name-test/test-shutdown.c`
- **Purpose:** Exercises repeated open/setup/shutdown/unref cycles for shared session bus connections.
- **Important symbols/config:** `open_destroy_shared_session_bus_connection`, address GUID stripping (platform-conditional), `dbus_shutdown`.
- **Dependencies:** `DBUS_SESSION_BUS_ADDRESS`, internal loop from `test-utils.h`.
- **Integration role:** Regression coverage for shutdown/reinit safety across multiple cycles.
- **Risks:** Assumes env var formatting (comma-separated GUID on non-Windows); malformed env would fail assertions.
- **Study notes:** Uses direct `dbus_connection_open` on stripped address, not bus convenience APIs.

### `sources/base-system/dbus/test/name-test/test-threads-init.c`
- **Purpose:** Verifies late `dbus_threads_init_default()` does not destabilize connection lock objects.
- **Important symbols/config:** `_dbus_connection_test_get_locks`, `check_mutex_lock`, `check_condvar_lock`, two-phase checks (before/after thread init).
- **Dependencies:** Internal connection-testing APIs, session bus, echo service.
- **Integration role:** Guards thread-init transition behavior and reuses pending-call iteration logic to exercise dispatch path.
- **Risks:** Relies on internal lock-introspection APIs and pointer-identity assumptions; sensitive to internal implementation refactors.
- **Study notes:** Complements dispatch regression by coupling it with lock/condvar invariants across thread subsystem initialization.

