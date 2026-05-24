# Research: sources/base-system/iwd/autotests/testWPA2/connection_test.py

Source group: `group-003447-13bf5c78f4e9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/iwd/autotests/testWPA2/connection_test.py`

**Purpose**
- Positive WPA2 connectivity regression test suite for iwd using one AP (`ssidWPA2`) and multiple RSN pairwise ciphers.

**Important symbols / config**
- `validate_connection_success(self, wd)`: shared flow for connect → verify connected interfaces → disconnect.
- `PSKAgent("secret123")`: injects passphrase used by iwd auth flow.
- `NetworkType.psk`: asserts discovered network security type.
- Hostapd cipher toggles in tests: `rsn_pairwise` set to `GCMP`, `GCMP-256`, `CCMP-256` (default `CCMP`).
- Wait conditions use string expressions, e.g. `'obj.state == DeviceState.connected'`.

**Dependencies**
- Internal test helpers: `iwd` module (`IWD`, `PSKAgent`, exceptions/types), `testutil`.
- AP control: `HostapdCLI` with `ssidWPA2.conf`.
- Python `unittest`.

**Integration role**
- Core “happy path” WPA2 interoperability check between iwd station and hostapd AP across cipher variants.
- Validates both control-plane state transitions and basic data-plane readiness (`test_iface_operstate`, `test_ifaces_connected`).

**Risks / gaps**
- Assumes exactly one device from `wd.list_devices(1)` and uses index `0` without extra guarding.
- String-based wait conditions are fragile to API/state name changes.
- No negative assertion for failed cipher negotiation; only success paths are exercised here.

**Study notes**
- Good reference for expected lifecycle: register PSK agent before connect, unregister after disconnect.
- `setUp` resets hostapd defaults per test, reducing cross-test contamination.

---

## `sources/base-system/iwd/autotests/testWPA2/failure_test.py`

**Purpose**
- Negative-path WPA2 tests: wrong password rejection and deauthentication during authentication.

**Important symbols / config**
- `test_incorrect_password`: expects `iwd.FailedEx` from `network_object.connect()` with `PSKAgent("InvalidPassword")`.
- `test_deauth_after_connection`: asynchronous connect (`wait=False`), waits for `"authenticating"`, then forces `hostapd.deauthenticate(device.address)`, expects `"disconnected"` event.
- Cleanup via `IWD.clear_storage()` in `tearDownClass`.

**Dependencies**
- `iwd` (`IWD`, `PSKAgent`, `NetworkType`, `FailedEx`), `HostapdCLI`, `unittest`.

**Integration role**
- Verifies iwd failure handling semantics:
  - auth failure propagates as expected exception,
  - disconnect events are emitted on AP-triggered deauth race window.

**Risks / gaps**
- First test creates `wd` locally but does not explicitly clear storage in-test; relies on class teardown.
- Event timing in deauth test may be flaky if `authenticating` window is brief.
- No explicit hostapd teardown object lifecycle in function scope.

**Study notes**
- Useful pattern for race-condition testing: `connect(wait=False)` + event synchronization + AP-side injection.

---

## `sources/base-system/iwd/autotests/testWPA2/hw.conf`

**Purpose**
- Testbed orchestration config for this WPA2 autotest group.

**Important symbols / config**
- `[SETUP]`
  - `num_radios=2`
  - `start_iwd=0` (test harness should not auto-start iwd)
- `[HOSTAPD]`
  - `rad0=ssidWPA2.conf` (bind AP config to radio 0)

**Dependencies**
- Consumed by external autotest harness (not shown here) that provisions radios/services.

**Integration role**
- Defines runtime environment assumptions used by Python tests (`IWD(True)` starts iwd explicitly; hostapd config preselected).

**Risks / gaps**
- Hard dependency on dual-radio-capable test environment.
- If harness semantics for `start_iwd` change, tests may fail due to service startup mismatch.

**Study notes**
- This file is the environment contract; Python tests implicitly rely on it for AP availability and startup behavior.

---

## `sources/base-system/iwd/autotests/testWPA2/password_test.py`

**Purpose**
- Input validation tests for WPA2 passphrase length/format handling.

**Important symbols / config**
- Builds `network = ordered_network.network_object` for `ssidWPA2`.
- Registers multiple `PSKAgent` values and expects `iwd.InvalidFormatEx` for:
  - `""` (0 chars)
  - `"a"*7`
  - `"a"*64`
  - `"a"*65536`
- Forces device to disconnected state before running checks.

**Dependencies**
- `iwd` (`IWD`, `PSKAgent`, `NetworkType`, `InvalidFormatEx`), `unittest`.

**Integration role**
- Guards API-level input validation contract for passphrase-based WPA2 connection initiation.

**Risks / gaps**
- Does not test valid boundary values (e.g., likely-valid 8 and 63-char passphrases) in this file.
- Assumes disconnect succeeds promptly before all subcases.
- Local `wd` object isn’t per-test torn down; relies on class-level storage cleanup.

**Study notes**
- Demonstrates repeated agent register/unregister pattern for parameterized credential validation without reconnecting between all cases.

---

## `sources/base-system/iwd/autotests/testWPA2/ssidWPA2.conf`

**Purpose**
- Hostapd AP configuration used by WPA2 tests.

**Important symbols / config**
- Radio/basic AP:
  - `hw_mode=g`
  - `channel=1`
  - `ssid=ssidWPA2`
- Security:
  - `wpa=2` (WPA2/RSN)
  - `wpa_pairwise=CCMP`
  - `wpa_passphrase=secret123`
  - `rsn_pairwise=CCMP` (runtime-overridden in some tests)

**Dependencies**
- Loaded by `HostapdCLI(config='ssidWPA2.conf')`.
- Expected by tests that search for SSID `ssidWPA2` and use passphrase `secret123`.

**Integration role**
- Baseline AP security profile for both success and failure test variants; dynamic cipher mutation in tests starts from this baseline.

**Risks / gaps**
- Fixed channel/mode may conflict in congested or constrained RF labs.
- Static credentials/SSID are simple and deterministic but may collide if test isolation is weak.

**Study notes**
- Keep this file aligned with hardcoded test literals (`ssidWPA2`, `secret123`) to avoid silent test drift.

