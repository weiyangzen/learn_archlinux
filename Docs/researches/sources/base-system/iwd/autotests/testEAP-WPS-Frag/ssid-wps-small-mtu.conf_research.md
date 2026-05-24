# Research: sources/base-system/iwd/autotests/testEAP-WPS-Frag/ssid-wps-small-mtu.conf

Source group: `group-003405-fe6023e82478`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/iwd/autotests/testEAP-WPS-Frag/hw.conf`

**Purpose**
- Testbed hardware topology/config selector for this autotest scenario.

**Important symbols / configuration**
- `[SETUP] num_radios=2`: requires two radios in the test environment.
- `[HOSTAPD] rad0=ssid-wps-small-mtu.conf`: binds radio 0 to the provided hostapd config file.

**Dependencies**
- Consumed by the iwd autotest harness/environment setup logic.
- Depends on presence of `ssid-wps-small-mtu.conf`.

**Integration role**
- Establishes radio/AP side prerequisites before Python test logic runs.

**Risks**
- Hard requirement for `2` radios can make the test fail or skip on single-radio setups.
- Misbinding `rad0` to a wrong/missing config breaks AP startup.

**Study notes**
- This file is minimal but critical: it links physical/emulated radio layout to the AP config used for WPS fragmentation behavior.

---

### `sources/base-system/iwd/autotests/testEAP-WPS-Frag/main.conf`

**Purpose**
- Overrides EAP-level runtime behavior for the test.

**Important symbols / configuration**
- `[EAP] MTU=100`: forces a small EAP MTU to drive fragmentation behavior.

**Dependencies**
- Parsed by iwd configuration loading in test context.

**Integration role**
- Aligns client-side EAP packet sizing with AP-side WPS fragment size stress conditions.

**Risks**
- If this config is not applied, fragmentation path may not be exercised.
- Small MTU values can expose timing/interop edge cases and increase flakiness.

**Study notes**
- Central knob for this test’s intent: validating connection flow under constrained EAP frame sizing.

---

### `sources/base-system/iwd/autotests/testEAP-WPS-Frag/ssid-wps-small-mtu.conf`

**Purpose**
- hostapd AP profile configured for WPS Push Button and small WPS fragment size.

**Important symbols / configuration**
- Radio/basic AP: `hw_mode=g`, `channel=1`, `ssid=ssidWPS-Frag`.
- EAP/WPS server mode: `eap_server=1`, `wps_state=2`, `ap_setup_locked=1`, `config_methods=virtual_push_button`.
- Fragmentation stress: `fragment_size=100`.
- WPA2 baseline: `wpa=2`, `wpa_key_mgmt=WPA-PSK`, `wpa_pairwise=CCMP`, `wpa_passphrase=secret123`.
- Control socket: `ctrl_interface=/var/run/hostapd`.

**Dependencies**
- Used by hostapd (and by `HostapdCLI` in test code).
- Requires hostapd control interface availability at configured path.

**Integration role**
- Provides AP behavior that pairs with iwd EAP MTU=100 to test WPS message fragmentation end-to-end.

**Risks**
- Channel 1 and 2.4 GHz (`g`) can face interference in shared CI/lab environments.
- `ap_setup_locked=1` with PBC-only method may narrow acceptable enrollment paths; changes in hostapd/iwd behavior could affect expected success.
- Static passphrase/SSID are fine for test scope but unsuitable outside isolated test environments.

**Study notes**
- `fragment_size=100` is the AP-side counterpart to client MTU settings; this pairing is likely the core of the regression/coverage target.

---

### `sources/base-system/iwd/autotests/testEAP-WPS-Frag/wps_frag_test.py`

**Purpose**
- End-to-end unittest validating successful WPS Push Button connection and disconnect under fragmentation-oriented config.

**Important symbols / flow**
- Imports test utilities from `../util`: `iwd`, `IWD`, `DeviceState`, and `HostapdCLI`.
- `setUpClass`:
  - Starts hostapd control wrapper with `config='ssid-wps-small-mtu.conf'`.
  - Triggers AP-side `wps_push_button()`.
- `test_push_button_success`:
  - Instantiates `IWD()`.
  - Gets one device via `wd.list_devices(1)` and selects first.
  - Calls `device.wps_push_button()` (client-side trigger).
  - Waits for `DeviceState.connected`.
  - Disconnects and waits for `DeviceState.disconnected`.
- `tearDownClass`:
  - `IWD.clear_storage()` cleanup.
  - Drops hostapd reference.

**Dependencies**
- Python `unittest`, iwd autotest utility modules, and hostapd CLI wrapper.
- Runtime dependency on matching config files and working hostapd/iwd test harness.

**Integration role**
- Verifies coordination across AP setup, WPS PBC initiation on both sides, iwd state transitions, and cleanup.
- Acts as behavioral check for fragmentation-sensitive WPS/EAP path configured by accompanying `.conf` files.

**Risks**
- Assumes at least one device exists; `devices[0]` can fail if enumeration returns empty.
- State waits depend on timing and environment stability; potential CI flakiness.
- Storage cleanup in `tearDownClass` may affect parallel/sequential tests if isolation is not strict.

**Study notes**
- Test asserts only connect/disconnect state transitions, not lower-level fragment reassembly details; it is a black-box success-path validation.

