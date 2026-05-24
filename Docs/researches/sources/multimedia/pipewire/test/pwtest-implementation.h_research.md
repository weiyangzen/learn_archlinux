# Research: sources/multimedia/pipewire/test/pwtest-implementation.h

Source group: `group-025663-332e411a3110`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/pipewire/test/avb-bugs.md`
- **Purpose:** Catalogs 8 AVB stack bugs found via the new test harness, with fix intent and affected files/commits.
- **Important symbols/config:** `server_destroy_descriptors`, `msrp_notify`/`mvrp_notify`, `AVB_MRP_SEND_*`, ACMP message-type setters, AECP legacy pointer arithmetic, Milan lock handling, timeout units.
- **Dependencies:** Tied directly to AVB modules (`acmp`, `aecp-aem`, `mrp/msrp/mvrp`, descriptors, internal server memory layout).
- **Integration role:** Serves as defect rationale for `test-avb.c` scenarios and validates why certain regression tests exist.
- **Risks:** High protocol/correctness impact areas: wire-format encoding mismatches, response type errors causing controller timeouts, memory corruption, silent spec violations.
- **Study notes:** Use this as a map from observed failure mode -> targeted regression test case in AVB test suite.

### `sources/multimedia/pipewire/test/meson.build`
- **Purpose:** Defines test framework build (`pwtest` static lib) and registers test executables, including optional AVB and functional tests.
- **Important symbols/config:** `pwtest_sources`, `pwtest_deps`, `BUILD_ROOT`/`SOURCE_ROOT` defines, `build_avb_virtual`, `default_sm`, optional `valgrind` setup, program discovery (`openal-info`, `pactl`).
- **Dependencies:** `spa_dep`, `pipewire_dep`, module libs, `epoll_shim_dep`, optional system deps (`systemd`, dbus, journal).
- **Integration role:** Central test wiring layer; AVB tests are built by compiling production module sources directly into `test-avb`.
- **Risks:** Test matrix changes with build options can hide coverage; compilation of many module files into one test binary can mask link-time/config drifts.
- **Study notes:** `build_avb_virtual` gate is key for AVB coverage; functional tests depend on runtime tools present on host.

### `sources/multimedia/pipewire/test/pwtest-compat.c`
- **Purpose:** Compatibility shim for `sigabbrev_np()` when libc lacks it.
- **Important symbols/config:** `#ifndef HAVE_SIGABBREV_NP`, local `sigabbrev_np(int)`.
- **Dependencies:** `<signal.h>` constants for mapped signals.
- **Integration role:** Used by `pwtest.c` for readable signal output in logs.
- **Risks:** Partial signal coverage; unknown signals return `NULL`, so callers must tolerate null abbreviations.
- **Study notes:** Keep this tiny and conservative; behavior intentionally limited to common crash/termination signals.

### `sources/multimedia/pipewire/test/pwtest-implementation.h`
- **Purpose:** Internal assertion/failure API and helper macros backing public `pwtest.h`.
- **Important symbols/config:** `_pwtest_fail_*` functions; macros `pwtest_errno_check`, `pwtest_neg_errno_check`, typed comparison helpers.
- **Dependencies:** `math.h` (`trunc`, `fabs`), `SPA_NORETURN`, varargs, `pwtest_context/suite` internals.
- **Integration role:** Shared assertion backend for all tests; enforces consistent failure formatting and exit semantics.
- **Risks:** Integer comparison macro uses truncation checks; misuse with non-integer expressions can hard-fail unexpectedly.
- **Study notes:** Read this alongside `pwtest.h` to understand user-facing macro behavior and edge semantics.

### `sources/multimedia/pipewire/test/pwtest.c`
- **Purpose:** Full test runner implementation: suite discovery, forked/non-forked execution, env isolation, timeout/log capture, daemon lifecycle.
- **Important symbols/config:** `pwtest_context`, `pwtest_test`, `PWTEST_*` result handling, `start_test_forked`, `monitor_test_forked`, `start_pwdaemon`, `make_xdg_runtime_dir`, CLI options.
- **Dependencies:** POSIX process/signal/epoll/timerfd APIs, PipeWire/SPA utils, optional `pidfd_open`, valgrind detection.
- **Integration role:** Runtime engine behind every C test binary built with pwtest.
- **Risks:** Complex process/event orchestration; potential subtle bugs in cleanup ordering, signal safety, or env restoration can cascade across tests.
- **Study notes:** Critical paths are `run_test()` and `monitor_test_forked()`; understand cleanup PID list and per-test temp runtime dir safeguards.

### `sources/multimedia/pipewire/test/pwtest.h`
- **Purpose:** Public test framework API (macros, result enum, suite/test declaration model, utility helpers).
- **Important symbols/config:** `PWTEST`, `PWTEST_SUITE`, `pwtest_add`, `enum pwtest_arg`, comparison/assertion macros, `pwtest_spa_plugin_*`.
- **Dependencies:** SPA/PipeWire headers, `pwtest-implementation.h` internals.
- **Integration role:** Author-facing DSL for all tests in this directory.
- **Risks:** Macro-heavy API can hide control flow; `pwtest_add(..., NULL)` sentinel and variadic arg ordering must be exact.
- **Study notes:** Best starting point for writing tests; then inspect `pwtest.c` for lifecycle assumptions (`--no-fork`, env behavior, daemon flag).

### `sources/multimedia/pipewire/test/pytest.ini`
- **Purpose:** Configures Python pytest environment for PipeWire/BlueZ VM-based tests.
- **Important symbols/config:** `-p pytest_bluezenv`, marker `vm`, `vm_timeout=30`, log file/format.
- **Dependencies:** `pytest_bluezenv` plugin and VM-capable setup.
- **Integration role:** Parallel Python test path complementing C pwtest binaries.
- **Risks:** Missing plugin/environment silently blocks intended test subset.
- **Study notes:** This is operational config, not logic; validate plugin availability before expecting VM tests to run.

### `sources/multimedia/pipewire/test/test-array.c`
- **Purpose:** Validates `pw_array` ABI assumptions and behavior (add/remove/iterate/reset/clear).
- **Important symbols/config:** `array_test_abi`, `array_test`, `array_clear`.
- **Dependencies:** `pipewire/array.h`, pwtest assertions.
- **Integration role:** Core container regression coverage in `test-pw-utils`.
- **Risks:** ABI size test is arch-conditional and can skip on unknown targets.
- **Study notes:** Functional checks are straightforward; removal order tests capture pointer/index invariants.

### `sources/multimedia/pipewire/test/test-avb-utils.h`
- **Purpose:** AVB test harness helpers for creating loopback-backed servers and crafting protocol packets.
- **Important symbols/config:** `avb_test_server_new`, `avb_test_server_new_milan`, `avb_test_inject_packet`, packet builders for ADP/AECP.
- **Dependencies:** AVB internal/module headers, loopback transport, descriptor APIs.
- **Integration role:** Foundation abstraction that makes `test-avb.c` deterministic and network-free.
- **Risks:** Manual server bootstrap duplicates production init ordering; drift from real init paths can produce false confidence.
- **Study notes:** Key design choice: minimal descriptor injection instead of full descriptor init requiring `pw_core`.

### `sources/multimedia/pipewire/test/test-avb.c`
- **Purpose:** Large protocol regression/integration suite covering ADP, MRP/MSRP/MVRP/MMRP, ACMP, AECP/AEM, MAAP, descriptors, AVTP data path.
- **Important symbols/config:** `test_impl_new/free`, dozens of `PWTEST(...)` cases, loopback packet introspection, Milan vs legacy paths.
- **Dependencies:** AVB module internals compiled into test binary; `test-avb-utils.h`; PipeWire loop/context primitives.
- **Integration role:** Primary source-level AVB regression net, including tests tied to documented bug fixes.
- **Risks:** Many tests assert “no crash” rather than deep state invariants; can miss semantic regressions while retaining stability.
- **Study notes:** Organize reading by phase comments; map tests to `avb-bugs.md` defects for intent traceability.

### `sources/multimedia/pipewire/test/test-client.c`
- **Purpose:** ABI/layout sanity checks for `pw_impl_client_events`.
- **Important symbols/config:** `TEST_FUNC` offset check macro, `PW_VERSION_IMPL_CLIENT_EVENTS`.
- **Dependencies:** `pipewire/impl-client.h`.
- **Integration role:** Guards struct version/field layout expectations.
- **Risks:** ABI tests catch binary drift but not behavioral correctness.
- **Study notes:** Small but valuable for API stability verification.

### `sources/multimedia/pipewire/test/test-config.c`
- **Purpose:** Tests config loading behavior with absolute/relative paths and null name handling.
- **Important symbols/config:** `pw_conf_load_conf`, `config_load_abspath`, `config_load_nullname`.
- **Dependencies:** `pipewire/conf.h`, temp file helper.
- **Integration role:** Ensures config parser entrypoint handles path resolution and input validation.
- **Risks:** Disabled `#if 0` scenarios indicate untested path combinations.
- **Study notes:** Uses deliberate basename manipulation for relative-load path branch.

### `sources/multimedia/pipewire/test/test-context.c`
- **Purpose:** Tests context ABI, lifecycle callbacks, global iteration, properties update, and support interfaces.
- **Important symbols/config:** `context_abi`, `context_create`, `context_properties`, `context_support`, callback counters.
- **Dependencies:** PipeWire context/main-loop/global APIs; optional DBus support type.
- **Integration role:** Regression checks for central runtime object semantics.
- **Risks:** Global-count assumptions can become brittle if default globals change.
- **Study notes:** Callback fail-fast handlers are useful pattern for asserting “must not be called.”

### `sources/multimedia/pipewire/test/test-example.c`
- **Purpose:** Demonstration/teaching suite for pwtest features, including intentional failures/timeouts/signals/env/range/daemon args.
- **Important symbols/config:** broad macro usage, `PWTEST_ARG_*` examples.
- **Dependencies:** pwtest framework and PipeWire connection APIs for daemon example.
- **Integration role:** Compiled as example-only (not reliable pass suite); documents intended developer workflow.
- **Risks:** Many tests intentionally fail; should not be treated as CI quality gate.
- **Study notes:** Good onboarding reference for macro behavior and runner options (`--no-fork`, filters, iteration).

### `sources/multimedia/pipewire/test/test-functional.c`
- **Purpose:** Runs external functional tools (`openal-info`, `pactl`) under pwtest with daemon.
- **Important symbols/config:** compile-time `OPENAL_INFO_PATH`, `PACTL_PATH`, ASAN skip.
- **Dependencies:** Host-installed binaries and runtime daemon availability.
- **Integration role:** Smoke tests real-world client tool interoperability.
- **Risks:** Environment-dependent; may skip or fail due to host/toolchain, not PipeWire code.
- **Study notes:** Exit-status assertions are minimal but pragmatic for command-level health checks.

### `sources/multimedia/pipewire/test/test-lib.c`
- **Purpose:** Validates library/header version consistency and init/deinit reentrancy behavior.
- **Important symbols/config:** `pw_get_library_version`, `pw_get_headers_version`, `PW_MAJOR/MINOR/MICRO`.
- **Dependencies:** PipeWire core lib init APIs.
- **Integration role:** Quick sanity suite for build/runtime version coherence.
- **Risks:** Version check assumes synchronized build artifacts; packaging mismatches surface here.
- **Study notes:** Lightweight guard useful in distro/integration pipelines.

### `sources/multimedia/pipewire/test/test-logger.c`
- **Purpose:** Extensive logger behavior tests: truncation, ANSI suppression, level filtering, env parsing, topics, journald integration/chaining.
- **Important symbols/config:** `PIPEWIRE_DEBUG`, `PIPEWIRE_LOG`, SPA log levels/topics, journal helpers.
- **Dependencies:** SPA support logger plugins; optional systemd journal.
- **Integration role:** Verifies both file logger and journal backend semantics across config paths.
- **Risks:** Env-manipulating tests can be fragile if cleanup fails; journald-dependent tests may vary by environment.
- **Study notes:** `test_log_levels()` centralizes level semantics; invalid-env cases are strong parser regression coverage.

### `sources/multimedia/pipewire/test/test-loop.c`
- **Purpose:** Exercises loop/source lifecycle edge cases: recursive iterate, source destruction timing, managed source cancellation/thread stop behavior.
- **Important symbols/config:** eventfd helpers, recurse callbacks, loop hooks, `cancel_thread_while_dispatching`.
- **Dependencies:** PipeWire main/data loop APIs, SPA source/hook interfaces, Linux eventfd.
- **Integration role:** Stress/regression tests for event-loop robustness under reentrancy and teardown races.
- **Risks:** Concurrency/timing-sensitive behavior can be flaky across platforms/schedulers.
- **Study notes:** The cancellation test explicitly checks post-stop source state (`priv == NULL`, `rmask == 0`) as a key safety invariant.

### `sources/multimedia/pipewire/test/test-map.c`
- **Purpose:** Tests `pw_map` insert/remove/size/free-list behavior and `insert_at` edge cases.
- **Important symbols/config:** `pw_map_insert_new`, `pw_map_insert_at`, free-list reuse ordering expectations.
- **Dependencies:** `pipewire/map.h`.
- **Integration role:** Container correctness coverage for ID-indexed map utility.
- **Risks:** Some index-order assertions are explicitly implementation-defined and may need updates if internals change.
- **Study notes:** `map_insert_at_free` range-based combinatoric test targets tricky free-list states.

### `sources/multimedia/pipewire/test/test-mempool.c`
- **Purpose:** Regressions for mempool mapping offset reuse (`issue4884`) and overflow-safe map range init.
- **Important symbols/config:** `pw_mempool_map_id`, `pw_map_range_init`, page-size arithmetic and overflow scenarios.
- **Dependencies:** `pipewire/mem.h`, SPA buffer/memory definitions, `sysconf`.
- **Integration role:** Memory-safety boundary tests for mapping arithmetic and memfd-backed blocks.
- **Risks:** Arithmetic edge tests are correctness-critical; subtle type-width changes could reopen overflow paths.
- **Study notes:** Overflow cases are well-structured; good reference for secure bounds-check test design.

