# Research: sources/base-system/iwd/autotests/testScan/requested_scan_test.py

Source group: `group-003444-3b1807b00ba3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/iwd/autotests/testScan/hw.conf`
- **Purpose:** Testbed topology/config for `testScan` autotests.
- **Important symbols/configuration:**  
  - `[SETUP] num_radios=5`, `start_iwd=0` (harness controls iwd startup).  
  - `[HOSTAPD] rad0..rad3` map to AP configs: hidden/open/8021x/psk.
- **Dependencies:** Test harness parser for `hw.conf`; `hostapd` config files referenced by name.
- **Integration role:** Defines multi-radio simulated RF environment used by scan tests.
- **Risks:** `num_radios=5` but only 4 AP mappings; likely intentional (one radio for DUT), but fragile if harness assumptions change.
- **Study notes:** Confirm how the 5th radio is allocated in the autotest harness.

## FILE: `sources/base-system/iwd/autotests/testScan/main.conf`
- **Purpose:** Per-test iwd behavior override for scan logic.
- **Important symbols/configuration:** `[Scan] DisableMacAddressRandomization=true`.
- **Dependencies:** iwd config loader; mac80211_hwsim behavior.
- **Integration role:** Stabilizes hidden-SSID discovery in simulated environment.
- **Risks:** Diverges from production defaults; may hide MAC-randomization-related issues.
- **Study notes:** Keep this scoped to tests that require hidden-network determinism.

## FILE: `sources/base-system/iwd/autotests/testScan/periodic_scan_test.py`
- **Purpose:** Verifies periodic scan flow finds open/PSK/8021x/hidden SSIDs.
- **Important symbols/configuration:**  
  - `dict` tracks expected SSIDs and duplicate detection.  
  - `device.autoconnect = True` triggers periodic scanning behavior.  
  - Two scan cycles awaited via `obj.scanning`/`not obj.scanning` (passive then active for hidden).
  - `setUpClass()` seeds known hidden profile via `IWD.copy_to_storage('ssid_hidden_0.open')`.
- **Dependencies:** `../util/iwd` test API (`IWD`, device object methods, wait helpers), test AP configs, `/tmp` storage.
- **Integration role:** End-to-end behavioral check of scan state transitions plus result contents.
- **Risks:**  
  - Class-level mutable `dict` can leak state across repeated runs in same process.  
  - Assumes first listed device is correct DUT (`devices[0]`).  
  - Timing-sensitive waits may flake under load.
- **Study notes:** Reset expected-state map per test instance for isolation; consider explicit device selection criteria.

## FILE: `sources/base-system/iwd/autotests/testScan/remove_iface_test.py`
- **Purpose:** Exercises scan start then interface removal/down path.
- **Important symbols/configuration:**  
  - Starts iwd (`IWD(True)`), sets `autoconnect`, calls `device.scan(wait=False)`.  
  - Brings link down with `ip link set dev <ifname> down`.
- **Dependencies:** `../util/iwd`, system `ip` command, OS privileges/capabilities in test env.
- **Integration role:** Likely regression/robustness check for asynchronous scan + iface disappearance.
- **Risks:**  
  - No explicit assertions; passes unless exceptions occur.  
  - Uses `os.system` (no return-code check, shell interpolation risk).  
  - Unused import `ctx` from `config`.
- **Study notes:** Convert to `subprocess.run(..., check=True)` and assert expected iwd/device state after link-down.

## FILE: `sources/base-system/iwd/autotests/testScan/requested_scan_test.py`
- **Purpose:** Verifies user-requested scan discovers all target SSIDs.
- **Important symbols/configuration:**  
  - `device.scan()` explicit trigger, then waits for `scanning` true/false transitions.  
  - Expected SSID tracking with duplicate guard, same hidden profile preload as periodic test.
- **Dependencies:** `../util/iwd` (`IWD`, device APIs), hidden network storage file, AP configs.
- **Integration role:** Complements periodic scan test by validating manual/requested scan path.
- **Risks:**  
  - Same class-level mutable `dict` isolation issue.  
  - Imports `NetworkType` and `iwd` module alias but does not use them.
- **Study notes:** Remove unused imports and localize expected-state map to test scope.

## FILE: `sources/base-system/iwd/autotests/testScan/ssid_8021x.conf`
- **Purpose:** hostapd config for WPA-EAP/802.1X test SSID.
- **Important symbols/configuration:**  
  - `wpa=3`, `wpa_key_mgmt=WPA-EAP`, `ieee8021x=1`, `eap_server=1`.  
  - Credential/cert paths under `/tmp/secrets` and `/tmp/certs`.
- **Dependencies:** hostapd with EAP server support; presence of referenced cert/user files.
- **Integration role:** Provides enterprise-auth network target in scan result set.
- **Risks:** External file-path dependency can break tests if fixture generation changes.
- **Study notes:** Validate fixture setup order for `/tmp` secrets/certs before hostapd start.

## FILE: `sources/base-system/iwd/autotests/testScan/ssid_hidden_0.conf`
- **Purpose:** hostapd config for hidden SSID target.
- **Important symbols/configuration:** `ignore_broadcast_ssid=1`, `ssid=ssid_hidden_0`, `hw_mode=g`, `channel=1`.
- **Dependencies:** hostapd hidden-SSID behavior.
- **Integration role:** Drives active probe path verification in scan tests.
- **Risks:** Hidden SSID handling is implementation/timing sensitive in simulated radios.
- **Study notes:** Paired with `DisableMacAddressRandomization=true` and stored hidden profile for deterministic discovery.

## FILE: `sources/base-system/iwd/autotests/testScan/ssid_hidden_0.open`
- **Purpose:** iwd known-network profile for hidden open network.
- **Important symbols/configuration:** `[Settings] AutoConnect=false`, `Hidden=true`.
- **Dependencies:** `IWD.copy_to_storage()`/storage format parsing.
- **Integration role:** Seeds client knowledge so active scan can probe hidden SSID.
- **Risks:** If storage schema changes, tests may silently stop validating intended path.
- **Study notes:** `AutoConnect=false` avoids confounding connection attempts during scan-focused tests.

## FILE: `sources/base-system/iwd/autotests/testScan/ssid_open.conf`
- **Purpose:** hostapd config for baseline open SSID.
- **Important symbols/configuration:** `ssid=ssid_open`, `hw_mode=g`, `channel=1`.
- **Dependencies:** hostapd basic AP config.
- **Integration role:** Control network expected to appear in all scans.
- **Risks:** Minimal; mainly channel/radio contention with other AP configs.
- **Study notes:** Useful sanity target when diagnosing scan result completeness.

## FILE: `sources/base-system/iwd/autotests/testScan/ssid_psk.conf`
- **Purpose:** hostapd config for WPA-PSK SSID.
- **Important symbols/configuration:** `wpa=1`, `wpa_pairwise=TKIP`, `wpa_passphrase=secret123`.
- **Dependencies:** hostapd WPA-PSK support.
- **Integration role:** Adds secured personal network type to scan result matrix.
- **Risks:** TKIP is legacy; acceptable for scan visibility tests but not modern security behavior tests.
- **Study notes:** If future tests validate security capabilities, consider WPA2/CCMP profile additions.

