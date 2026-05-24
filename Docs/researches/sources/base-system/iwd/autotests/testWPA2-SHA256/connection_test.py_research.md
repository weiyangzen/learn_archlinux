# Research: sources/base-system/iwd/autotests/testWPA2-SHA256/connection_test.py

Source group: `group-003448-7776acfb0d6b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/iwd/autotests/testWPA2-SHA256/connection_test.py`

**Purpose**
- End-to-end autotest verifying iwd can connect/disconnect to a WPA2-PSK network using `WPA-PSK-SHA256` key management with a known passphrase.

**Important symbols / configuration in code**
- `IWD()`: test harness entrypoint to control iwd and query devices/networks.
- `PSKAgent("secret123")`: supplies passphrase for PSK auth flow.
- `device.get_ordered_network('ssidCCMP')`: targets the AP defined in companion hostapd config.
- `ordered_network.type == NetworkType.psk`: asserts network classification before connect.
- Condition waits:
  - `'not obj.connected'` on network object before/after connect cycle.
  - `'obj.state == DeviceState.connected'` on device after connect request.
- `IWD.clear_storage()` in `tearDownClass`: clears persisted iwd state between runs.

**Dependencies**
- Python `unittest`, `sys`.
- Local util path injection: `sys.path.append('../util')`.
- iwd autotest helpers: `iwd`, `IWD`, `PSKAgent`, `NetworkType`.
- Runtime dependency on testbed radio/AP setup from `hw.conf` + `ssidCCMP.conf`.

**Integration role**
- Functional test in iwd autotest suite for WPA2-SHA256 interoperability and state transitions (connect + disconnect) against configured hostapd AP.

**Risks / fragility**
- `DeviceState` is referenced in a string but not explicitly imported in this file; correctness depends on how condition evaluation scope is implemented in test utilities.
- Assumes at least one client device is present (`devices[0]`) and target SSID is discoverable.
- Uses fixed credentials/SSID; tightly coupled to companion config files.

**Study notes**
- Useful minimal pattern for iwd connection tests: register agent → resolve network → wait/assert states → connect/disconnect → unregister agent.
- Teardown storage clearing implies previous credentials/state could otherwise affect determinism.

---

### FILE: `sources/base-system/iwd/autotests/testWPA2-SHA256/hw.conf`

**Purpose**
- Declares autotest hardware/emulation topology and hostapd mapping for this test case.

**Important symbols / configuration**
- `[SETUP] num_radios=2`: requires two radios in the test environment.
- `[HOSTAPD] rad0=ssidCCMP.conf`: binds AP instance on `rad0` to the provided hostapd config.

**Dependencies**
- Consumed by iwd autotest infrastructure (not by Python test directly).
- Depends on presence of `ssidCCMP.conf` in same test directory.

**Integration role**
- Provides environment contract so `connection_test.py` can discover/connect to `ssidCCMP`.

**Risks / fragility**
- Hard requirement of two radios may fail on underprovisioned CI/lab setups.
- Implicit mapping conventions (`rad0`) must match harness expectations.

**Study notes**
- This file is the bridge between generic Python logic and concrete RF/AP provisioning.

---

### FILE: `sources/base-system/iwd/autotests/testWPA2-SHA256/ssidCCMP.conf`

**Purpose**
- hostapd configuration for the AP used in WPA2-SHA256 connection testing.

**Important symbols / configuration**
- `ssid=ssidCCMP`: network identifier matched by test code.
- `wpa=2`: WPA2 mode.
- `wpa_pairwise=CCMP`: AES-CCMP data cipher.
- `wpa_passphrase=secret123`: passphrase expected by `PSKAgent`.
- `wpa_key_mgmt=WPA-PSK-SHA256`: key management variant under test.
- `hw_mode=g`, `channel=1`: 2.4GHz/AP channel setup.

**Dependencies**
- Loaded by hostapd via `hw.conf`.
- Credential and SSID must stay aligned with `connection_test.py`.

**Integration role**
- Defines the exact security profile being validated by the autotest (WPA2 PSK with SHA256 AKM).

**Risks / fragility**
- Fixed channel/2.4GHz can be sensitive to RF conflicts in shared labs.
- Any mismatch with test credentials/SSID causes false failures unrelated to iwd behavior.

**Study notes**
- Configuration isolates AKM dimension (`WPA-PSK-SHA256`) while keeping common WPA2+CCMP baseline, making it a focused compatibility test.

