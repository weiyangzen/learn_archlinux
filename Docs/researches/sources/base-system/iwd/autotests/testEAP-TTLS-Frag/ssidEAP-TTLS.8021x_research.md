# Research: sources/base-system/iwd/autotests/testEAP-TTLS-Frag/ssidEAP-TTLS.8021x

Source group: `group-003403-ec0679b0454f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `connection_test.py`
- **Purpose:** End-to-end autotest for successful iwd connection/disconnection using an EAP-TTLS network under fragmentation-focused settings.
- **Important symbols/configuration:** `IWD()`, `list_devices(1)`, `get_ordered_network('ssidEAP-TTLS')`, `NetworkType.eap`, `wait_for_object_condition(...)`, `connect()`, `disconnect()`, class lifecycle hooks `setUpClass`/`tearDownClass`.
- **Dependencies:** Python `unittest`; local `../util/iwd` helpers; runtime iwd DBus/object model; external symbol `DeviceState.connected` referenced in condition string (not imported in this file, so expected from eval context in helper).
- **Integration role:** Orchestrates the scenario using profile `ssidEAP-TTLS.8021x` staged into iwd storage; validates state transitions before connect, after connect, and after disconnect.
- **Risks:** Assumes at least one device (`devices[0]`); hard-coded SSID/profile names; condition strings are fragile (string-eval coupling); depends on external test harness provisioning certs/AP/secrets.
- **Study notes:** Trace `wait_for_object_condition` implementation to confirm evaluation scope for `DeviceState`; review timeout behavior and flake handling for CI stability.

### `hw.conf`
- **Purpose:** Testbed topology declaration for autotest harness.
- **Important symbols/configuration:** `[SETUP] num_radios=2`; `[HOSTAPD] rad0=ssidEAP-TTLS.conf`.
- **Dependencies:** Harness that parses `hw.conf`; hostapd config file referenced by name.
- **Integration role:** Requests two radios and binds AP config to `rad0`, enabling controlled client/AP test environment.
- **Risks:** If radio allocation differs on host, test may fail before logic runs; implicit mapping of `rad0` requires harness consistency.
- **Study notes:** Confirm why two radios are required for this suite (client/AP separation vs. broader suite default).

### `main.conf`
- **Purpose:** iwd runtime override for EAP behavior during this test.
- **Important symbols/configuration:** `[EAP] MTU=100`.
- **Dependencies:** iwd config parser; test harness that applies `main.conf`.
- **Integration role:** Forces small EAP MTU to exercise TTLS fragmentation handling.
- **Risks:** Tight MTU may expose timing/interoperability flakes; behavior may vary with backend/kernel versions.
- **Study notes:** Compare with AP-side `fragment_size=100` to verify intended symmetric fragmentation pressure.

### `ssidEAP-TTLS.8021x`
- **Purpose:** Client network profile used by iwd for TTLS authentication.
- **Important symbols/configuration:** `EAP-Method=TTLS`; identity/cert/key paths; phase2 `MD5` with phase2 identity/password; `AutoConnect=False`.
- **Dependencies:** Certificate/key files under `/tmp/certs`; iwd profile loader; compatible AP/server-side EAP settings.
- **Integration role:** Materialized into iwd storage by `IWD.copy_to_storage(...)`, then used during manual `connect()` in test.
- **Risks:** Hard-coded `/tmp` paths; plaintext test credentials; phase2 MD5 is weak (acceptable for test but not production-like); cert mismatch breaks test silently at auth stage.
- **Study notes:** Validate profile fields against iwd’s expected TTLS key names; check whether client cert is strictly required for this TTLS mode in this fixture.

### `ssidEAP-TTLS.conf`
- **Purpose:** hostapd AP/EAP server configuration for the test SSID.
- **Important symbols/configuration:** `ssid=ssidEAP-TTLS`; `fragment_size=100`; WPA-Enterprise (`wpa=3`, `wpa_key_mgmt=WPA-EAP`, `ieee8021x=1`); built-in EAP server and cert/key paths.
- **Dependencies:** hostapd runtime; `/tmp/secrets/eap-user.text`; `/tmp/certs/*` server/CA material.
- **Integration role:** Provides authentication endpoint matching client profile and fragmentation settings to trigger TTLS fragment flow.
- **Risks:** Path and file provisioning are external; EAP user file typo/mismatch (`.text` naming) can break auth; fragmentation value coupling with iwd MTU is sensitive.
- **Study notes:** Cross-check server EAP user entries with phase2 identity/password from `.8021x`; verify cert trust chain aligns with client `CACert`.

