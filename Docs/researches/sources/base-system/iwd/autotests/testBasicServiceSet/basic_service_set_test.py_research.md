# Research: sources/base-system/iwd/autotests/testBasicServiceSet/basic_service_set_test.py

Source group: `group-003390-ea775c078cd0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/iwd/autotests/testBasicServiceSet/basic_service_set_test.py`
- **Purpose:** Verifies iwd BSS/ESS membership updates when APs become unreachable in an hwsim testbed, for a shared SSID (`ssidTKIP`) across two BSSes.
- **Important symbols/config:**
  - `Test.test_bss_unregister`: core scenario.
  - `IWD(True)`: starts iwd test instance in `setUp`.
  - `device.get_ordered_network('ssidTKIP', full_scan=True)`: obtains network view.
  - `network.extended_service_set`: inspected for BSS path suffixes (`.../<bssid_no_colons>`).
  - `rule_bss0` / `rule_bss1`: hwsim drop rules toggled by `.enabled`.
  - `setUpClass`: provisions storage (`ssidTKIP.psk`), starts two hostapd BSS configs, creates drop rules.
- **Dependencies:** `iwd` test utilities (`IWD`, `PSKAgent`, `NetworkType`), `hwsim`, `HostapdCLI`, `testutil`, Python `unittest`.
- **Integration role:** Orchestrates end-to-end behavior across virtual radios + hostapd + iwd storage and scan results, then validates ESS list consistency as links are dropped/restored.
- **Risks / weak points:**
  - Final assertions reuse stale `network` object after `rule_bss0` toggling; no refresh before checking `extended_service_set`, so last check may not validate restored state.
  - Timing-based waits (`wait(40)`) can be flaky under slow CI or scan-cache behavior (comment already notes kernel scan result persistence).
  - Imports `PSKAgent`, `NetworkType`, `testutil` are unused here (may indicate leftover template code).
- **Study notes:** Good reference for how iwd tests map BSS DBus/object-path suffixes to hostapd BSSIDs and simulate AP disappearance with hwsim packet-drop rules.

### `sources/base-system/iwd/autotests/testBasicServiceSet/hw.conf`
- **Purpose:** Declares autotest environment topology.
- **Important symbols/config:**
  - `num_radios=3`: three simulated radios.
  - `hwsim_medium=yes`: shared simulated medium enabled.
  - `start_iwd=no`: test script controls iwd lifecycle itself.
  - `[HOSTAPD] rad0=... rad1=...`: binds two AP configs to two radios.
- **Dependencies:** Consumed by iwd autotest harness/hwsim setup layer.
- **Integration role:** Ensures the Python test sees two APs advertising same SSID from different radios.
- **Risks:** Misalignment with script assumptions (radio names/order) can break test determinism.

### `sources/base-system/iwd/autotests/testBasicServiceSet/ssidTKIP-1.conf`
- **Purpose:** Hostapd config for first AP/BSS instance.
- **Important symbols/config:** `hw_mode=g`, `channel=1`, `ssid=ssidTKIP`, `wpa=1`, `wpa_pairwise=TKIP`, `wpa_passphrase=secret123`.
- **Dependencies:** Loaded via `HostapdCLI(config='ssidTKIP-1.conf')`.
- **Integration role:** One half of same-SSID ESS under test.
- **Risks:** Uses TKIP (legacy/insecure in real deployments), but intentional for compatibility regression coverage.

### `sources/base-system/iwd/autotests/testBasicServiceSet/ssidTKIP-2.conf`
- **Purpose:** Hostapd config for second AP/BSS instance.
- **Important symbols/config:** Same as config 1, but `channel=2`.
- **Dependencies:** Loaded via `HostapdCLI(config='ssidTKIP-2.conf')`.
- **Integration role:** Provides second BSS in ESS so test can verify removal/addition behavior.
- **Risks:** If both APs don’t start or channel constraints fail in harness, ESS cardinality assertions fail early.

### `sources/base-system/iwd/autotests/testBasicServiceSet/ssidTKIP.psk`
- **Purpose:** iwd network profile seeded into storage for test authentication context.
- **Important symbols/config:**
  - `[Security] Passphrase=secret123`
  - `[Settings] AutoConnect=False`
- **Dependencies:** Copied by `IWD.copy_to_storage('ssidTKIP.psk')`, removed by `IWD.clear_storage()`.
- **Integration role:** Matches hostapd passphrase and disables autoconnect side effects while scanning/asserting.
- **Risks:** Secret mismatch with hostapd confs would invalidate scan/connect expectations; `AutoConnect=False` is important to keep test focused on discovery/BSS listing rather than connection state.

