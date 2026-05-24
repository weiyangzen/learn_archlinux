# Research: sources/base-system/iwd/autotests/testWPA/connection_test.py

Source group: `group-003446-8f602a4bec1c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/iwd/autotests/testWPA/connection_test.py`

- **Purpose**: End-to-end autotest for IWD WPA-PSK connection flow against a TKIP AP (`ssidTKIP`), including connect, interface-state checks, and disconnect cleanup.
- **Important symbols/config**:
  - `IWD()` test controller object.
  - `PSKAgent("secret123")` supplies passphrase non-interactively.
  - `device.get_ordered_network('ssidTKIP')` selects target SSID.
  - Assertions/waits:
    - `ordered_network.type == NetworkType.psk`
    - network initially disconnected (`not obj.connected`)
    - device reaches connected state (`obj.state == DeviceState.connected`)
  - `tearDownClass`: `IWD.clear_storage()` to reset persistent state after suite.
- **Dependencies**:
  - Python: `unittest`, `sys`.
  - Local test utilities: `../util/iwd`, `testutil`.
  - Runtime environment likely expects D-Bus/IWD daemon plus AP from sibling config files.
- **Integration role**: Core behavioral check in `testWPA` scenario; ties control-plane APIs (`connect`, agent registration) to data-plane validation (`test_iface_operstate`, `test_ifaces_connected`).
- **Risks / fragility**:
  - Uses timed waits and dynamic condition strings; susceptible to race/timing failures.
  - `DeviceState` is referenced as a string symbol but not explicitly imported here; correctness depends on `wait_for_object_condition` evaluation context.
  - Hardcoded device selection `devices[0]` and single-network assumption can be brittle in multi-radio/noisy environments.
- **Study notes**:
  - Compare with other IWD autotests to understand `wait_for_object_condition` expression scope.
  - Inspect `testutil.test_iface_operstate()` and `testutil.test_ifaces_connected()` for exact network-state guarantees.
  - Cleanup strategy is mixed (explicit disconnect + class-level storage clear), indicating state leakage is a known concern.

---

### `sources/base-system/iwd/autotests/testWPA/hw.conf`

- **Purpose**: Testbed topology declaration for the `testWPA` suite.
- **Important symbols/config**:
  - `[SETUP] num_radios=2`: requires two radio interfaces in harness.
  - `[HOSTAPD] rad0=ssidTKIP.conf`: binds AP config file to radio 0.
- **Dependencies**:
  - Parsed by IWD autotest harness.
  - Requires `hostapd` and available radio mapping compatible with harness naming (`rad0`).
- **Integration role**: Bridges generic test code to concrete hardware/emulation setup; without this mapping, `connection_test.py` cannot discover/associate to `ssidTKIP`.
- **Risks / fragility**:
  - Hard requirement on two radios may fail on constrained CI/VM setups.
  - Implicit assumptions about `rad0` availability/order can cause nondeterministic failures.
- **Study notes**:
  - Verify how harness allocates radios and whether fallback/virtual radios are supported.
  - Confirm if `num_radios=2` is strictly needed for this specific WPA case or inherited from shared template.

---

### `sources/base-system/iwd/autotests/testWPA/ssidTKIP.conf`

- **Purpose**: `hostapd` AP profile defining the legacy WPA/TKIP network used by the test.
- **Important symbols/config**:
  - `hw_mode=g`, `channel=1`, `ssid=ssidTKIP`
  - `wpa=1` (WPA, not WPA2/RSN)
  - `wpa_pairwise=TKIP`
  - `wpa_passphrase=secret123` (must match test PSK agent)
- **Dependencies**:
  - Consumed by `hostapd` via `hw.conf`.
  - Coupled to `connection_test.py` (`ssidTKIP`, passphrase).
- **Integration role**: Defines the security mode under test; enables validation that IWD can connect to WPA-PSK with TKIP.
- **Risks / fragility**:
  - TKIP/WPA1 is legacy and may be disabled by modern drivers/regulatory defaults.
  - Channel 1 in 2.4 GHz may face interference, impacting stability.
  - Secret is plaintext (acceptable for test fixture, not production practice).
- **Study notes**:
  - Useful baseline for legacy compatibility testing; compare with WPA2/WPA3 fixtures to map capability coverage.
  - If failures occur, first check hostapd/driver support for WPA1+TKIP on the target platform.

