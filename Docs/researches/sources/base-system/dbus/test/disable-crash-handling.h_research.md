# Research: sources/base-system/dbus/test/disable-crash-handling.h

Source group: `group-001435-db452280c3ae`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/dbus/test/.gitignore`
- **Purpose:** Keeps generated test binaries, logs, and copied/generated config/service artifacts out of version control in the `test/` tree.
- **Important entries:** `*.log`, `*.trs`, many `/test-*` executables, and generated files under `/data/systemd-activation` and `/data/valid-config-files-system`.
- **Integration role:** Mirrors what `CMakeLists.txt` builds or generates, so local/in-CI test runs stay clean.
- **Risks:** If new test executables/data outputs are added but not ignored, repo noise appears; if over-broad patterns are added, real source files could be hidden from status checks.
- **Study notes:** Compare this list with `add_test_executable`/`add_helper_executable` names in CMake to understand expected build artifacts.

## `sources/base-system/dbus/test/CMakeLists.txt`
- **Purpose:** Build orchestration for dbus test suite: helper libs, test executables, conditional test families, and test data staging/generation.
- **Important symbols/config:** `DBUS_ENABLE_INTRUSIVE_TESTS`, `DBUS_WITH_GLIB`, `ENABLE_TRADITIONAL_ACTIVATION`, `WIN32/WINCE`, `DBUS_INTERNAL_LIBRARIES`, `add_test_executable`, `add_helper_executable`, `TESTDIRS`.
- **Dependencies:** libdbus internals, optional GLib/GIO, Expat, platform-specific helpers, daemon internal targets (`dbus-daemon-internal`, `launch-helper-internal`).
- **Integration role:** Central glue between source tests and runtime layout; copies static fixtures and configures `*.conf.in`/`*.service.in` templates into build tree.
- **Risks:** Heavy feature gating can hide coverage gaps; mismatch between generated data paths and tests can create flaky failures; quoting nuance for `add_helper_executable(test-segfault ...)` is easy to break.
- **Study notes:** Track which tests are “helper” vs “test” executables and map each to corresponding source file and required runtime data.

## `sources/base-system/dbus/test/containers.c`
- **Purpose:** Integration tests for `org.freedesktop.DBus.Containers1` behavior (container server lifecycle, metadata, limits, isolation, and permissions).
- **Important symbols/config:** `Fixture`, `Config`, `DBUS_INTERFACE_CONTAINERS1`, `add_container_server()`, stop modes (`STOP_SERVER_*`), tests like `test_basic`, `test_stop_server`, `test_max_*`.
- **Dependencies:** GLib/GIO GDBus, libdbus for header-field APIs, dbus test harness (`test-utils-glib.h`), container feature macros (`DBUS_ENABLE_CONTAINERS`, `HAVE_GIO_UNIX`).
- **Integration role:** Verifies daemon-side container protocol semantics plus policy and limit configs (`valid-config-files/*.conf`), including cleanup behavior and emitted signals.
- **Risks:** Async loops + sleeps (`iterate_both_main_loops`) can be timing-sensitive; privilege-dependent branches (root/non-root, alternate user) may skip coverage; subtle socket cleanup races are handled by polling loops.
- **Study notes:** Focus first on `setup`/`teardown`, then lifecycle tests (`basic`, `stop-server`) before limit/negative tests; note the explicit libdbus+GDBus mixed usage.

## `sources/base-system/dbus/test/corrupt.c`
- **Purpose:** Regression coverage for receiving corrupt wire data and ensuring clean disconnect behavior instead of undefined handling.
- **Important symbols/config:** `Fixture`, `test_corrupt`, `test_byte_order`, `send_n_bytes`, `not_a_dbus_message`, `CORRUPT_LEN`.
- **Dependencies:** libdbus transport/server APIs, GLib sockets, shared test harness main-context helpers.
- **Integration role:** Exercises protocol robustness for both TCP and Unix transports by injecting malformed bytes after a known-good message exchange.
- **Risks:** Relies on low-level socket access (`dbus_connection_get_socket` + `GSocket` wrapping) and ordering assumptions; platform transport availability can skip tests.
- **Study notes:** Read `test_message()` first to understand baseline “good path”, then malformed injection paths.

## `sources/base-system/dbus/test/dbus-daemon-eavesdrop.c`
- **Purpose:** Integration tests for match-rule `eavesdrop=true|false` semantics on unicast vs broadcast signals.
- **Important symbols/config:** Match rules (`RECEIVER_RULE`, `EAVESDROPPER_RULE`, `STOPPER_RULE`), `SignalDst` enum, `signal_filter`, sender helpers for unicast/broadcast.
- **Dependencies:** libdbus + dbus test harness spawning a daemon and multiple bus connections.
- **Integration role:** Validates policy/match behavior differences between normal listeners and explicit eavesdroppers.
- **Risks:** Test synchronization depends on “stopper” signal ordering; typoed test path prefix (`/eavedrop/...`) is stable but easy to miss in tooling expectations.
- **Study notes:** The stopper-signal pattern is the core determinism mechanism; reuse this mental model when reading other async signal tests.

## `sources/base-system/dbus/test/dbus-daemon.c`
- **Purpose:** Broad integration suite for dbus-daemon core behavior: echo/no-reply semantics, credentials, limits, properties, activation, policy rules, and platform-specific edge cases.
- **Important symbols/config:** `Fixture`, `Config`, filters (`echo_filter`, `hold_filter`, `shouted_signal_filter`), many `test_*` functions, multiple config presets (`valid-config-files/*.conf`).
- **Dependencies:** libdbus core, GLib/GIO, Unix-specific system APIs (`prlimit`, `getgroups`, rlimit), optional FD-passing and activation features.
- **Integration role:** Acts as principal daemon conformance/regression harness, wiring config fixtures to behavior assertions across security and resource-limiting paths.
- **Risks:** Very large surface with many conditional-compilation branches can hide regressions per platform; policy tests are complex and name-driven, making maintenance error-prone; some tests are timing/resource sensitive.
- **Study notes:** Start with fixture lifecycle and helper primitives, then group tests by domain: limits, properties, credentials, activation, policy-prefix matrix.

## `sources/base-system/dbus/test/dbus-test-runner`
- **Purpose:** Minimal shell harness to execute listed test binaries and aggregate PASS/FAIL/SKIP counts.
- **Important symbols/config:** exit code mapping (`0` pass, `77` skip, other fail), summary output intentionally avoids “FAIL” on success-only runs.
- **Dependencies:** POSIX shell + `expr`; expects first arg as test directory and remaining args as executable names.
- **Integration role:** Convenience wrapper for batch test execution in environments not using richer harnesses.
- **Risks:** Uses legacy backtick `expr`; non-standard skip codes won’t be recognized; invalid directory exits `0` after usage message (could mask invocation mistakes).
- **Study notes:** Useful to understand CI log grepping conventions in this repo (“PASS:”, “SKIP:”, “FAIL:” tokens).

## `sources/base-system/dbus/test/disable-crash-handling.c`
- **Purpose:** Utility to suppress platform crash dialogs/core-dump behavior so crash-intent tests (notably segfault tests) yield deterministic exit behavior.
- **Important symbols/config:** `_dbus_disable_crash_handling()`, Windows `SetErrorMode`/`SetUnhandledExceptionFilter`, Unix `setrlimit(RLIMIT_CORE)` and Linux `prctl(PR_SET_DUMPABLE)`.
- **Dependencies:** platform APIs, compile-time feature probes (`HAVE_SETRLIMIT`, `HAVE_PRCTL`, etc.).
- **Integration role:** Shared test utility isolated from broader test utils to avoid sanitizer-linkage side effects in crash tests.
- **Risks:** Behavior differs by OS and kernel settings; best-effort disabling may not fully suppress external crash handlers in all environments.
- **Study notes:** Read together with its header and with `test-segfault` build notes in CMake to understand why it is separately compiled.

## `sources/base-system/dbus/test/disable-crash-handling.h`
- **Purpose:** Declaration boundary for crash-handling suppression helper used by crash-oriented tests.
- **Important symbols/config:** `void _dbus_disable_crash_handling (void);`
- **Dependencies:** None beyond consumer includes.
- **Integration role:** Keeps crash helper callable without pulling in broader test utility internals.
- **Risks:** Minimal; only mismatch risk is signature drift with implementation.
- **Study notes:** Tiny file; value is architectural separation, not logic.

## `sources/base-system/dbus/test/fdpass.c`
- **Purpose:** Stress and conformance tests for Unix FD passing through D-Bus, including relay behavior, limits, flood, and malicious/oversized FD scenarios.
- **Important symbols/config:** constants (`MAX_MESSAGE_UNIX_FDS`, `MAX_INCOMING_UNIX_FDS`, `TOO_MANY_FDS`, `SOME_MESSAGES`), relay topology fixture, tests `test_relay`, `test_too_many`, `test_too_many_split`, `test_flood`, `test_odd_limit`.
- **Dependencies:** libdbus internals/sysdeps, Unix APIs (`open`, `dup`, `rlimit`), GLib, test harness; gated by `HAVE_UNIX_FD_PASSING`.
- **Integration role:** Verifies daemon/connection enforcement of FD count rules and robustness against boundary/abusive traffic.
- **Risks:** Intentionally pushes OS FD/resource limits and relies on platform behavior; some tests can skip based on `RLIMIT_NOFILE`; uses non-public-ish low-level socket write path for crafted split-FD attack case.
- **Study notes:** Understand the left-server-right relay model first; then read normal path (`relay`/`limit`) before adversarial cases (`too_many_split`).

## `sources/base-system/dbus/test/glib-tap-test.sh`
- **Purpose:** Wrapper to force GLib GTest executables to emit TAP (`--tap`) for Automake-compatible test output.
- **Important symbols/config:** Windows `.exe` branch strips CRLF via `sed 's/\r$//'` and preserves exit status through temp file.
- **Dependencies:** POSIX shell, `sed`, filesystem write access for temporary status file.
- **Integration role:** Normalizes TAP output/exit code handling across Unix and Windows executable contexts.
- **Risks:** Temp-file approach could collide under unusual parallel invocations with same executable path; assumes writable test directory.
- **Study notes:** Key detail is CRLF normalization to avoid invalid TAP lines when running Windows binaries.

