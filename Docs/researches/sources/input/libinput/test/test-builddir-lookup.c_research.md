# Research: sources/input/libinput/test/test-builddir-lookup.c

Source group: `group-022675-82095a31e083`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/input/libinput/test/litest.c`
- **Purpose**
  - Core implementation of the `litest` test harness used by libinput tests: test registration, filtering, runner orchestration, temporary udev/quirks setup, virtual device lifecycle, event injection, and assertion/log helpers.
- **Important symbols/config**
  - Global run controls: `verbose`, `in_debugger`, `run_deviceless`, `use_system_rules_quirks`, `exit_first`, `filter_*`, `filter_params`.
  - Test construction: `_litest_add*`, `litest_add_tcase*`, `litest_parameters_*`, permutation engine (`_permutate`, `litest_parameters_permutations`).
  - Environment/udev/quirks: `litest_init_udev_rules`, `litest_setup_quirks`, `litest_install_*_quirks`, `litest_reload_udev_rules`.
  - Runner path: `litest_run()` → `litest_run_suite()`; includes tty disable/restore and optional systemd inhibit lock.
  - Device and event primitives: `litest_create*`, `litest_add_device*`, `litest_device_destroy`, `litest_event`, touch/tablet/pad/hover helpers, event wait/drain/assert helpers.
- **Dependencies**
  - External: `libinput`, `libevdev/uinput`, `libudev`, Linux input ioctls, optional `systemd sd-bus`, `valgrind`.
  - Internal: `litest-runner`, `litest-int.h`, `quirks.h`, `libinput-util.h`, utility alloc/string/list/time helpers.
- **Integration role**
  - Acts as the runtime backend for nearly all `test/*.c` suites using `litest.h` macros/APIs.
  - Bridges synthetic kernel input events to libinput event assertions in deterministic test flows.
  - Manages temporary system-side artifacts (udev rules, quirks dir) to force predictable device classification.
- **Risks**
  - Heavy global mutable state can couple tests and make parallel behavior sensitive.
  - Writes/removes files under `/run/udev/rules.d`; crash mid-run can leave stale rules.
  - TTY keyboard mode toggling (`KDSKBMODE`) is safety-critical; abnormal exits risk terminal state issues.
  - Parameter permutations can grow combinatorially and silently increase run time.
  - Several static counters/IDs (`tracking_id`, dispatch counter) are process-global, not per-test.
- **Study notes**
  - Read in this order: test registration/filtering → runner setup/teardown → device create/destroy → event synthesis helpers → assert/wait helpers.
  - Pay special attention to semi-MT emulation paths and `litest_with_event_frame` batching; many gesture/touch tests rely on this exact framing semantics.

## `sources/input/libinput/test/litest.h`
- **Purpose**
  - Public test harness header: macros and APIs for defining tests/devices, scheduling them, generating synthetic input, and asserting libinput behavior.
- **Important symbols/config**
  - Test declaration DSL: `START_TEST/END_TEST`, `TEST_DEVICE`, `TEST_COLLECTION`.
  - Registration macros: `litest_add*` wrappers around `_litest_add*`.
  - Assertions: `litest_assert_*` families (int/enum/ptr/str/double/event/logcapture).
  - Device taxonomy: large `enum litest_device_type` plus feature bitmask flags (`LITEST_TOUCHPAD`, `LITEST_TABLET`, etc.).
  - Runtime types: `litest_device`, `axis_replacement`, parameter/permutation structs, logcapture struct.
  - Config helpers: inline wrappers enabling tap/scroll/click/sendevents/gestures, all asserting `SUCCESS`.
- **Dependencies**
  - `libinput`, `libevdev`, internal runner/util headers, quirks interfaces.
- **Integration role**
  - Defines the API contract consumed by every `test-*.c` suite and implemented mostly in `litest.c`.
  - Encodes the “test language” used to map logical gestures/actions to low-level event streams.
- **Risks**
  - Macro-heavy design hides control flow and can obscure side effects in debugging.
  - Inline helpers assume operations must succeed; unsupported configs become hard failures.
  - Notable macro typo risk: `litest_add_parametrized_deviceless` maps to `_litest_add_parametrize_deviceless` (name mismatch vs declared `_litest_add_parametrized_deviceless`).
- **Study notes**
  - Treat this file as the interface spec; then map each API to `litest.c` implementation for behavior details.
  - Keep a quick reference of feature flags and device enum values when reading test collection registration blocks.

## `sources/input/libinput/test/symbols-leak-test`
- **Purpose**
  - Shell guard to detect exported-symbol drift: compares mapfile-exported `libinput_*` symbols with `LIBINPUT_EXPORT` declarations in source `.c` files.
- **Important symbols/config**
  - Inputs: `mapfile`, `srcdir`.
  - Core pipeline: two sorted symbol lists via `grep/sed/sort`, compared with `diff -u`.
- **Dependencies**
  - Bash, process substitution, `diff`, `grep`, `sed`, `sort`, readable mapfile and source tree.
- **Integration role**
  - Lightweight ABI hygiene check likely used in CI or release validation.
- **Risks**
  - Text parsing is formatting-sensitive (assumes nearby lines and simple signatures).
  - Only scans `"$srcdir"/*.c` (top-level only), so nested sources are ignored.
  - Does not validate symbol versions or non-`LIBINPUT_EXPORT` export paths.
- **Study notes**
  - If this test flakes after refactors, inspect source formatting around `LIBINPUT_EXPORT` before assuming ABI regression.

## `sources/input/libinput/test/test-builddir-lookup.c`
- **Purpose**
  - Small executable test for `builddir_lookup()` behavior in different run/build modes.
- **Important symbols/config**
  - Modes: `--builddir-is-null`, `--builddir-is-set`.
  - Compile-time gate: `#ifdef IS_DEBUG_BUILD` with `MESON_BUILD_ROOT` expectation.
- **Dependencies**
  - `builddir.h`, `libinput-util.h`, runtime `assert`.
- **Integration role**
  - Verifies build/install path detection assumptions that other test setup code depends on (notably quirks/rules source-vs-system selection).
- **Risks**
  - Strict `assert(argc == 2)` and hard `abort()` paths make it brittle to harness invocation mistakes.
  - Behavior differs by compile flags; failures may indicate packaging/build-mode mismatch, not logic bug.
- **Study notes**
  - Use this as a sanity anchor when diagnosing tests that unexpectedly use system rules instead of source-tree rules.

## `sources/input/libinput/test/test-device.c`
- **Purpose**
  - Comprehensive suite for libinput device behavior: send-events modes, disable/reenable semantics, capability classification, udev properties, quirks effects, device grouping, and edge-case device descriptors.
- **Important symbols/config**
  - `START_TEST` cases grouped under `TEST_COLLECTION(device)`.
  - Heavy use of `litest_*` helpers for synthetic input and assertions.
  - Parameterized/ranged tests via `litest_with_parameters`, `litest_add_parametrized_no_device`, `litest_add_ranged_no_device`.
  - Feature-gated registration (`required/excluded` masks) controls which devices each test runs against.
- **Dependencies**
  - `libinput`, `libudev`, `libevdev-uinput`, and full `litest` harness.
- **Integration role**
  - Acts as regression coverage for public device-level API contracts and internal state transitions (especially around `LIBINPUT_CONFIG_SEND_EVENTS_*` and quirk application).
  - Exercises both normal-device and no-device paths to validate context/device lifecycle behavior.
- **Risks**
  - Some tests encode assumptions about specific synthetic devices/quirks and may require updates when fixtures change.
  - `debug_messages[64]` is bounded and aborts on overflow in verbose quirk scenarios.
  - `device_group_leak` intentionally relies on valgrind-based leak checking rather than in-test assertions.
  - In `device_button_down_remove`, `have_down/have_up` are never updated, so the final equality check is effectively non-informative.
- **Study notes**
  - Read registration block first to understand coverage matrix, then inspect individual tests by theme:
    1. send-events mode behavior
    2. device descriptor validation/ignore paths
    3. quirk behavior and capability checks
    4. metadata APIs (`size`, `output`, `seat`, `group`)

