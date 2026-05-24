# Research: sources/base-system/networkmanager/src/core/platform/tests/test-cleanup.c

Source group: `group-003972-d1e873ecbe4d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/networkmanager/src/core/platform/tests/meson.build`
- **Purpose:** Builds platform test executables and registers them with Meson’s test runner; also builds a standalone `monitor` utility binary.
- **Important symbols/configuration:**
  - `test_fake_c_flags` / `test_linux_c_flags` set `-DSETUP=...` to choose fake vs Linux platform setup at compile time.
  - `test_units` centralizes test name, source, C flags, and timeout (some Linux tests use `900` seconds).
  - `test()` entries run via `test_script` with `test_args + [exe.full_path()]`.
- **Dependencies:** `libNetworkManagerTest_dep`, shared `test_c_flags`, `test_script`, `test_args`, `default_test_timeout`.
- **Integration role:** Entry point for compiling/running platform test matrix (same source compiled twice for fake/Linux variants).
- **Risks:** Per-test timeout tuning is manual; compile-time `SETUP` switching can hide behavior differences until runtime.

### `sources/base-system/networkmanager/src/core/platform/tests/monitor.c`
- **Purpose:** Diagnostic monitor for `NMPlatform` netlink state/events, with optional persistent loop and on-change state dumps.
- **Important symbols/configuration:**
  - CLI options: `--no-persist` (`-P`) and `--state-file` (`-S`).
  - `dump_obj_types[]` maps `NMPObjectType` to `ip -d ...` commands.
  - `_dump_state()` writes timestamp/PID, platform cache objects, and `ip` command outputs to file.
  - `_dump_state_platform_cb()` triggers full dump on platform change signals.
- **Dependencies:** GLib main loop/options/spawn APIs, `nm-linux-platform`, `nmp-object`, `nm-str-buf`, `nm-io-utils`, test logging init.
- **Integration role:** Developer-facing inspection tool alongside tests; validates/compares internal cache view with `iproute2` output.
- **Risks:** Synchronous `g_spawn_sync()` in signal path can be expensive during event storms; frequent full-file rewrites; assumes `ip` exists in PATH.

### `sources/base-system/networkmanager/src/core/platform/tests/test-address.c`
- **Purpose:** Validates IPv4/IPv6 address add/update/delete semantics and emitted platform signals.
- **Important symbols/configuration:**
  - Address constants (`IP4_ADDRESS`, `IP6_ADDRESS`, peer variants, prefix lengths).
  - `DEVICE_IFINDEX` and `EX` come from env wrapper globals.
  - Signal callbacks (`ip4_address_callback`, `ip6_address_callback`) enforce expected signal name/change type/filtering.
  - Tests cover: general add/update/remove, repeat operations, peer handling, and peer=`0` permutations.
- **Dependencies:** `test-common.h` helpers (`add_signal*`, `accept_signal(s)`, `nmtstp_ip*_address_add/del`, listing getters, lifetime assertions), NM platform APIs.
- **Integration role:** Core behavioral regression suite for address cache + signal correctness under fake/Linux setups.
- **Risks:** Timing/signal count variability handled via ranges (`accept_signals(..., min,max)`), which can mask subtle regressions; behavior depends on interface state and kernel quirks.

### `sources/base-system/networkmanager/src/core/platform/tests/test-cleanup.c`
- **Purpose:** Ensures deleting a link cleans associated addresses/routes from platform state.
- **Important symbols/configuration:**
  - Creates dummy link, sets `IFF_UP`, waits for IPv6 link-local auto-address.
  - Adds 1 IPv4 + 1 IPv6 address and 3 IPv4 + 3 IPv6 routes.
  - Asserts pre-delete counts, deletes interface, then asserts empty/absent route state.
- **Dependencies:** `test-common.h` link/address/route helpers, `NMTST_WAIT_ASSERT`, NM platform APIs.
- **Integration role:** Regression test for cascade cleanup semantics when interface disappears.
- **Risks:** Relies on kernel timing for IPv6 LL address appearance; route getters intentionally skip some kernel-protocol routes, so count logic is test-helper-dependent.

### `sources/base-system/networkmanager/src/core/platform/tests/test-common.c`
- **Purpose:** Shared test harness and utility layer for platform tests (signals, object assertions, link/address/route operations, namespace setup, root handling, and test `main`).
- **Important symbols/configuration:**
  - Global fixture state: `NMTSTP_ENV1_IFINDEXES`, `NMTSTP_ENV1_DEVICE_NAME`, `NMTSTP_ENV1_EX`.
  - Signal lifecycle utilities: `add_signal_full`, `_accept_signal(s)`, `_wait_signal`, `_free_signal`, `link_callback`.
  - Platform consistency validator: `nmtstp_check_platform_full()` compares event-driven cache vs fresh dump; includes normalization/known weak-id caveats.
  - Dual-path operation helpers: many `nmtstp_link_*`, `nmtstp_ip*_address_*`, `nmtstp_ip*_route_*` choose external `ip` commands or internal NM API.
  - Namespace/root bootstrap in `main()`: user namespace fallback, `unshare(CLONE_NEWNET|CLONE_NEWNS)`, read-only `/sys`.
  - Extra test utility: lightweight ACD defender wrapper (`n-acd` integration).
- **Dependencies:** Extensive Linux syscalls/headers, GLib, `libnm-platform`, `n-acd`, `iproute2` tooling via `system()`.
- **Integration role:** Foundational infrastructure used by most platform test sources; centralizes flaky-kernel workarounds and synchronization logic.
- **Risks:** High complexity and macro/assert-heavy control flow; randomized external/internal command selection can make failures hard to reproduce; Linux/root namespace assumptions limit portability.

### `sources/base-system/networkmanager/src/core/platform/tests/test-common.h`
- **Purpose:** Public test utility interface and macro layer for platform tests.
- **Important symbols/configuration:**
  - Logging macros with monotonic timestamped prefix.
  - `SignalData` plus convenience macros (`add_signal`, `accept_signal`, `free_signal`, etc.).
  - Assertions/helpers for routes, addresses, link waits, and platform consistency checks.
  - Environment wrapper macros (`nmtstp_env1_add_test_func*`) that provision dummy interfaces and set global test context.
  - Declares all link factory helpers (`nmtstp_link_*`) and namespace/ACD utilities.
- **Dependencies:** NM platform headers (`nm-platform.h`, `nm-linux-platform.h`, fake platform), Linux net headers, test core helpers.
- **Integration role:** Contract surface consumed by individual test files (`test-address.c`, `test-cleanup.c`, etc.).
- **Risks:** Heavy macro indirection can obscure runtime behavior and side effects; tight coupling to global state (`NMTSTP_ENV1_*`).

