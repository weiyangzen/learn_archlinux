# Research: sources/base-system/iwd/autotests/testRoamRetry/fast_retry_test.py

Source group: `group-003437-dccea7bd1af5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/iwd/autotests/testRoamRetry/fast_retry_test.py`
- **Purpose**: Verifies iwd performs a *fast* roam retry when signal pattern is `LOW -> failed roam/no candidate -> HIGH on same BSS -> LOW` (instead of waiting normal retry interval).
- **Important symbols/configuration**:
  - `Test.test_fast_retry()`: main scenario.
  - `Hwsim`, `hwsim.rules.create()`, `rule.signal`: synthetic RSSI shaping per radio/BSS.
  - `HostapdCLI(config='ssid1.conf'/'ssid2.conf')` and `HostapdCLI.group_neighbors(...)`: two APs with neighbor reports.
  - `IWD`, `PSKAgent("secret123")`, `NetworkType.psk`: connect and authenticate.
  - State/event checks: `wait_for_object_condition`, `wait_for_object_change`, `device.wait_for_event('no-roam-candidates')`, `AP-STA-CONNECTED`.
- **Dependencies**:
  - Local autotest utilities: `../util/iwd`, `testutil`, `hostapd`, `hwsim`.
  - AP configs: `ssid1.conf`, `ssid2.conf`; global test config likely from `main.conf`/`hw.conf`.
- **Integration role**: Regression test for roam retry policy logic under controlled RF transitions and failure-to-retry behavior.
- **Risks / fragility**:
  - Timing sensitivity (`wait(1)`, `wait(5)`) can cause flakes in slow CI.
  - Heavy reliance on event ordering (`roaming` -> `connected`) and hwsim determinism.
  - Comment references “default 60s” while suite includes `RoamRetryInterval=5`; potential stale documentation context.
- **Study notes**:
  - Key assertion is not just successful roam, but *state-path continuity* (no intermediate disconnect lifecycle).
  - `testutil` checks (`operstate`, iface connectivity) validate link health after failed roam attempt.

### `sources/base-system/iwd/autotests/testRoamRetry/hw.conf`
- **Purpose**: Testbed topology for the roam-retry suite.
- **Important symbols/configuration**:
  - `[SETUP] num_radios=3`, `hwsim_medium=yes`.
  - `[HOSTAPD] rad0=ssid1.conf`, `rad1=ssid2.conf`.
- **Dependencies**:
  - Hostapd per-radio configs (`ssid1.conf`, `ssid2.conf`).
  - hwsim-enabled harness that consumes this file.
- **Integration role**: Binds virtual radios to AP configs and enables simulated medium behavior needed for RSSI/rule-driven roaming tests.
- **Risks**:
  - If harness expects different radio naming/count, tests fail early.
  - Third radio is provisioned but unused directly in shown tests; may hide assumptions in shared harness.
- **Study notes**:
  - `hwsim_medium=yes` is critical for per-link signal manipulation to influence roam decisions.

### `sources/base-system/iwd/autotests/testRoamRetry/main.conf`
- **Purpose**: Overrides iwd runtime behavior for this test suite.
- **Important symbols/configuration**:
  - `[General] RoamRetryInterval=5`.
- **Dependencies**:
  - iwd config loader in autotest environment.
- **Integration role**: Shortens retry interval to make retry/non-retry behavior observable quickly in CI-scale time windows.
- **Risks**:
  - Mismatch with comments in tests mentioning 60s default can mislead maintainers.
- **Study notes**:
  - This setting is central to distinguishing “periodic retry still active” vs “retry canceled after successful roam”.

### `sources/base-system/iwd/autotests/testRoamRetry/ssid1.conf`
- **Purpose**: Hostapd config for AP/BSS #1 in roaming scenario.
- **Important symbols/configuration**:
  - `ssid=TestRoamRetry`, WPA2-PSK (`wpa=2`, `wpa_pairwise=CCMP`, `wpa_passphrase=secret123`).
  - `channel=1`, `hw_mode=g`.
  - `rrm_neighbor_report=1` enables neighbor-report-based roaming support.
  - `beacon_int=10` (high-frequency beacons).
- **Dependencies**:
  - Consumed by `HostapdCLI(config='ssid1.conf')`.
- **Integration role**: One side of two-BSS same-SSID roam domain.
- **Risks**:
  - Very low beacon interval can affect timing assumptions if environment is overloaded.
- **Study notes**:
  - Security/SSID settings intentionally mirror `ssid2.conf` to allow seamless roam.

### `sources/base-system/iwd/autotests/testRoamRetry/ssid2.conf`
- **Purpose**: Hostapd config for AP/BSS #2 roaming target.
- **Important symbols/configuration**:
  - Same SSID/PSK/security as `ssid1.conf`; `channel=2` differentiates BSS environment.
  - `rrm_neighbor_report=1`, `beacon_int=10`.
- **Dependencies**:
  - Consumed by `HostapdCLI(config='ssid2.conf')`.
- **Integration role**: Candidate roam destination; enables validating retry transitions between APs.
- **Risks**:
  - If channel assignment or neighbor grouping fails, roam candidate discovery may degrade.
- **Study notes**:
  - Symmetric config with different channel keeps roam cause tied to signal/rules, not auth mismatch.

### `sources/base-system/iwd/autotests/testRoamRetry/stop_retry_test.py`
- **Purpose**: Verifies iwd *stops periodic roam retry* after a successful roam to a new BSS (`LOW -> roam -> new BSS -> HIGH`).
- **Important symbols/configuration**:
  - `Test.test_stop_retry()`: scenario setup and assertions.
  - Same core actors as fast test: `Hwsim`, `HostapdCLI`, `IWD`, `PSKAgent`, `NetworkType.psk`.
  - Critical negative assertion:
    - `assertRaises(TimeoutError, wd.wait_for_object_condition, ..., 'obj.state == DeviceState.roaming', max_wait=10)`
    - Ensures no new roaming state appears in observation window.
- **Dependencies**:
  - Same util/harness stack and AP configs as companion test.
- **Integration role**: Complements `fast_retry_test.py` by validating the opposite branch: retry loop cancellation after successful transition.
- **Risks / fragility**:
  - Timeout-based negative assertion is inherently flake-prone under noisy scheduling.
  - Inline comment again references 60s default, but suite-level `main.conf` sets 5; comment likely stale.
- **Study notes**:
  - This test encodes policy boundary: failed roam may trigger retry logic, successful roam should clear retry pressure.

