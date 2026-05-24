# Research: sources/base-system/iwd/autotests/testPreauth-roam/eaptls-preauth-2.conf

Source group: `group-003434-63f466837e02`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/iwd/autotests/testPreauth-roam/TestPreauth.8021x`

- **Purpose**: iwd network profile used by the roam test for WPA2-Enterprise (802.1X) with EAP-TLS.
- **Important config**
  - `EAP-Method=TLS`
  - CA/client cert/key under `/tmp/certs/*`
  - `EAP-Identity=tls@example.com`
  - `AutoConnect=false` to avoid background auto-join affecting deterministic test flow.
- **Dependencies**: test harness must provision matching cert/key material in `/tmp/certs`.
- **Integration role**: loaded in `setUpClass()` by `IWD.copy_to_storage('TestPreauth.8021x')`, then selected via SSID `TestPreauth`.
- **Risks / study notes**
  - Hardcoded `/tmp` paths are environment-sensitive.
  - Cert/key format expectations (PKCS#8 key file) must match iwd parser requirements.

---

### FILE: `sources/base-system/iwd/autotests/testPreauth-roam/connection_test.py`

- **Purpose**: end-to-end unittest validating iwd connection to BSS0, then roam to BSS1 in a preauth-enabled EAP-TLS setup.
- **Important symbols / flow**
  - `HostapdCLI(config=...)` spins up two APs.
  - `HostapdCLI.group_neighbors(*bss_hostapd)` sets neighbor relationship for roaming.
  - `IWD(True)` starts iwd test control client.
  - `device.get_ordered_network('TestPreauth')` + assert `NetworkType.eap`.
  - Explicit connect: `device.connect_bssid(bss0_addr)`.
  - Roam trigger: `device.roam(bss1_addr)`.
  - State transition assertion via `wait_for_object_change(... roaming -> connected ...)`.
  - Link checks via `testutil.test_iface_operstate` and `testutil.test_ifaces_connected`.
  - Storage lifecycle: `setUpClass`/`tearDownClass`.
- **Dependencies**
  - Local test utilities from `../util`: `iwd`, `hostapd`, `testutil`.
  - Hostapd config files and cert/secrets files referenced by them.
  - iwd D-Bus/state model used by `wait_for_object_condition/change`.
- **Integration role**: orchestrates the full multi-component scenario described by `hw.conf` and hostapd configs.
- **Risks / study notes**
  - TODO left unresolved: PMK-from-preauth usage is not directly verified.
  - Inconsistent `assertRaises` call shape near end (`(bss_hostapd[0].ifname, ...)` tuple passed as one arg) vs earlier multi-arg form; worth checking for accidental typo.
  - `DeviceState` appears in condition strings without local import; likely resolved by helper eval context, but fragile if helper behavior changes.

---

### FILE: `sources/base-system/iwd/autotests/testPreauth-roam/eaptls-preauth-1.conf`

- **Purpose**: hostapd config for BSS0; provides AP + local EAP/RADIUS service, plus preauth/PMK sharing features.
- **Important config**
  - WPA2-Enterprise baseline: `wpa=2`, `wpa_key_mgmt=WPA-EAP`, `ieee8021x=1`, `ieee80211w=1`.
  - Embedded EAP server and RADIUS listener: `eap_server=1`, `radius_server_auth_port=1812`, cert/key and user/client files.
  - Preauth/PMK behavior: `rsn_preauth=1`, `rsn_preauth_interfaces=$iface0 $iface1`, `disable_pmksa_caching=0`, `okc=1`.
  - Neighbor/reporting: `rrm_neighbor_report=1`; AP table sizing/expiry configured.
- **Dependencies**
  - `/tmp/secrets/eap-user.text`, `/tmp/certs/*`, interface vars `$iface0/$iface1` from harness.
- **Integration role**: central auth endpoint for both BSS0 and BSS1; enables roaming optimization path under test.
- **Risks / study notes**
  - Preauth depends on correct cross-interface wiring and shared process context.
  - Large `ap_table_expiration_time` may hide churn issues in shorter tests.

---

### FILE: `sources/base-system/iwd/autotests/testPreauth-roam/eaptls-preauth-2.conf`

- **Purpose**: hostapd config for BSS1; AP delegates authentication to BSS0’s local RADIUS server.
- **Important config**
  - Same WPA2-Enterprise/security baseline as BSS0.
  - External auth target: `auth_server_addr=127.0.0.1`, `auth_server_port=1812`, shared secret `secret`.
  - `nas_identifier=testeap2` distinguishes this BSS from BSS0.
  - Same preauth/PMK/OKC/neighbor settings as BSS0.
- **Dependencies**
  - Requires BSS0 hostapd RADIUS service active and reachable on loopback.
  - Uses `$iface0/$iface1` for preauth interfaces.
- **Integration role**: roam destination BSS that should benefit from preauthentication/PMK reuse.
- **Risks / study notes**
  - Localhost RADIUS assumption ties topology to same host/process namespace.
  - Secret mismatch or auth port collision would fail enterprise auth and mask roam behavior.

---

### FILE: `sources/base-system/iwd/autotests/testPreauth-roam/hw.conf`

- **Purpose**: testbed orchestration map for radios and hostapd instances.
- **Important config**
  - `num_radios=3`
  - `start_iwd=0` (test code starts/controls iwd explicitly)
  - `rad0=eaptls-preauth-1.conf`, `rad1=eaptls-preauth-2.conf`
- **Dependencies**: harness capable of provisioning at least three radios and mapping `rad*` entries.
- **Integration role**: binds the Python test to concrete AP configs and runtime startup order.
- **Risks / study notes**
  - Radio-count requirement may limit portability in constrained CI environments.
  - `start_iwd=0` means failures in explicit iwd startup path directly break test.

