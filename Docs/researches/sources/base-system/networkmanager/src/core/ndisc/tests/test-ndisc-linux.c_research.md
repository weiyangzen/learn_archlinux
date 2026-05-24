# Research: sources/base-system/networkmanager/src/core/ndisc/tests/test-ndisc-linux.c

Source group: `group-003970-648e12f56fee`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/networkmanager/src/core/ndisc/tests/meson.build`

**Purpose**
- Defines Neighbor Discovery (NDisc) test binaries for this test directory.
- Builds `test-ndisc-fake` and `test-ndisc-linux` against NetworkManager’s test dependency set.

**Important symbols/config**
- `test_unit = 'test-ndisc-fake'`: used for executable name and source filename.
- `test = 'test-ndisc-linux'`: second executable target name.
- `dependencies: libNetworkManagerTest_dep`: links test helpers/core test libs.
- `c_args: test_c_flags`: shared compiler flags for tests.
- `test('ndisc/' + test_unit, test_script, args: test_args + [exe.full_path()], timeout: default_test_timeout)`: registers `test-ndisc-fake` in Meson test runner with wrapper script and timeout.

**Dependencies**
- Meson variables from parent scope: `libNetworkManagerTest_dep`, `test_script`, `test_args`, `default_test_timeout`, `test_c_flags`.

**Integration role**
- Connects C test sources to CI/local `meson test` execution for NDisc coverage.

**Risks**
- In this provided snippet, `test-ndisc-linux` is built but not shown as registered via `test(...)`; if this is complete, it may not run automatically.
- Reuse of variable name `test` can reduce readability in Meson files.

**Study notes**
- Verify full file to confirm whether `test-ndisc-linux` is intentionally manual-only or registered elsewhere.
- Track whether root-required tests are excluded from default CI.

---

## `sources/base-system/networkmanager/src/core/ndisc/tests/test-ndisc-fake.c`

**Purpose**
- Unit/integration-style behavioral tests for fake NDisc engine (`NMFakeNDisc`) using synthetic Router Advertisements (RAs).
- Validates config aggregation, expiry behavior, ordering by preference, and RS loop stability.

**Important symbols/config**
- `ndisc_new()`: creates fake NDisc bound to `NML3Cfg`, sets fixed IID (`...:1`) for deterministic SLAAC address assertions.
- Assertion helpers: `match_gateway`, `match_address`, `match_route`, `match_dns_server`, `match_dns_domain`.
- `TestData`: shared state across async callbacks (`counter`, `rs_counter`, timestamps, loop).
- Signal-driven checks:
  - `NM_NDISC_CONFIG_RECEIVED`: validates changed bitmask and resulting `NMNDiscData`.
  - `NM_FAKE_NDISC_RS_SENT`: verifies router solicitation behavior.
- Key tests:
  - `test_simple`: one RA, full config materialization.
  - `test_everything`: old RA data expiry + replacement data insertion.
  - `test_preference_order`: ordering behavior when multiple routers/prefixes exist.
  - `test_preference_changed`: router preference transitions without duplicate gateway entries.
  - `test_dns_solicit_loop`: regression guard against repeated solicit loops when DNS info disappears.
- `nmtst_test_quick()` gate skips long-running case unless slow mode enabled.

**Dependencies**
- Core NDisc APIs: `nm-ndisc.h`, fake implementation `nm-fake-ndisc.h`.
- Netns/L3 config: `nm-netns.h`.
- Fake platform + test utilities: `nm-fake-platform.h`, `platform/tests/test-common.h`.
- GLib main loop and signal system.

**Integration role**
- Acts as deterministic regression suite for RA parsing/merge logic before real-kernel path.
- Protects behavior around lifetimes, changed-bit propagation, and preference ordering that higher layers depend on.

**Risks**
- Time-based assertions (`now_msec + ...`, loop timeouts) can be flaky under load.
- One branch explicitly tolerates variance in callback count (`2` vs `3`) in `test_dns_solicit_loop`, indicating known nondeterminism.
- Heavy reliance on exact callback ordering/counter increments; subtle scheduler differences may affect results.

**Study notes**
- Focus on `NMNDiscConfigMap` semantics and when each bit should flip.
- Trace how fake RA entries map into `NMNDiscData` arrays and sort order.
- Compare this fake-path behavior against linux-path expectations in `test-ndisc-linux.c`.

---

## `sources/base-system/networkmanager/src/core/ndisc/tests/test-ndisc-linux.c`

**Purpose**
- Minimal runtime test harness for real Linux NDisc implementation (`nm_lndp_ndisc_new`) on a specified interface.
- Exercises startup path with live platform/sysctl-derived solicitation parameters.

**Important symbols/config**
- Requires root (`getuid() != 0` exits).
- Requires CLI interface name (`argv[1]`), resolves `ifindex` via platform API.
- Reads kernel/sysctl NDisc knobs with `nm_ndisc_get_sysctl(...)`:
  - `max_addresses`
  - `router_solicitations`
  - `router_solicitation_interval`
  - `ra_timeout`
- Builds `NMNDiscConfig` with stable UUID mode, EUI64 generation mode, host node type, IPv6 privacy preference.
- Sets IID low byte to `1`, starts NDisc, then runs `g_main_loop_run()` indefinitely.

**Dependencies**
- Real platform stack: `nm-linux-platform.h`.
- Real NDisc backend: `nm-lndp-ndisc.h`.
- L3 config/netns: `nm-l3cfg.h`, `nm-netns.h`.
- Core test init/logging via `nm-test-utils-core.h`.

**Integration role**
- Serves as manual/live-environment validation for kernel-backed NDisc operation, complementing fake deterministic tests.

**Risks**
- Not self-terminating: requires external interruption; unsuitable as-is for unattended CI unless wrapped.
- Root and real-interface requirement limits portability.
- Error-path bug risk: `error` is declared but never populated; on `!ndisc`, printing `error->message` may dereference NULL.

**Study notes**
- Confirm intended invocation path (likely manual smoke test).
- Inspect `nm_lndp_ndisc_new` signature/callers to verify whether `GError**` was removed and this test lagged.
- If CI use is desired, add bounded runtime/exit criteria and safer error handling.

