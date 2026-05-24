# Research: sources/base-system/dbus/test/test-platform-mutex.c

Source group: `group-001437-7362d03634ce`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/dbus/test/test-platform-mutex.c`
- **Purpose:** Platform mutex regression/unit checks for internal libdbus mutex wrappers (`DBusCMutex`, `DBusRMutex`) via `_dbus_test_main`.
- **Important symbols/config:**
  - `fail_if_mutex_is_null` macro fails test immediately.
  - Test funcs `_dbus_check_*` compare `_dbus_get_check_failed_count()` before/after API misuse.
  - `#ifdef DBUS_WIN`: NULL/double-free misuse cases are only tested on Windows.
  - `main()` sets `DBUS_FATAL_WARNINGS=0` so warning paths increment check-failure counters instead of aborting.
- **Dependencies:** Internal test/TAP utilities (`dbus-test.h`, `test-utils.h`) and platform mutex APIs in `dbus-sysdeps`.
- **Integration role:** Validates expected behavior of lock primitives used across libdbus internals, especially defensive checks in Windows implementation.
- **Risks:** Unix paths intentionally skip NULL-pointer misuse due to likely segfault; coverage differs by platform.
- **Study notes:** Good map of intended API contract differences (Windows defensive checks vs Unix raw-struct behavior).

## `sources/base-system/dbus/test/test-privserver.c`
- **Purpose:** Runs a private `DBusServer` and exposes its private address via session bus methods for integration tests.
- **Important symbols/config:**
  - Service name/interface: `org.freedesktop.DBus.TestSuite.PrivServer`.
  - Methods handled in filter: `GetPrivateAddress`, `Quit`.
  - `TEST_LISTEN` controls private server listen address.
  - Skips entirely under Valgrind (`RUNNING_ON_VALGRIND`).
- **Dependencies:** `test-utils.h` loop/connection/server setup helpers; low-level libdbus server APIs.
- **Integration role:** Helper process used by tests that need an out-of-band private server endpoint plus bus-discoverable control plane.
- **Risks:** `die()` exits immediately on OOM/send failures; abrupt termination can make parent tests flaky if cleanup assumptions are strict.
- **Study notes:** Demonstrates dual-channel pattern: session bus control + separate private transport under test.

## `sources/base-system/dbus/test/test-segfault.c`
- **Purpose:** Intentional crash helper binary for supervisor/crash-handling tests.
- **Important symbols/config:**
  - Calls `_dbus_disable_crash_handling()` first.
  - Uses `raise(SIGSEGV)` when available; fallback null write otherwise.
- **Dependencies:** `disable-crash-handling.h`, signal support macros from `config.h`.
- **Integration role:** Child process fixture to verify parent tooling around abnormal termination.
- **Risks:** By design always crashes; must be isolated subprocess only.
- **Study notes:** Very small deterministic crash target; useful for timeout/reaper tests.

## `sources/base-system/dbus/test/test-service.c`
- **Purpose:** Main echo-style activated service fixture implementing several test methods and a signal.
- **Important symbols/config:**
  - Object path: `/org/freedesktop/TestSuite`; interface: `org.freedesktop.TestSuite`.
  - Methods: `Echo`, `DelayEcho`, `Exit`, `EmitFoo`, `RunHelloFromSelf`, `HelloFromSelf`.
  - Optional daemonization simulation on Unix via `fork` argument (`argv[2] == "fork"`).
  - Uses `DBUS_BUS_STARTER` for activation context.
- **Dependencies:** `test-utils.h` main-loop integration helpers; libdbus object path/filter APIs.
- **Integration role:** Core IPC behavior fixture for many activation/message-path tests.
- **Risks:**
  - In `check_hello_from_self_reply`, error path calls `dbus_message_new_error (echo_reply, ...)` where `echo_reply` is NULL/uninitialized as source message; likely bug-prone.
  - Global state (`loop`, flags) means not reusable in-process.
- **Study notes:** Rich example of asynchronous pending-call callback flow plus re-entrant self-call behavior.

## `sources/base-system/dbus/test/test-shell-service.c`
- **Purpose:** Variant test service that echoes its own command-line args back over D-Bus.
- **Important symbols/config:**
  - Service name fixed: `org.freedesktop.DBus.TestSuiteShellEchoServiceSuccess`.
  - `EchoData` (`argc`/`argv`) stored as object-path user data and returned by `Echo`.
  - Handles `Echo` and `Exit`.
- **Dependencies:** `test-utils.h`, libdbus object-path data APIs.
- **Integration role:** Validates shell activation and argument propagation semantics.
- **Risks:** Returns potentially sensitive argv content; intended only for controlled test environments.
- **Study notes:** Demonstrates object-path user-data roundtrip check via `dbus_connection_get_object_path_data`.

## `sources/base-system/dbus/test/test-sleep-forever.c`
- **Purpose:** Helper binary that never exits (infinite sleep loop).
- **Important symbols/config:** Cross-platform `sleep` mapping (`Sleep` on Windows).
- **Dependencies:** Minimal libc/system sleep APIs.
- **Integration role:** Used to test timeout, kill, and stuck-child handling in harness/tooling.
- **Risks:** Hangs forever unless externally terminated.
- **Study notes:** Simple deterministic “stuck process” fixture.

## `sources/base-system/dbus/test/test-utils-glib.c`
- **Purpose:** GLib-based test utility layer: daemon spawning, multi-user connection setup, timeout enforcement, filesystem helpers, async helpers.
- **Important symbols/config:**
  - Daemon startup: `spawn_dbus_daemon()`, `test_get_dbus_daemon()`.
  - Multi-user enums handled via `TestUser`; privilege transitions via `setuid/setresuid` on supported Linux.
  - Timeout guardrails: `set_timeout()`, `DBUS_TEST_TIMEOUT_MULTIPLIER`, SIGALRM fallback.
  - Env-driven behavior: `DBUS_TEST_DATA`, `DBUS_TEST_DATADIR`, `DBUS_TEST_DAEMON`, `DBUS_TEST_DAEMON_ADDRESS`, `XDG_RUNTIME_DIR`.
  - Bus helpers: `test_try_connect_to_bus*`, `test_main_context_call_and_wait`.
- **Dependencies:** GLib/GIO (`g_spawn_*`, `GDBusConnection`, main loop), libdbus, Unix process APIs.
- **Integration role:** Central infra for GLib-style integration tests and privileged/non-privileged scenario coverage.
- **Risks:**
  - UID switching is Linux/root-specific and intentionally skipped elsewhere, so coverage varies by CI environment.
  - Busy-ish polling loop while reading daemon address (simple but not elegant).
- **Study notes:** Key file for understanding test orchestration policy and skip semantics.

## `sources/base-system/dbus/test/test-utils-glib.h`
- **Purpose:** Public header for GLib-oriented test helpers and multi-user test API.
- **Important symbols/config:**
  - `TestUser` enum documents intended privilege scenarios.
  - Declarations for daemon spawn/connect/kill/timeout/fs helpers.
  - Compatibility shims for older GLib (`g_steal_pointer`, assert macros).
- **Dependencies:** `dbus.h`, `gio.h`, `glib.h`, `test-utils.h`.
- **Integration role:** Shared contract used by GLib-based test programs (`thread-blocking`, `uid-permissions`, others).
- **Risks:** API surface mixes process-control and DBus helpers; misuse can couple tests tightly to environment assumptions.
- **Study notes:** Read alongside `.c` for behavior; header comments are strong guidance on CI/root use cases.

## `sources/base-system/dbus/test/test-utils.c`
- **Purpose:** Core non-GLib test harness and loop integration utilities for connections/servers, TAP-style test execution, leak checks.
- **Important symbols/config:**
  - Setup/shutdown: `test_connection_*`, `test_server_*`, `test_main_context_*`.
  - TAP runner: `_dbus_test_main()` with `DBusTestCase` and `DBusTestFlags`.
  - Leak checks: `_dbus_check_fdleaks_enter/leave()` (Linux `/proc/self/fd`).
  - Identity helpers: `_dbus_test_append_different_uid/username`.
  - CLI/env controls: `--help`, `--list-tests`, `--tap`, `DBUS_TEST_DATA`, `DBUS_TEST_ONLY`.
- **Dependencies:** Internal loop/sysdeps APIs (`_dbus_loop_*`, `_dbus_close_all`, TAP helpers), platform-specific syscalls.
- **Integration role:** Foundational harness used by many standalone dbus test binaries.
- **Risks:**
  - FD leak check Linux-only; non-Linux misses this signal.
  - Harness uses hard exits on setup failure (`die`/`_dbus_test_fatal`), so partial diagnostics may be limited.
- **Study notes:** This is the canonical execution model for non-GLib tests in this tree.

## `sources/base-system/dbus/test/test-utils.h`
- **Purpose:** Header for core test harness abstractions and runner APIs.
- **Important symbols/config:**
  - `TestMainContext` typedef to `DBusLoop`.
  - `DBusTestCase`, `DBusTestFlags`, `_dbus_test_main()` contract.
  - Connection/server setup and pending-call helper declarations.
- **Dependencies:** libdbus public + internal headers and TAP header.
- **Integration role:** Shared interface glue between individual test binaries and harness implementation.
- **Risks:** Exposes internal-ish abstractions (`DBusLoop`, internals headers), so not suitable as stable external API.
- **Study notes:** Start here to map which helpers are expected in each test.

## `sources/base-system/dbus/test/thread-blocking.c`
- **Purpose:** Regression test for fd.o bug `#102839`: blocking DBus calls from multiple threads sharing a connection should not starve/time out.
- **Important symbols/config:**
  - Fixture spins:
    - one service dispatcher thread,
    - one client dispatcher thread,
    - N caller threads doing `send_with_reply_and_block`.
  - `test_threads()` scales load via `g_test_slow()` and `test_timeout_reset()`.
  - Per-call assertion: latency must stay `< 10s` vs 30s timeout.
- **Dependencies:** GLib threads/conds/mutexes, libdbus, `test-utils-glib` daemon/connect helpers.
- **Integration role:** Concurrency stress coverage for libdbus dispatch + pending-call wakeup behavior.
- **Risks:** Timing-sensitive under overloaded CI; mitigated by generous thresholds and timeout multipliers.
- **Study notes:** Good reference for multi-threaded libdbus usage pattern with dedicated dispatcher thread.

## `sources/base-system/dbus/test/uid-permissions.c`
- **Purpose:** Integration tests for dbus-daemon UID-based permission hardening (`UpdateActivationEnvironment`, `BecomeMonitor`).
- **Important symbols/config:**
  - Parameterized `Config` with `config_file`, `TestUser`, `expect_success`.
  - Uses `valid-config-files/multi-user.conf`.
  - Cases:
    - UAE tested for unprivileged denial (`other`).
    - `BecomeMonitor` expected allow for `root`/`messagebus`, deny for `other`.
- **Dependencies:** `test-utils-glib` for daemon spawning and connecting as alternate user; GLib test framework.
- **Integration role:** Verifies policy enforcement boundaries by caller UID.
- **Risks:** Requires root-capable environment and expected system users; otherwise skips reduce effective coverage.
- **Study notes:** Shows shift from historical UAE behavior to stricter current expectation (documented in comments).

