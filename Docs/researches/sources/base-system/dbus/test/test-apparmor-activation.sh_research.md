# Research: sources/base-system/dbus/test/test-apparmor-activation.sh

Source group: `group-001436-ed7a61c143aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/dbus/test/header-fields.c`
- **Purpose:** OOM-focused regression tests for D-Bus header-field handling, especially unknown/weird header fields in marshaled messages.
- **Important symbols/config:** `Fixture`, `test_weird_header_field()`, `hold_filter()`, byte offsets (`BYTE_ORDER_OFFSET`, `FIELDS_ARRAY_LENGTH_OFFSET`, etc.), modes (`append`, `prepend`, `change`, `multi`), `_dbus_message_remove_unknown_fields()`.
- **Dependencies:** GLib test framework, internal libdbus APIs (`dbus-message-private`, marshal/type-reader internals), test utils that spawn a private `dbus-daemon`.
- **Integration role:** Validates parser/demarshaler behavior, message field preservation/removal semantics, and daemon relay behavior under memory-failure injection.
- **Risks:** Heavy reliance on wire-layout offsets and private APIs; brittle against protocol-layout/internal refactors. Includes known behavior mismatch comment (daemon preserving unknown fields).
- **Study notes:** Key value is coverage of in-place blob surgery + round-trip invariants + OOM safety/cleanup (`dbus_shutdown` + outstanding malloc checks).

## FILE: `sources/base-system/dbus/test/loopback.c`
- **Purpose:** Sanity-check end-to-end loopback over TCP/nonce-TCP/Unix transports, including runtime-dir address generation and builtin peer filters.
- **Important symbols/config:** `Fixture`, `setup[_runtime|_no_runtime]()`, `test_connect()`, `test_bad_guid()`, `test_message()`, `test_builtin_filters()`.
- **Dependencies:** GLib, libdbus server/client APIs, internal `_dbus_connection_get_credentials`, env var manipulation (`XDG_RUNTIME_DIR`).
- **Integration role:** Confirms listener address parsing, connection establishment, credential availability, GUID mismatch disconnect behavior, and builtin Peer.Ping handling.
- **Risks:** Environment-sensitive (socket families, runtime dir semantics, CI platform quirks); uses async wait loops that can time out/flap.
- **Study notes:** Good reference for transport-specific assertions and for expected control-plane messages (`Disconnected`, error/method-return forms).

## FILE: `sources/base-system/dbus/test/manual-authz.c`
- **Purpose:** Manual long-running auth/authz harness for different server policies and auth mechanism combinations.
- **Important symbols/config:** Multiple server handles in `Fixture`; `new_conn_cb()` sets per-server anonymous/user-function policy; callbacks `permissive_*`, `unhappy_*`, `same_uid_*`, `broken_*`.
- **Dependencies:** libdbus server/connection auth hooks, GLib logging, Unix uid APIs / Windows SID path.
- **Integration role:** Demonstrates and manually exercises how connection authorization hooks and anonymous allowances interact.
- **Risks:** Not an automated test (`for (;;)` main loop), no teardown path; intended for interactive/manual inspection only.
- **Study notes:** Useful map of policy combinations; especially how ANONYMOUS-only cases should avoid invoking user-id callbacks.

## FILE: `sources/base-system/dbus/test/manual-backtrace.c`
- **Purpose:** Manual utility to trigger `_dbus_print_backtrace()` or `_dbus_abort()` paths.
- **Important symbols/config:** `test()->test1()->test2()` call chain; `_dbus_print_backtrace`, `_dbus_abort`.
- **Dependencies:** libdbus sysdeps/internal debug facilities.
- **Integration role:** Developer diagnostics for verifying backtrace/abort behavior in local builds.
- **Risks:** Non-automated and intentionally crashy; output depends on platform/toolchain debug support.
- **Study notes:** Minimal repro binary for stack/abort instrumentation checks.

## FILE: `sources/base-system/dbus/test/manual-dir-iter.c`
- **Purpose:** Manual check of internal directory iterator functions.
- **Important symbols/config:** `_dbus_directory_open/get_next_file/close`, `_dbus_concat_dir_and_file`, local `oom()/die()/debug()`.
- **Dependencies:** Internal DBus sysdeps/string APIs, test-utils helper macros.
- **Integration role:** Smoke-tests private filesystem iteration helpers.
- **Risks:** Manual-only; limited assertions (prints filenames, exits on first error).
- **Study notes:** Useful for understanding DBus internal file/path utility API usage patterns.

## FILE: `sources/base-system/dbus/test/manual-paths.c`
- **Purpose:** Manual check for install-root/service-dir path resolution and install-prefix replacement.
- **Important symbols/config:** `print_install_root()`, `print_service_dirs()`, `print_replace_install_prefix()`, `DBUS_BINDIR`.
- **Dependencies:** Internal list/string/sysdeps helpers.
- **Integration role:** Validates runtime path computation logic used by service discovery and install relocation.
- **Risks:** Manual-only; behavior varies by platform/build-time prefixes.
- **Study notes:** Especially relevant for Windows and relocated installs.

## FILE: `sources/base-system/dbus/test/manual-tcp.c`
- **Purpose:** Manual stress-ish loop creating TCP listening servers repeatedly.
- **Important symbols/config:** `_dbus_server_new_for_tcp_socket("localhost",..., family, ...)` looped 1000 times.
- **Dependencies:** Internal server socket API.
- **Integration role:** Quick manual probe for repeated listen/teardown stability and address generation.
- **Risks:** Manual-only; may be noisy and environment-dependent (IPv4/IPv6 stack, localhost behavior).
- **Study notes:** Handy for reproducing transient socket setup failures.

## FILE: `sources/base-system/dbus/test/marshal.c`
- **Purpose:** Serialization/demarshalling sanity tests, including endianness and bytes-needed boundary checks.
- **Important symbols/config:** Static canonical blobs `le_blob`/`be_blob`; `test_endian()`, `test_needed()`, `get_uint32()`.
- **Dependencies:** GLib test runner, libdbus marshal APIs.
- **Integration role:** Guards protocol-level invariants (header fields, serials, reply serials, sizing) and byteswap append behavior.
- **Risks:** Encoded blobs are tightly coupled to protocol layout assumptions; can fail if semantics change.
- **Study notes:** Strong reference for exact D-Bus wire framing expectations and demarshal-length semantics.

## FILE: `sources/base-system/dbus/test/meson.build`
- **Purpose:** Full test build/run/install orchestration for dbus test suite.
- **Important symbols/config:** `test_env` variables, `tests`/`scripts` arrays, suite handling (`slow`, `runs-dbus-daemon`), TAP vs `exitcode` protocol workarounds, installed-tests metadata generation.
- **Dependencies:** Meson features, platform/tool feature flags (`message_bus`, `tools`, `use_glib`, `platform_unix/windows`, `intrusive_tests`), helper binaries/scripts.
- **Integration role:** Central integration matrix deciding what is built, executed at build-time, installed, and under which env/timeouts.
- **Risks:** High conditional complexity; mis-set env/options can silently skip critical coverage.
- **Study notes:** Primary file to understand test topology and prerequisite gating.

## FILE: `sources/base-system/dbus/test/message.c`
- **Purpose:** Targeted OOM and parser robustness tests around `DBusMessage` building/parsing/iteration.
- **Important symbols/config:** `test_array`, `test_fd`, `test_zero_iter`, `test_valid_message_blobs`, `test_invalid_message_blobs`, recursive `iterate_fully()`, OOM harness wrappers.
- **Dependencies:** GLib file I/O for corpus blobs, internal memory accounting, message internal API (`_dbus_message_remove_unknown_fields`).
- **Integration role:** Verifies container iterator lifecycle correctness, fd arg handling, valid/invalid corpus parsing behavior under memory-failure injection.
- **Risks:** Corpus-driven coverage is finite; relies on internal calls and OOM machinery.
- **Study notes:** Good practical guide to iterator open/close/abandon semantics and parser error expectations.

## FILE: `sources/base-system/dbus/test/meta_template.test.in`
- **Purpose:** Installed-test metadata template.
- **Important symbols/config:** `[Test]`, `Type=session`, `Output=TAP`, `Exec=@command@`.
- **Dependencies:** Meson `configure_file` substitution.
- **Integration role:** Generates `.test` descriptors consumed by installed-tests runners.
- **Risks:** Minimal; wrong `Exec` template would break installed test invocation.
- **Study notes:** Small but critical glue for packaging-time test discoverability.

## FILE: `sources/base-system/dbus/test/mkdir-m700.py`
- **Purpose:** Helper to create runtime dir with best-effort `0700`.
- **Important symbols/config:** `os.makedirs(..., exist_ok=True)`, `os.chmod(..., 0o700)` wrapped in `try/except`.
- **Dependencies:** Python stdlib only.
- **Integration role:** Ensures test runtime directory exists with expected permissions where possible.
- **Risks:** Permission semantics differ on MSYS2/Windows; script intentionally tolerates chmod failures.
- **Study notes:** Supports environment setup consistency for tests depending on `XDG_RUNTIME_DIR` properties.

## FILE: `sources/base-system/dbus/test/monitor.c`
- **Purpose:** Integration tests for monitor-mode connections (`BecomeMonitor`) including policy effects, filtering, activation interactions.
- **Important symbols/config:** `Config` variants (wildcard/selective/forbidding/eavesdrop/etc.), large assertion macro set, filters (`monitor_filter`, recipient/systemd/activated filters), tests for invalid args, broadcast/unicast/method/policy-denied flows.
- **Dependencies:** GLib + libdbus + spawned test daemon with optional custom config files.
- **Integration role:** Core behavioral coverage for monitor semantics, message visibility, side effects (name loss, disconnection), and daemon policy interplay.
- **Risks:** Complex async ordering assumptions; some comments note odd/implementation-detail ordering.
- **Study notes:** One of the highest-value integration specs for bus-policy and monitor behavior contracts.

## FILE: `sources/base-system/dbus/test/relay.c`
- **Purpose:** Regression test for relaying messages unmodified between connections through an in-process mini-relay server.
- **Important symbols/config:** Two-stage server connections (`left_server_conn`, `right_server_conn`), `server_message_cb` forwarding, `test_relay`, stress `test_limit` with `MANY=8192`.
- **Dependencies:** GLib event loop utilities, libdbus server/client primitives.
- **Integration role:** Validates ordering/throughput and regression around dispatch/size-limit handling.
- **Risks:** Stress test timing sensitivity; partial bug reproduction attempt (`fd.o #34393`) noted as non-repro.
- **Study notes:** Clear model of message flow through proxy-like relay path.

## FILE: `sources/base-system/dbus/test/sd-activation.c`
- **Purpose:** Unit/integration tests for systemd activation path, optional AppArmor mediation, and transient service discovery.
- **Important symbols/config:** `Fixture` with caller/systemd/activated roles; tests `test_activation`, `test_uae`, `test_deny_send`, `test_deny_receive`, `test_transient_services`; `Config` with `FLAG_EARLY_TRANSIENT_SERVICE`.
- **Dependencies:** GLib, libdbus daemon test harness, optional AppArmor APIs, runtime temp dirs/service files.
- **Integration role:** Exercises activation request flow, policy denial points, `UpdateActivationEnvironment`, and transient `.service` reload behavior.
- **Risks:** Highly environment-dependent (AppArmor presence/features/root context/policy), race-sensitive sequencing.
- **Study notes:** Primary reference for dbus-daemon ↔ systemd activation protocol expectations in tests.

## FILE: `sources/base-system/dbus/test/shell-test.c`
- **Purpose:** TAP-emitting tests for shell command-line parsing/unquoting utilities.
- **Important symbols/config:** `test_command_line_internal()`, `_dbus_shell_parse_argv`, `_dbus_shell_unquote`, explicit success/failure cases.
- **Dependencies:** Internal dbus shell/list/string helpers.
- **Integration role:** Validates parser round-trip behavior for typical and malformed shell argument strings.
- **Risks:** Manual case set; shell grammar edge coverage is limited to curated examples.
- **Study notes:** Useful canonical examples of expected quoting/unquoting behavior.

## FILE: `sources/base-system/dbus/test/spawn-test.c`
- **Purpose:** Manual helper to test async spawn with babysitter.
- **Important symbols/config:** `_dbus_spawn_async_with_babysitter`, `setup_func` callback.
- **Dependencies:** Internal spawn/sysdeps APIs.
- **Integration role:** Quick executable for launch path debugging outside automated suite.
- **Risks:** Minimal validation; mostly reports launch failure text.
- **Study notes:** Demonstrates basic invocation contract for internal spawn helper.

## FILE: `sources/base-system/dbus/test/syntax.c`
- **Purpose:** Sanity checks for D-Bus syntax validators (path/interface/member/error/bus-name/signature/UTF-8).
- **Important symbols/config:** `Test` struct, valid/invalid corpus arrays, `test_syntax()` loop asserting error correctness.
- **Dependencies:** GLib test runner + public libdbus validation APIs.
- **Integration role:** Defines baseline acceptance/rejection sets and validates error objects are themselves valid.
- **Risks:** Corpus-based; does not fully exhaust grammar corners.
- **Study notes:** Fast entry point for expected validator behavior and canonical invalid examples.

## FILE: `sources/base-system/dbus/test/tap-test.sh.in`
- **Purpose:** Wrapper to present arbitrary command execution as one TAP test case.
- **Important symbols/config:** `@RUN@` substitution, `1..1`, exit-code mapping (`0` pass, `77` skip, else fail).
- **Dependencies:** POSIX shell + build-time template substitution.
- **Integration role:** Bridges non-TAP tools/scripts into TAP-driven harness.
- **Risks:** Coarse granularity (single case); hides sub-step detail except stderr.
- **Study notes:** Useful pattern for integrating legacy scripts into test harness.

## FILE: `sources/base-system/dbus/test/test-apparmor-activation.sh`
- **Purpose:** Root-only wrapper to load AppArmor profiles then run activation test binary.
- **Important symbols/config:** Preconditions on `id -u`, `DBUS_TEST_EXEC`, `DBUS_TEST_DATA`; `apparmor_parser --replace`.
- **Dependencies:** AppArmor userspace tooling and profile data file.
- **Integration role:** Environment preparation and skip logic for AppArmor-specific test execution.
- **Risks:** Privilege/tooling dependent; profile load failures convert to skip.
- **Study notes:** Encodes practical gating conditions for reproducible AppArmor test runs.

## FILE: `sources/base-system/dbus/test/test-dbus-daemon-fork.sh`
- **Purpose:** Scripted TAP test for `dbus-daemon --fork` behavior with normal/closed stdio variants.
- **Important symbols/config:** `--print-address`/`--print-pid`, session env vars, `dbus-send` health check, 3 subcases.
- **Dependencies:** dbus-daemon and dbus-send binaries, mktemp.
- **Integration role:** Verifies daemon starts, reports address/pid, and remains functional with stdin/stdout/stderr closure.
- **Risks:** Process cleanup/environment handling is critical; shell portability assumptions.
- **Study notes:** Good operational reference for daemon startup contract in scripted contexts.

## FILE: `sources/base-system/dbus/test/test-dbus-launch-eval.sh`
- **Purpose:** TAP test for `dbus-launch --sh-syntax` eval flow and bus usability.
- **Important symbols/config:** machine-id precheck via `dbus-uuidgen --get`, eval of launch output, env var assertions, `dbus-send` call.
- **Dependencies:** dbus-launch/daemon/send/uuidgen.
- **Integration role:** Confirms launch script output correctness and started bus functionality.
- **Risks:** Relies on shell `eval`; sensitive to machine-id availability and env cleanliness.
- **Study notes:** Canonical smoke test for launch/eval integration path.

## FILE: `sources/base-system/dbus/test/test-dbus-launch-x11.sh`
- **Purpose:** X11/autolaunch integration tests using `xvfb-run`, including `--exit-with-session`, `--exit-with-x11`, autolaunch idempotence, XDG runtime-dir bus pickup.
- **Important symbols/config:** helper funcs `start_xvfb`, `test_disconnection`, `test_autolaunch`, `test_xdg_runtime_dir`; validates `DBUS_SESSION_BUS_*` variables.
- **Dependencies:** `xvfb-run`, dbus-launch/daemon/monitor/send/uuidgen, writable tempdir.
- **Integration role:** Covers desktop-session-centric launch semantics and X11 property/autolaunch behavior.
- **Risks:** High flake potential due to process timing, Xvfb startup, environment assumptions.
- **Study notes:** Most detailed script-level spec for dbus-launch X11/autolaunch behavior.

## FILE: `sources/base-system/dbus/test/test-exit.c`
- **Purpose:** Tiny helper binary that exits with failure code.
- **Important symbols/config:** `main` returns `1`.
- **Dependencies:** None beyond toolchain.
- **Integration role:** Used by other tests to simulate failing subprocesses.
- **Risks:** None; intentionally trivial.
- **Study notes:** Utility fixture for spawn/error-path testing.

## FILE: `sources/base-system/dbus/test/test-names.c`
- **Purpose:** Manual-ish test program for requesting bus names and checking expected success.
- **Important symbols/config:** `TestName()`, requests names including dash/underscore variants.
- **Dependencies:** Session bus availability, internal loop/test connection setup from `test-utils.h`.
- **Integration role:** Validates practical bus-name acceptance behavior against real bus.
- **Risks:** Not integrated as modern GLib test case; exits on unexpected outcomes.
- **Study notes:** Historical/simple probe of name validation at runtime (beyond pure syntax checks).

