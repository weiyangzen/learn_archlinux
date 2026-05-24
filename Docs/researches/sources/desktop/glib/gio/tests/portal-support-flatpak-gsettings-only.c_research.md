# Research: sources/desktop/glib/gio/tests/portal-support-flatpak-gsettings-only.c

Source group: `group-009799-4a31aaac4302`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/glib/gio/tests/pollable.c`
- **Purpose:** Validates `GPollableInputStream`/`GPollableOutputStream` behavior across pipes, PTYs, sockets, converter streams, regular files, and `/dev/null`.
- **Important symbols/config:** `test_streams()`, `poll_source_callback()`, `write_callback()`, `g_assert_pollable`/`g_assert_not_pollable` macros; UNIX-gated tests under `G_OS_UNIX`; platform branch for FreeBSD 14 `/dev/null`.
- **Dependencies:** GIO stream/pollable APIs, UNIX FD streams (`GUnixInputStream`, `GUnixOutputStream`), `openpty()`, socket listener/client async APIs.
- **Integration role:** Regression coverage for main-loop source ordering, nonblocking read/write semantics, and platform pollability detection logic.
- **Risks:** Busy-wait loop (`while (!...is_readable)`), platform-specific assumptions (`openpty`, `/dev/null`), potential timing sensitivity in async connect setup.
- **Study notes:** Source priorities are intentionally arranged to prove readiness transitions and prevent premature poll-source firing.

## `sources/desktop/glib/gio/tests/portal-support-env-var.c`
- **Purpose:** Confirms `GIO_USE_PORTALS=1` forces portal usage and marks network/dconf as available.
- **Important symbols/config:** `glib_should_use_portal()`, `glib_network_available_in_sandbox()`, `glib_has_dconf_access_in_sandbox()`, `g_setenv("GIO_USE_PORTALS","1")`.
- **Dependencies:** Internal `gportalsupport.h`.
- **Integration role:** Baseline env-var override test independent of sandbox metadata files.
- **Risks:** Assumes env var has highest precedence and no lingering process-global state.
- **Study notes:** Minimal single-case assertion fixture.

## `sources/desktop/glib/gio/tests/portal-support-flatpak-full.c`
- **Purpose:** Tests Flatpak metadata path where both network and dconf access exist.
- **Important symbols/config:** `create_fake_flatpak_info(... shared includes "network" ..., policy "talk")`; `G_TEST_OPTION_ISOLATE_DIRS`.
- **Dependencies:** `portal-support-utils.h`, internal portal support APIs.
- **Integration role:** Positive “full capability” Flatpak sandbox case.
- **Risks:** Depends on fake `.flatpak-info` parser matching production parsing behavior.
- **Study notes:** “talk” policy is the dconf-access signal in these tests.

## `sources/desktop/glib/gio/tests/portal-support-flatpak-gsettings-only.c`
- **Purpose:** Verifies Flatpak scenario with dconf access but no network sharing.
- **Important symbols/config:** fake `shared={"unsupported-stuff"}` and policy `"talk"`; expects portal true, network false, dconf true.
- **Dependencies:** Same utility and portal internals.
- **Integration role:** Capability matrix coverage for partial permissions.
- **Risks:** Semantic coupling to exact key interpretation in parser.
- **Study notes:** Confirms network detection is keyed specifically to `"network"` shared context.

## `sources/desktop/glib/gio/tests/portal-support-flatpak-network-only.c`
- **Purpose:** Verifies Flatpak scenario with network access but no dconf policy.
- **Important symbols/config:** fake `shared` contains `"network"`; dconf policy `"do-not-talk"`; expected portal true, network true, dconf false.
- **Dependencies:** Flatpak test helpers + portal internals.
- **Integration role:** Completes orthogonal network-only capability branch.
- **Risks:** Relies on strict policy string mapping.
- **Study notes:** Demonstrates portal usage decision is not identical to dconf availability.

## `sources/desktop/glib/gio/tests/portal-support-flatpak-none.c`
- **Purpose:** Tests Flatpak with no shared context and no dconf policy.
- **Important symbols/config:** `create_fake_flatpak_info(..., NULL, NULL)`; expects portal true, network false, dconf false.
- **Dependencies:** Flatpak helper utilities and portal internals.
- **Integration role:** “Flatpak detected but no extra capabilities” baseline.
- **Risks:** Flatpak detection itself may be broad; capability subchecks must remain separate.
- **Study notes:** Useful contrast against `portal-support-none.c`.

## `sources/desktop/glib/gio/tests/portal-support-none.c`
- **Purpose:** Asserts behavior outside sandbox/portal forcing.
- **Important symbols/config:** expects portal false, network true, dconf true.
- **Dependencies:** Internal portal support API.
- **Integration role:** Default-host baseline for portal decision logic.
- **Risks:** Can fail if test environment accidentally simulates a sandbox.
- **Study notes:** No isolated dirs option; environment cleanliness matters.

## `sources/desktop/glib/gio/tests/portal-support-snap-classic.c`
- **Purpose:** Validates classic Snap mode should not force portal usage and should preserve broad access.
- **Important symbols/config:** `SetupData`, `tests_setup/teardown`, `create_fake_snap_yaml(..., TRUE)`, optional fake `snapctl` with interfaces.
- **Dependencies:** Snap helper utilities, env var mutation (`PATH`, `SNAP`), internal portal support.
- **Integration role:** Ensures classic confinement bypasses strict sandbox behavior.
- **Risks:** Heavy reliance on process env manipulation; cleanup correctness is critical.
- **Study notes:** Three cases (`no-snapctl`, `none`, `all`) all expect same non-portal outcome in classic mode.

## `sources/desktop/glib/gio/tests/portal-support-snap.c`
- **Purpose:** Exhaustive Snap strict-confinement matrix for portal, network, and dconf availability, including dynamic updates.
- **Important symbols/config:** same `SetupData` lifecycle; `create_fake_snap_yaml(..., FALSE)`; `create_fake_snapctl()` with interface strings like `desktop|network-status|gsettings`.
- **Dependencies:** Snap helper utilities + portal internals.
- **Integration role:** Main regression suite for Snap capability inference and cache invalidation/dynamic recomputation.
- **Risks:** Assumes repeated `create_fake_snapctl()` calls are observed immediately; potential stale-caching regressions.
- **Study notes:** `updates-dynamically` is the strongest behavioral test here.

## `sources/desktop/glib/gio/tests/portal-support-utils.c`
- **Purpose:** Shared test helper implementation for fake Snap/Flatpak artifacts and recursive cleanup.
- **Important symbols/config:** `cleanup_snapfiles()`, `create_fake_snapctl()`, `create_fake_snap_yaml()`, `create_fake_flatpak_info*()`.
- **Dependencies:** GLib FS APIs (`g_file_set_contents`, `g_mkdir_with_parents`, `GKeyFile`, `g_dir_*`).
- **Integration role:** Test-fixture generation layer for portal/sandbox tests.
- **Risks:** Recursive deletion is broad; wrong path input could remove unexpected tree in tests.
- **Study notes:** `create_fake_snapctl()` emulates `snapctl is-connected` contract and exit codes.

## `sources/desktop/glib/gio/tests/portal-support-utils.h`
- **Purpose:** Declares portal/sandbox test utility functions.
- **Important symbols/config:** Function prototypes for Snap/Flatpak fake file creation and cleanup.
- **Dependencies:** `glib.h` and `GKeyFile` type exposure.
- **Integration role:** Shared interface used by multiple test binaries.
- **Risks:** API drift between `.h` and `.c` would break many tests.
- **Study notes:** Small but central to test reuse.

## `sources/desktop/glib/gio/tests/power-profile-monitor-dbus.py.in`
- **Purpose:** Python integration test for `GPowerProfileMonitorDBus` against mocked `power-profiles-daemon`.
- **Important symbols/config:** `dbusmock.DBusTestCase`, `spawn_server_template("upower_power_profiles_daemon")`, `assertEventually()`, signal handler on `notify::power-saver-enabled`.
- **Dependencies:** `dbus`, `dbusmock`, PyGObject (`GLib`, `Gio`), TAP runner.
- **Integration role:** Confirms DBus backend maps ActiveProfile changes to monitor property updates.
- **Risks:** External Python module availability; async timing sensitivity.
- **Study notes:** Explicitly skips when introspection/template requirements are missing.

## `sources/desktop/glib/gio/tests/power-profile-monitor-portal.py.in`
- **Purpose:** Tests portal-based power profile monitor backend (`GPowerProfileMonitorPortal`) with real `xdg-desktop-portal` process plus mocked power-profiles daemon.
- **Important symbols/config:** starts system+session bus; launches `@libexecdir@/xdg-desktop-portal`; sets `GIO_USE_PORTALS=1`; tests property changes and default initial value on new portal instance.
- **Dependencies:** Same Python stack as DBus test plus installed `xdg-desktop-portal`.
- **Integration role:** End-to-end portal path validation, including backend selection.
- **Risks:** Process lifecycle handling is partial (portal process not explicitly terminated in teardown), environment-dependent flakiness.
- **Study notes:** Includes a stronger “default value after backend init” assertion using `GObject.new()`.

## `sources/desktop/glib/gio/tests/power-profile-monitor.c`
- **Purpose:** Basic C test for monitor object creation plus optional `--watch` diagnostic mode.
- **Important symbols/config:** `test_dup_default()`, `do_watch_power_profile()`, `notify::power-saver-enabled` callback.
- **Dependencies:** `gio/gio.h`, main loop.
- **Integration role:** Smoke test for default backend availability and runtime notification wiring.
- **Risks:** `--watch` path runs indefinitely by design.
- **Study notes:** Useful manual monitor for backend behavior outside unit assertions.

## `sources/desktop/glib/gio/tests/proxy-test.c`
- **Purpose:** Comprehensive functional testbed for GIO proxy stack (resolver selection, proxy fallback, URI validation, sync/async parity, DNS behavior).
- **Important symbols/config:** custom `GTestProxyResolver`/`GTestAltProxyResolver`, custom `GProxyA`/`GProxyB`, local echo server + proxy servers, `last_proxies` capture, fake resolver (`GFakeResolver`).
- **Dependencies:** GIO extension-point registration, sockets/threads/tasks, `GSocketClient`, resolver APIs.
- **Integration role:** High-value regression suite for proxy resolution and connection routing semantics.
- **Risks:** Multi-threaded socket infrastructure can be timing-sensitive; global mutable state (`last_proxies`, `proxy_*`) requires strict teardown discipline.
- **Study notes:** Explicit coverage for invalid proxy URI entries and ordering (`invalid-then-simple`, `simple-then-invalid`).

## `sources/desktop/glib/gio/tests/proxy.c`
- **Purpose:** Command-line test utility for exercising proxy resolver/enumerator/socket-client behavior in multiple modes.
- **Important symbols/config:** mode flags (`-s`, `-c`, `-e`, `-inet`, `-unix`, `-proxyaddr`, `-netaddr`, `-neturi`, `-netsrv`, `-connect`), sync/async callbacks.
- **Dependencies:** GIO resolver/enumerator APIs, optional UNIX socket address support.
- **Integration role:** Developer-facing diagnostics/manual reproduction tool rather than strict unit test.
- **Risks:** Limited validation for malformed composite inputs; output-oriented behavior may hide subtle errors.
- **Study notes:** Good reference for how `GProxyAddressEnumerator` and `GSocketClient` expose resolved proxy chains.

## `sources/desktop/glib/gio/tests/readwrite.c`
- **Purpose:** Verifies `GFileIOStream` read/write/seek semantics for open/create/replace readwrite APIs.
- **Important symbols/config:** `verify_pos()`, `verify_iostream()`, tests for `g_file_open_readwrite`, `g_file_create_readwrite`, `g_file_replace_readwrite`.
- **Dependencies:** GIO file streams, `GSeekable`, temporary-file helpers.
- **Integration role:** Regression coverage for shared stream position across input/output sides and expected error codes.
- **Risks:** Uses fixed-size buffers and string assumptions; platform filesystem behavior could affect edge cases.
- **Study notes:** Checks backup file creation (`~`) for replace mode.

## `sources/desktop/glib/gio/tests/resolver-parsing.c`
- **Purpose:** Unit-tests internal DNS answer parsing into `GVariant` records, including malformed payload resilience.
- **Important symbols/config:** DNS byte-builder helpers, `assert_query_succeeds()`/`assert_query_fails()`, tests for MX/NS/SOA/SRV/TXT and header corruption.
- **Dependencies:** Internal resolver headers (`gthreadedresolver*.h`), `dn_comp()` (`HAVE_DN_COMP` gated), `g_resolver_records_from_res_query`.
- **Integration role:** Protects parser correctness and robustness against malformed DNS wire data.
- **Risks:** Internal API coupling; compile-time feature gating can reduce coverage on some platforms.
- **Study notes:** Invalid-domain builder deliberately creates compression-pointer loops to test parser hardening.

## `sources/desktop/glib/gio/tests/resolver.c`
- **Purpose:** CLI resolver exerciser supporting name/address/service and DNS record lookups, plus connectable enumeration stress.
- **Important symbols/config:** options `-s`, `-c`, `-t`, `--timeout`; sync/async lookup paths; `reload` signal emission per async request.
- **Dependencies:** `GResolver`, `GSocketConnectable`, `GMainLoop`, UNIX signal/pipe cancel bridge.
- **Integration role:** Manual/diagnostic load and behavior testing for resolver APIs and cancellation.
- **Risks:** Shared global state with threads; response printing interleaving handled by lock but still diagnostic-style.
- **Study notes:** `record_type_arg()` maps text RR types to `GResolverRecordType` with strict validation.

## `sources/desktop/glib/gio/tests/resourceplugin.c`
- **Purpose:** Minimal GIOModule plugin exporting `g_io_module_*` symbols for resource module tests.
- **Important symbols/config:** `g_io_module_load`, `g_io_module_unload`, `g_io_module_query`.
- **Dependencies:** GIOModule ABI.
- **Integration role:** Loadable module fixture for dynamic resource registration tests.
- **Risks:** No functionality beyond symbol presence; failures usually indicate toolchain/export issues.
- **Study notes:** Intentionally avoids `config.h` to test symbol visibility constraints directly.

## `sources/desktop/glib/gio/tests/resources.c`
- **Purpose:** Extensive test suite for `GResource`/`g_resources_*` behavior: load paths, registration lifecycle, URI handling, overlays, corruption handling, module-loaded resources.
- **Important symbols/config:** `test_resource()` core verifier; tests for corrupt/empty data, compression corruption, `G_RESOURCE_OVERLAYS`, constructor-based auto resources, plugin module resources, URI normalization.
- **Dependencies:** GIO resource APIs, generated test resources headers, optional module loading (`g_module_supported()`), constructors support macro.
- **Integration role:** Primary regression coverage for resource subsystem correctness and error behavior.
- **Risks:** Environment-dependent paths and subprocess overlay test; dynamic module behavior differs in static builds.
- **Study notes:** Includes boundary/slow-path checks (long paths, unaligned data, 64k-size resource).

## `sources/desktop/glib/gio/tests/sandbox.c`
- **Purpose:** Tests sandbox type detection (`unknown`, `snap`, `classic snap`, `flatpak`).
- **Important symbols/config:** `glib_get_sandbox_type()`, fake Snap YAML/Flatpak info creation, isolated dirs mode.
- **Dependencies:** `gsandbox.h` internals and portal-support utilities.
- **Integration role:** Validates sandbox classifier used by higher-level portal logic.
- **Risks:** Environment variable leakage (`SNAP`) would affect subsequent tests if teardown fails.
- **Study notes:** Classic Snap intentionally maps to `UNKNOWN`, matching portal-classic behavior tests.

## `sources/desktop/glib/gio/tests/send-data.c`
- **Purpose:** Interactive utility to connect to TCP host and send stdin lines, with async/cancel/timeout options.
- **Important symbols/config:** flags `--cancel`, `--async`, `--graceful-disconnect`, `--timeout`, `--verbose`; event logging via `GSocketClient::event`.
- **Dependencies:** `GSocketClient`, stream I/O, `GCancellable`, optional thread for delayed cancel.
- **Integration role:** Manual network behavior probe for connection lifecycle and cancellation.
- **Risks:** Async path still uses synchronous write loop (`FIXME if (async)`), so semantics are mixed.
- **Study notes:** Defaults to port `7777` in `connect_to_host`.

## `sources/desktop/glib/gio/tests/simple-async-result.c`
- **Purpose:** Tests deprecated `GSimpleAsyncResult` behavior and validity checks against source/tag combinations.
- **Important symbols/config:** `test_simple_async()`, `test_valid()`, callback capture globals, `ensure_destroyed()` weak-pointer lifecycle check.
- **Dependencies:** Deprecated GIO async API and `GTask` for negative-case validity.
- **Integration role:** Legacy compatibility safety net while newer async patterns use `GTask`.
- **Risks:** Deprecation may eventually remove API; test wrapped in deprecation-ignore macros.
- **Study notes:** Confirms `g_simple_async_result_complete_in_idle()` scheduling semantics.

## `sources/desktop/glib/gio/tests/simple-proxy.c`
- **Purpose:** Tests `GSimpleProxyResolver` URI parsing, per-scheme proxy mapping, SOCKS expansion, and ignore-host matching rules.
- **Important symbols/config:** `test_uris()`, `test_socks()`, `test_ignore()`; extensive `ignore_tests[]` matrix.
- **Dependencies:** `GProxyResolver`/`GSimpleProxyResolver` APIs.
- **Integration role:** Verifies static proxy resolver behavior independent of platform proxy backends.
- **Risks:** Error message assertions are string-exact and locale/wording sensitive.
- **Study notes:** SOCKS URI expands into ordered fallbacks: `socks5`, `socks4a`, `socks4`.

## `sources/desktop/glib/gio/tests/sleepy-stream.c`
- **Purpose:** Custom `GInputStream` fixture that emits random fragmented data to test `GDataInputStream` line reading sync and async.
- **Important symbols/config:** `SleepyStream` type with `read_fn`, random piece generators, `build_comparison()`, async callback chain with `read_line_finish`.
- **Dependencies:** GIO stream base classes, GLib random/test APIs.
- **Integration role:** Stresses newline handling across split boundaries and worker-thread fallback for async reads.
- **Risks:** Randomized generation can complicate reproducibility if failures occur.
- **Study notes:** Async works without custom async implementation, exercising base-class worker offloading.

## `sources/desktop/glib/gio/tests/slow-connect-preload.c`
- **Purpose:** LD-preload hook overriding `connect()` to inject latency for slow-connection tests.
- **Important symbols/config:** custom `connect()` calls `dlsym(RTLD_NEXT, "connect")` then `usleep(600ms)`.
- **Dependencies:** libc socket ABI, dynamic linker (`dlfcn`), preload test harness.
- **Integration role:** Deterministic timing perturbation for `GSocketClient` parallel-attempt/timeout behavior coverage.
- **Risks:** Global `connect()` interception can affect unrelated networking if loaded broadly.
- **Study notes:** Designed for `gsocketclient-slow.c` scenario (mentioned in file comment).

## `sources/desktop/glib/gio/tests/snap-app_appinfo-test.desktop.in`
- **Purpose:** Desktop entry fixture for Snap app-info launch tests.
- **Important symbols/config:** Snap-specific keys (`X-SnapInstanceName`, `X-SnapAppName`, `X-SnapCommonID`), `Exec=@installed_tests_dir@/snapinfo-test %U`.
- **Dependencies:** Build-time substitution for `@installed_tests_dir@`.
- **Integration role:** Input artifact for launched-desktop-file environment validation.
- **Risks:** Path substitution or metadata mismatch would break corresponding runtime assertions.
- **Study notes:** CC0 fixture data, minimal entry focused on launch metadata.

## `sources/desktop/glib/gio/tests/snapinfo-test.c`
- **Purpose:** Verifies launch-time environment and argv rewriting for Snap/document-portal integration.
- **Important symbols/config:** checks `GIO_LAUNCHED_DESKTOP_FILE`, `GIO_LAUNCHED_DESKTOP_FILE_PID`, `DOCUMENT_PORTAL_MOUNT_POINT`; asserts two expected document paths in argv.
- **Dependencies:** GLib test APIs, process env, `getpid()`.
- **Integration role:** End-to-end validation that app launch metadata and document-portal path mapping are propagated correctly.
- **Risks:** Strict argv/env expectations are environment-sensitive.
- **Study notes:** Requires exactly `argc == 3` (`argv[1]`, `argv[2]` match mounted document IDs).

## `sources/desktop/glib/gio/tests/socket-address.c`
- **Purpose:** Tests `GUnixSocketAddress` construction defaults/property interactions and stringification.
- **Important symbols/config:** `test_unix_socket_address_construct()`, `test_unix_socket_address_to_string()`, address types `PATH`, `ANONYMOUS`, `ABSTRACT`, `ABSTRACT_PADDED`.
- **Dependencies:** UNIX socket address API.
- **Integration role:** Guards ABI/property semantics and human-readable `GSocketConnectable` representation.
- **Risks:** Unicode/escaped-byte output assertions require stable encoding behavior.
- **Study notes:** Explicitly checks `abstract` boolean and `address-type` precedence interactions.

## `sources/desktop/glib/gio/tests/socket-common.c`
- **Purpose:** Shared helper code (included by client/server tests) for socket address formatting/parsing, readiness waiting, and cancellation thread.
- **Important symbols/config:** `socket_address_to_string()`, `socket_address_from_string()`, `ensure_socket_condition()`, `ensure_connection_condition()`, `cancel_thread()`.
- **Dependencies:** Depends on surrounding translation unit globals (`loop`, `non_blocking`, `cancel_timeout`), pollable streams, UNIX socket types when enabled.
- **Integration role:** Utility layer to keep socket testclient/testserver logic consistent.
- **Risks:** Hidden coupling to includer globals makes reuse fragile.
- **Study notes:** Readiness helpers create temporary sources and drive shared main loop only in non-blocking mode.

