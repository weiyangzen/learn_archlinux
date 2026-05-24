# Research: sources/base-system/iwd/autotests/testEAP-TLSwithMFPC/connection_test.py

Source group: `group-003401-4b671b5e4bea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/iwd/autotests/testEAP-TLSwithMFPC/connection_test.py`

- **Purpose**: End-to-end autotest validating that iwd can connect/disconnect to an `EAP-TLS` WLAN when AP is configured as **MFP capable** (not required).
- **Important symbols/config**:
  - `IWD()` test harness instance.
  - `device.get_ordered_network('ssidEAP-TLS')` selects target SSID.
  - `self.assertEqual(ordered_network.type, NetworkType.eap)` verifies auth class.
  - State polling via `wait_for_object_condition(...)` with string conditions:
    - pre-connect: `not obj.connected`
    - connected: `obj.state == DeviceState.connected`
    - post-disconnect: `not obj.connected`
  - `setUpClass`: `IWD.copy_to_storage('ssidEAP-TLS.8021x')` installs client profile.
  - `tearDownClass`: `IWD.clear_storage()` cleanup.
- **Dependencies**:
  - Local test util module (`../util/iwd`).
  - iwd DBus/object model (`network_object`, `DeviceState`, `NetworkType`).
  - External cert/key material referenced by profile/AP config under `/tmp`.
- **Integration role**: Client-side verifier in a multi-file scenario: consumes `.8021x` profile, targets AP defined by `ssidEAP-TLS.conf`, and relies on topology in `hw.conf`.
- **Risks/fragility**:
  - Assumes at least one device (`devices[0]`), no guard for missing hardware.
  - Uses string-evaluated conditions; refactor-safe typing is limited.
  - Test can flake if AP/cert provisioning timing is slow.
- **Study notes**:
  - Good template for iwd EAP regression tests (arrange profile → connect → verify state → disconnect → verify cleanup).
  - Explicit `AutoConnect=False` in profile ensures deterministic manual connect path.

---

### FILE: `sources/base-system/iwd/autotests/testEAP-TLSwithMFPC/hw.conf`

- **Purpose**: Declares testbed hardware/setup for this autotest.
- **Important symbols/config**:
  - `[SETUP] num_radios=2` indicates two radios are expected.
  - `[HOSTAPD] rad0=ssidEAP-TLS.conf` binds AP config to radio 0.
- **Dependencies**:
  - Hostapd config file `ssidEAP-TLS.conf`.
  - Test harness that interprets `hw.conf` sections/keys.
- **Integration role**: Provides orchestration metadata so the framework brings up AP + client environment before `connection_test.py` runs.
- **Risks/fragility**:
  - Hard requirement on two radios may fail on constrained CI/lab nodes.
  - Implicit mapping of `rad0`/other radios depends on framework conventions not shown here.
- **Study notes**:
  - Minimal but critical fixture descriptor; mismatch here can invalidate otherwise-correct test logic.

---

### FILE: `sources/base-system/iwd/autotests/testEAP-TLSwithMFPC/ssidEAP-TLS.8021x`

- **Purpose**: iwd client network profile for TLS-based 802.1X auth.
- **Important symbols/config**:
  - `[Security]`
    - `EAP-Method=TLS`
    - `EAP-TLS-CACert`, `EAP-TLS-ClientCert`, `EAP-TLS-ClientKey`
    - `EAP-Identity=tls@example.com`
  - `[Settings] AutoConnect=False`
- **Dependencies**:
  - Certificate/key files under `/tmp/certs/...`.
  - Matching AP/RADIUS-side trust and credential expectations.
- **Integration role**: Installed into iwd storage by test setup; used when connecting to `ssidEAP-TLS`.
- **Risks/fragility**:
  - Absolute `/tmp` paths are environment-sensitive.
  - Cert/key format compatibility (PKCS#8 client key) must match iwd expectations.
  - Identity/cert mismatch causes opaque EAP failures.
- **Study notes**:
  - Demonstrates pure certificate-based EAP-TLS (no password phase).
  - `AutoConnect=False` isolates explicit connect behavior for reproducible testing.

---

### FILE: `sources/base-system/iwd/autotests/testEAP-TLSwithMFPC/ssidEAP-TLS.conf`

- **Purpose**: Hostapd AP configuration for WPA2-Enterprise + EAP server, with PMF capable mode.
- **Important symbols/config**:
  - Basic AP: `hw_mode=g`, `channel=1`, `ssid=ssidEAP-TLS`.
  - Enterprise auth:
    - `wpa=2`, `ieee8021x=1`, `eap_server=1`
    - `eap_user_file=/tmp/secrets/eap-user.text`
    - `ca_cert`, `server_cert`, `private_key`
  - Security suite:
    - `ieee80211w=1` (**PMF/MFP capable**)
    - `wpa_key_mgmt=WPA-EAP`
    - `wpa_pairwise=CCMP`
- **Dependencies**:
  - Hostapd with 802.1X/EAP support.
  - Certs and EAP user file in `/tmp`.
  - Client profile aligned to CA and TLS expectations.
- **Integration role**: AP-side counterpart to `.8021x` client profile; enables the specific MFPC scenario this test targets.
- **Risks/fragility**:
  - `ieee80211w=1` is optional PMF; does not validate PMF-required behavior (`=2` would).
  - Embedded EAP server config may diverge from production RADIUS behavior.
  - Runtime file path dependencies in `/tmp` can break test isolation.
- **Study notes**:
  - Configuration explicitly tests interoperability of EAP-TLS with PMF-capable AP settings, not PMF enforcement.

