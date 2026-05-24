# Research: sources/base-system/dbus/test/bus/failed-helper-activation.c

Source group: `group-001438-f3adacdb5b79`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/dbus/test/bus/common.c`
- Purpose: shared embedded-test entry wrapper for bus tests; centralizes test harness flags and teardown behavior.
- Important symbols/configuration: `bus_test_main()`, `test_pre_hook()`, `test_post_hook()`, `DBUS_TEST_FLAGS_CHECK_MEMORY_LEAKS`, `DBUS_TEST_FLAGS_CHECK_FD_LEAKS`, `DBUS_TEST_FLAGS_REQUIRE_DATA`, `DBUS_TEST_SELINUX` env check.
- Dependencies: `bus/audit.h` (`bus_audit_shutdown()`), `bus/selinux.h` (`bus_selinux_shutdown()`), `test/test-utils.h` (`_dbus_test_main`, `_dbus_getenv`), compile gate `DBUS_ENABLE_EMBEDDED_TESTS`.
- Integration role: all small `test/bus/*.c` main stubs call `bus_test_main()`, so this file enforces common harness policy.
- Risks: teardown is conditionally SELinux-aware via env var, so env misconfiguration can hide SELinux cleanup behavior; hard-coded flags may over-constrain or under-cover specific tests.
- Study notes: inspect `_dbus_test_main` hook ordering and failure semantics to confirm shutdown runs on all paths.

## `sources/base-system/dbus/test/bus/common.h`
- Purpose: header exposing shared bus test entrypoint.
- Important symbols/configuration: declaration of `bus_test_main(...)`; compile-time guard `DBUS_ENABLE_EMBEDDED_TESTS`.
- Dependencies: `bus/test.h` for `DBusTestCase`, `test/test-utils.h` for test harness types/macros.
- Integration role: included by per-test executables to standardize launch and flags.
- Risks: none complex; correctness depends on `bus/test.h` ABI consistency.
- Study notes: verify all test mains that should use common flags include this header (vs directly calling `_dbus_test_main`).

## `sources/base-system/dbus/test/bus/dispatch-sha1.c`
- Purpose: single-test executable wrapper for `bus_dispatch_sha1_test`.
- Important symbols/configuration: static `DBusTestCase test = { "dispatch-sha1", bus_dispatch_sha1_test }`.
- Dependencies: `test/bus/common.h` and symbol `bus_dispatch_sha1_test` from `bus/test.h` implementation units.
- Integration role: registers one named TAP-style test through common harness.
- Risks: thin wrapper; failure risk is mostly missing/renamed test symbol.
- Study notes: inspect `bus_dispatch_sha1_test` for cryptographic/pathological message-routing edge cases.

## `sources/base-system/dbus/test/bus/failed-helper-activation.c`
- Purpose: single-test executable for negative activation-helper path.
- Important symbols/configuration: test name `"failed-helper-activation"`, function `bus_test_failed_helper_activation`.
- Dependencies: shared harness via `common.h`; test implementation elsewhere.
- Integration role: isolates helper-failure scenario into dedicated binary for targeted CI invocation.
- Risks: wrapper-level minimal; scenario quality depends on downstream fixture realism.
- Study notes: compare with `helper-activation.c` and `normal-activation.c` to map failure vs success matrix.

## `sources/base-system/dbus/test/bus/helper-activation.c`
- Purpose: single-test executable for helper activation success path.
- Important symbols/configuration: `"helper-activation"`, `bus_test_helper_activation`.
- Dependencies: `common.h`; underlying activation test implementation.
- Integration role: complements failure and normal activation tests in activation coverage.
- Risks: naming overlap with other activation tests can confuse test selection if harness filters by substring.
- Study notes: verify expected differences between “helper-activation” and “normal-activation” semantics.

## `sources/base-system/dbus/test/bus/launch-helper-for-tests.c`
- Purpose: builds a test-only embedded variant of real launch-helper code.
- Important symbols/configuration: `#define ACTIVATION_LAUNCHER_TEST` before including `bus/activation-helper.c` and `bus/activation-helper-bin.c`.
- Dependencies: direct inclusion of production `.c` files; preprocessor switches inside those files.
- Integration role: monkey-patches production helper behavior for testability without polluting real setuid helper build.
- Risks: including `.c` files is brittle (macro coupling, compile-order sensitivity, hidden symbol collisions); can diverge from real binary behavior if test macro paths differ significantly.
- Study notes: inspect macro-guarded branches in included source to understand exactly what behavior changes under test mode.

## `sources/base-system/dbus/test/bus/launch-helper-oom.c`
- Purpose: OOM robustness test executable for launch helper on Unix embedded-test builds.
- Important symbols/configuration: compile gates `DBUS_ENABLE_EMBEDDED_TESTS` + `DBUS_UNIX`; macros `ACTIVATION_LAUNCHER_TEST`, `ACTIVATION_LAUNCHER_DO_OOM`; functions `bus_activation_helper_oom_test`, `bus_activation_helper_test`; env var `TEST_LAUNCH_HELPER_CONFIG`.
- Dependencies: `bus/test.h`, `dbus/dbus-internals.h`, `dbus/dbus-test-tap.h`, `bus/activation-helper.h`, included `bus/activation-helper.c`, test utils (`_dbus_test_oom_handling`, `_dbus_test_fatal`, DBusString helpers).
- Integration role: stress-tests helper under injected allocation failures while requiring valid test data/config.
- Risks: relies on specific config file path under test data dir; false negatives possible if fixture path changes; test accepts `DBUS_ERROR_NO_MEMORY` as success condition, so non-deterministic allocation fault timing may mask other issues.
- Study notes: review `run_launch_helper()` contract and OOM injection mechanism granularity to judge coverage depth.

## `sources/base-system/dbus/test/bus/main.c`
- Purpose: multi-case bus test runner for several core embedded bus tests.
- Important symbols/configuration: `tests[]` includes `expire-list`, `config-parser`, `signals`, `activation-service-reload`, `unix-fds-passing`; terminator `{ NULL }`; `_DBUS_N_ELEMENTS(tests)`.
- Dependencies: `common.h` for harness and `DBusTestCase`; individual test functions from bus test implementation files.
- Integration role: aggregate executable likely used by default `make check` target for bus tests.
- Risks: includes sentinel `{ NULL }` while also passing `_DBUS_N_ELEMENTS`; behavior depends on harness interpretation of count vs null-terminated convention.
- Study notes: verify whether `_dbus_test_main` expects exact count and ignores sentinel, or sentinel is legacy redundancy.

## `sources/base-system/dbus/test/bus/normal-activation.c`
- Purpose: single-test executable for standard activation flow.
- Important symbols/configuration: `"normal-activation"`, `bus_test_normal_activation`.
- Dependencies: shared wrapper/harness via `common.h`.
- Integration role: baseline activation behavior test, separate from helper-specific flows.
- Risks: wrapper-level low risk; conceptual overlap with other activation tests could create unclear ownership of regressions.
- Study notes: map this test’s fixture/environment assumptions against helper activation tests to avoid duplicate coverage.

## `sources/base-system/dbus/test/bus/system.c`
- Purpose: Unix-only embedded system-bus test entry for trivial config parser case.
- Important symbols/configuration: compile gates `DBUS_ENABLE_EMBEDDED_TESTS` and `DBUS_UNIX`; test case `"config-parser-trivial"` with `bus_config_parser_trivial_test`; flags `CHECK_MEMORY_LEAKS` + `REQUIRE_DATA`.
- Dependencies: `bus/test.h`, `dbus/dbus-test-tap.h`, `test/test-utils.h`.
- Integration role: focused system-mode test binary that bypasses `common.c` and calls `_dbus_test_main` directly.
- Risks: does not use `common.c` post-hook cleanup (audit/SELinux), so behavior differs from other bus tests; may miss FD leak checks used elsewhere.
- Study notes: confirm intentional divergence in flags/hooks versus `bus_test_main()` and document rationale in test docs/build files.

