# Research: sources/base-system/iwd/autotests/testHT-VHT/connection_test.py

Source group: `group-003417-3ffabd67d09d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/iwd/autotests/testHT-VHT/connection_test.py`
- **Purpose**: End-to-end autotest validating iwd network selection/connection behavior across three AP capability tiers (VHT, HT, non-HT) while RSSI ordering changes.
- **Important symbols/configuration**:
  - `Test.do_connect(...)`: shared connect/verify/disconnect flow.
  - `device.get_ordered_network('testSSID', full_scan=True)`: forces active scan so RSSI ordering is refreshed.
  - Asserts `ordered_network.type == NetworkType.psk`.
  - `Hwsim` rules (`signal` values) drive simulated link quality and preference changes.
  - `PSKAgent("secret123")` matches hostapd passphrase.
- **Dependencies**:
  - Test harness modules: `iwd`, `hwsim`, `hostapd`, `testutil`.
  - External configs: `non-ht-vht.conf`, `ht.conf`, `vht.conf`.
  - iwd D-Bus state waiting (`wait_for_object_condition`).
- **Integration role**: Core logic file for this test directory; orchestrates radios/APs defined in `hw.conf` and validates that iwd prefers stronger BSS as RF conditions mutate.
- **Risks/fragility**:
  - Condition string uses `DeviceState.connected` but `DeviceState` is not explicitly imported here; relies on harness evaluation context.
  - Tight signal thresholds may be timing/environment sensitive.
  - Hardcoded SSID/passphrase and device index (`list_devices(1)[0]`) assume deterministic setup.
- **Study notes**:
  - This test checks *selection behavior* more than raw connectivity.
  - `full_scan=True` is critical; without it, RSSI-based reordering may not update.

### `sources/base-system/iwd/autotests/testHT-VHT/ht.conf`
- **Purpose**: Hostapd profile for HT-capable WPA2 AP.
- **Important symbols/configuration**:
  - `ssid=testSSID`, `wpa=2`, `wpa_pairwise=CCMP`, `wpa_passphrase=secret123`.
  - `ieee80211n=1` enables HT.
  - `hw_mode=a`, `channel=36` places AP in 5 GHz.
  - `beacon_int=10` for fast beaconing in tests.
- **Dependencies**: Consumed by `HostapdCLI(config='ht.conf')`.
- **Integration role**: Middle capability tier between VHT and legacy AP in preference transitions.
- **Risks**:
  - Duplicate `channel` (`2` then `36`); effective value depends on hostapd parsing (typically last wins), which can confuse maintenance.
- **Study notes**: Compare directly with `vht.conf` to isolate VHT-specific deltas (`ieee80211ac` etc.).

### `sources/base-system/iwd/autotests/testHT-VHT/hw.conf`
- **Purpose**: Testbed topology definition for hwsim/autotest framework.
- **Important symbols/configuration**:
  - `[SETUP] num_radios=4`, `reg_domain=US`, `hwsim_medium=yes`.
  - `[HOSTAPD]` maps radios to AP configs:
    - `rad0=non-ht-vht.conf`
    - `rad1=ht.conf`
    - `rad2=vht.conf`
- **Dependencies**: Parsed by autotest infrastructure before Python test execution.
- **Integration role**: Declares physical/simulated environment that `connection_test.py` expects (`rad0..rad2`).
- **Risks**:
  - `num_radios=4` while 3 AP configs are mapped; extra radio likely for STA, but mismatch can be misread.
- **Study notes**: This file explains why Python fetches `rad0/rad1/rad2` and still can obtain a client device.

### `sources/base-system/iwd/autotests/testHT-VHT/main.conf`
- **Purpose**: iwd runtime override for this test scenario.
- **Important symbols/configuration**:
  - `[Scan] DisableMacAddressRandomization=true`.
- **Dependencies**: Loaded by test iwd instance.
- **Integration role**: Stabilizes scanning identity/behavior for deterministic test results.
- **Risks**:
  - Reduces privacy behavior realism; intentionally test-focused.
- **Study notes**: Useful when diagnosing scan/result matching inconsistencies across runs.

### `sources/base-system/iwd/autotests/testHT-VHT/non-ht-vht.conf`
- **Purpose**: Legacy/non-HT WPA2 AP profile.
- **Important symbols/configuration**:
  - `hw_mode=g`, `channel=1` (2.4 GHz basic rates context).
  - Same security/SSID as other APs: `testSSID` + WPA2-CCMP + `secret123`.
  - `beacon_int=10`.
- **Dependencies**: Used by `HostapdCLI(config='non-ht-vht.conf')`.
- **Integration role**: Lowest capability fallback AP selected when stronger HT/VHT signals are degraded.
- **Risks**:
  - Same SSID across mixed bands/capabilities can hide capability-specific issues unless logs are inspected carefully.
- **Study notes**: Acts as control/baseline BSS in preference downgrade path.

### `sources/base-system/iwd/autotests/testHT-VHT/vht.conf`
- **Purpose**: VHT-capable WPA2 AP profile (highest capability tier in test).
- **Important symbols/configuration**:
  - `ieee80211n=1` + `ieee80211ac=1` enables HT/VHT stack.
  - `hw_mode=a`, `channel=36`, `country_code=US`.
  - `ieee80211d=1`, `ieee80211h=1` include regulatory/DFS-related signaling behavior.
  - Security aligned with other configs (`testSSID`, WPA2-CCMP, `secret123`).
- **Dependencies**: Used by `HostapdCLI(config='vht.conf')`; relies on US reg domain compatibility with `hw.conf`.
- **Integration role**: Initially strongest and preferred AP; later demoted via hwsim signal reduction to validate reselection behavior.
- **Risks**:
  - Regulatory settings (`d/h`, country) can affect channel availability in different environments/harness configs.
- **Study notes**: This is the “best candidate” baseline for first connect step before RSSI manipulations.

