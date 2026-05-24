# Research: sources/base-system/iwd/autotests/testBSSBlacklist/connection_test.py

Source group: `group-003389-130b5a9d2485`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/iwd/autotests/testBSSBlacklist/TestBlacklist.psk`
- **Purpose:** Provision PSK credentials for IWD autotest storage profile `TestBlacklist`.
- **Important symbols/configuration:** `[Security] Passphrase=secret123`.
- **Dependencies:** Consumed by `IWD.copy_to_storage("TestBlacklist.psk")` in test setup.
- **Integration role:** Ensures successful WPA2-PSK auth in positive paths and isolates blacklist behavior from credential errors.
- **Risks:** Plaintext secret in test artifact (acceptable for test data, but easy to mismatch with AP configs).
- **Study notes:** Must stay aligned with `wpa_passphrase` in all `ssid*.conf`.

### `sources/base-system/iwd/autotests/testBSSBlacklist/connection_test.py`
- **Purpose:** End-to-end behavioral tests for IWD BSS blacklist logic under simulated multi-AP conditions.
- **Important symbols/configuration:**
  - `Test` class with cases: `test_temp_blacklist`, `test_all_blacklisted`, `test_invalid_password`, `test_connection_success`, `test_blacklist_disabled`.
  - Setup hooks: `setUpClass` creates `Hwsim`, 3 hostapd instances, and 3 traffic/signal rules (`rule0..rule2`).
  - Per-test config switching in `setUp`: default vs blacklist-disabled `main.conf`.
  - Uses `PSKAgent`, `get_ordered_network(..., full_scan=True)`, and state waits via `wd.wait_for_object_condition`.
- **Dependencies:**
  - Internal test utilities: `iwd`, `hostapd`, `hwsim`.
  - Runtime configs/files: `TestBlacklist.psk`, `main.conf.default`, `main.conf.disabled`, `ssid1.conf..ssid3.conf`.
- **Integration role:** Validates IWD roaming/selection fallback, temporary blacklist timeout behavior, non-blacklisting on auth failure, and behavior when blacklist is disabled.
- **Risks:**
  - Timing sensitivity (`wait_for_object_condition`, elapsed-time waits) can cause flaky CI behavior.
  - Signal/ordering assumptions (`rule*.signal`) are central; changed semantics in hwsim could invalidate expectations.
  - Uses string-evaluated conditions referencing `DeviceState` without explicit import in this file; relies on test framework context.
- **Study notes:**
  - `ssid3` (`bss_hostapd[2]`) is intentionally strongest and capacity-limited (`max_num_sta=1`) to induce fallback.
  - `InitialTimeout=10` path is explicitly exercised by disconnect/reconnect after delay.
  - `test_invalid_password` confirms auth failures should not poison BSS blacklist state.

### `sources/base-system/iwd/autotests/testBSSBlacklist/hw.conf`
- **Purpose:** Testbed orchestration for radios and hostapd instances.
- **Important symbols/configuration:**
  - `[SETUP] num_radios=5`, `start_iwd=0`, `hwsim_medium=yes`.
  - `[HOSTAPD]` binds `rad0..rad2` to `ssid1.conf..ssid3.conf`.
- **Dependencies:** Consumed by autotest harness controlling hwsim + hostapd lifecycle.
- **Integration role:** Provides 3 AP radios plus extra radios for station devices.
- **Risks:** Mismatch between declared radios and environment capability can fail setup.
- **Study notes:** `start_iwd=0` implies tests start/control IWD explicitly via Python harness.

### `sources/base-system/iwd/autotests/testBSSBlacklist/main.conf.default`
- **Purpose:** Baseline IWD config for blacklist-enabled test scenarios.
- **Important symbols/configuration:**
  - `[Blacklist] InitialTimeout=10`.
  - `[Scan] DisableMacAddressRandomization=true`.
- **Dependencies:** Copied to IWD config dir as `main.conf` in most tests.
- **Integration role:** Enables temporary blacklist window and deterministic scan/association identity.
- **Risks:** Timeout-based assertions depend on this exact value; changing it breaks timing logic.
- **Study notes:** MAC randomization disablement reduces nondeterminism in hostapd STA checks.

### `sources/base-system/iwd/autotests/testBSSBlacklist/main.conf.disabled`
- **Purpose:** Variant config to disable blacklist behavior.
- **Important symbols/configuration:** `[Blacklist] InitialTimeout=0`.
- **Dependencies:** Used only in `test_blacklist_disabled` setup branch.
- **Integration role:** Negative-control case proving fallback without persisting blacklist state.
- **Risks:** If semantics of `0` change upstream, test intent no longer holds.
- **Study notes:** No scan override here; only blacklist knob is toggled.

### `sources/base-system/iwd/autotests/testBSSBlacklist/ssid1.conf`
- **Purpose:** hostapd AP profile #1 for shared SSID test mesh.
- **Important symbols/configuration:**
  - `ssid=TestBlacklist`, WPA2-PSK (`wpa=2`, `CCMP`, `wpa_passphrase=secret123`).
  - `channel=1`, `rrm_neighbor_report=1`, `beacon_int=10`.
- **Dependencies:** Loaded by `HostapdCLI(config='ssid1.conf')`.
- **Integration role:** Candidate BSS for initial selection/fallback paths.
- **Risks:** Any passphrase/cipher drift from test profile breaks auth-focused assumptions.
- **Study notes:** Neighbor report + short beacon interval likely speeds scan/roam behavior in tests.

### `sources/base-system/iwd/autotests/testBSSBlacklist/ssid2.conf`
- **Purpose:** hostapd AP profile #2 with same ESS credentials.
- **Important symbols/configuration:** Same security profile as `ssid1.conf`, `channel=2`.
- **Dependencies:** Loaded by `HostapdCLI(config='ssid2.conf')`.
- **Integration role:** Primary fallback BSS when another candidate is blacklisted/unavailable.
- **Risks:** Channel/environment interference in hwsim is low but channel choice affects ordering dynamics.
- **Study notes:** Distinct channel helps represent separate BSS instances while keeping same SSID.

### `sources/base-system/iwd/autotests/testBSSBlacklist/ssid3.conf`
- **Purpose:** hostapd AP profile #3 configured to saturate quickly.
- **Important symbols/configuration:**
  - Same WPA2-PSK settings as others.
  - `max_num_sta=1` (key for forced rejection after one client).
  - `channel=1`, `beacon_int=10`, `rrm_neighbor_report=1`.
- **Dependencies:** Loaded by `HostapdCLI(config='ssid3.conf')`.
- **Integration role:** Simulates “best signal but unavailable/full” BSS to trigger blacklist and fallback logic.
- **Risks:** If station-limit handling/events change in hostapd, related assertions may fail.
- **Study notes:** In Python setup, this AP is typically made strongest (`rule2.signal=-2000`) to ensure it is tried first.

