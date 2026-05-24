# Research: sources/base-system/iwd/autotests/testFILS/ssidFILS-384.8021x

Source group: `group-003413-0f3410f5fce3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/iwd/autotests/testFILS/fils_256_test.py`
- **Purpose:** End-to-end autotest for FILS + EAP-PWD association using `FILS-SHA256`, including reconnect and AP-initiated rekey behavior.
- **Important symbols/configuration:**  
  - `HostapdCLI(config='ssidFILS-256.conf')` boots AP profile.  
  - `IWD(True)` starts iwd test control.  
  - `device.get_ordered_network('ssidFILS-256')` and `NetworkType.eap` assertion validate network classification.  
  - `wait_for_object_condition(..., 'obj.state == DeviceState.connected')` gates async state transitions.  
  - `hapd.rekey(device.address)` exercises post-connect key update path.
- **Dependencies:** `../util/iwd`, `hostapd.HostapdCLI`, `testutil`; external hostapd + radius setup from sibling config files.
- **Integration role:** Validates iwd interoperability with hostapd FILS-SHA256 + 802.1X/RADIUS/ERP stack in the test harness.
- **Risks:**  
  - Hidden runtime dependency on hostapd commit `7ee814201b72` for rekey step.  
  - String-based condition expressions are brittle (typos/scope issues).  
  - Repeating connect/disconnect sequence may be timing-sensitive/flaky.
- **Study notes:** Compare with `fils_384_test.py`; differences should be limited to SSID/profile/key-mgmt variant.

### `sources/base-system/iwd/autotests/testFILS/fils_384_test.py`
- **Purpose:** Same lifecycle test as above, but for `FILS-SHA384`.
- **Important symbols/configuration:** Mirrors 256 test with `ssidFILS-384` and `ssidFILS-384.conf`; same `NetworkType.eap`, connect/disconnect, and `hapd.rekey(...)`.
- **Dependencies:** Same Python harness modules and external AP/RADIUS environment.
- **Integration role:** Provides algorithm-variant coverage so FILS behavior is checked for both SHA256 and SHA384 AKM modes.
- **Risks:** Same hostapd-version sensitivity and async timing fragility; duplicated logic across tests increases maintenance drift risk.
- **Study notes:** Candidate for parameterized test to reduce duplication and keep variant behavior aligned.

### `sources/base-system/iwd/autotests/testFILS/hw.conf`
- **Purpose:** Testbed orchestration config for this FILS suite.
- **Important symbols/configuration:**  
  - `num_radios=3` reserves three radios in harness.  
  - `start_iwd=0` indicates harness should not auto-start iwd (test code starts it).  
  - `rad0=ssidFILS-256.conf`, `rad1=ssidFILS-384.conf`, `radius_server=radius.conf`.
- **Dependencies:** Consumed by autotest infrastructure that launches hostapd/radius per radio mapping.
- **Integration role:** Binds per-test AP configs and shared RADIUS settings into runnable multi-radio environment.
- **Risks:** Radio count/allocation mismatch can break setup before test logic runs.
- **Study notes:** Verify why 3 radios are required when only 2 AP configs are declared (possible harness convention or extra station interface).

### `sources/base-system/iwd/autotests/testFILS/radius.conf`
- **Purpose:** hostapd integrated RADIUS/ERP settings used by FILS tests.
- **Important symbols/configuration:**  
  - External files: `radius_server_clients`, `eap_user_file`.  
  - `eap_server=0` with `eap_server_erp=1` indicates ERP behavior with external auth flow assumptions.  
  - `erp_domain` and `fils_realm` both `example.com`; `disable_pmksa_caching=1`; `erp_send_reauth_start=1`; `pwd_group=19`.
- **Dependencies:** `/tmp/certs/radius-clients.text`, `/tmp/secrets/eap-user.text`, hostapd RADIUS support.
- **Integration role:** Supplies authentication and ERP/FILS realm context needed by AP configs and client `.8021x` identities.
- **Risks:** Heavy reliance on ephemeral `/tmp` artifacts; missing files cause hard setup failures.
- **Study notes:** Domain/realm consistency across this file and SSID configs is critical for FILS/ERP success.

### `sources/base-system/iwd/autotests/testFILS/ssidFILS-256.8021x`
- **Purpose:** iwd network profile for client-side EAP credentials (SHA256 test SSID).
- **Important symbols/configuration:** `EAP-Method=PWD`, identity `pwd@example.com`, static password.
- **Dependencies:** Loaded via `IWD.copy_to_storage(...)`; must align with RADIUS user database.
- **Integration role:** Provides station credentials enabling `NetworkType.eap` connection flow in Python test.
- **Risks:** Credential drift with `eap-user.text` breaks auth; plaintext secret in test artifact.
- **Study notes:** Profile is intentionally minimal; SSID binding occurs by filename/profile selection in test harness.

### `sources/base-system/iwd/autotests/testFILS/ssidFILS-256.conf`
- **Purpose:** hostapd AP profile for FILS-SHA256 network.
- **Important symbols/configuration:**  
  - `wpa_key_mgmt=FILS-SHA256 WPA-EAP` (mixed AKM advertisement).  
  - `ieee8021x=1`, RADIUS server `127.0.0.1:1812`, shared secret `secret`.  
  - `fils_realm=example.com`, `disable_pmksa_caching=1`, `ocv=1`, `ieee80211w=2`.
- **Dependencies:** hostapd with FILS/OCV/802.11w support, local RADIUS service from `radius.conf`.
- **Integration role:** AP-side counterpart to 256 client/profile test; enforces management frame protection and enterprise auth.
- **Risks:** Feature support varies by hostapd build/kernel/driver (notably FILS+OCV+MFP combination).
- **Study notes:** Mixed `FILS-SHA256 WPA-EAP` helps fallback/interoperability testing but may complicate strict FILS-only expectations.

### `sources/base-system/iwd/autotests/testFILS/ssidFILS-384.8021x`
- **Purpose:** iwd EAP-PWD credential profile for SHA384 variant.
- **Important symbols/configuration:** Same as 256 `.8021x` (`PWD`, `pwd@example.com`, `Password`).
- **Dependencies:** Same storage copy and RADIUS user alignment requirements.
- **Integration role:** Client auth material for `ssidFILS-384` path.
- **Risks:** Same plaintext credential and credential drift risks.
- **Study notes:** Identical credentials across variants isolate AKM/hash differences as the tested variable.

### `sources/base-system/iwd/autotests/testFILS/ssidFILS-384.conf`
- **Purpose:** hostapd AP profile for FILS-SHA384 network.
- **Important symbols/configuration:** Matches 256 config except `ssid=ssidFILS-384` and `wpa_key_mgmt=FILS-SHA384 WPA-EAP`.
- **Dependencies:** Same hostapd/RADIUS/driver capabilities as 256 profile.
- **Integration role:** Enables second AP variant to validate SHA384 FILS interoperability in same suite.
- **Risks:** Same feature/version sensitivity; if only one FILS hash mode is fully supported, this test will expose it.
- **Study notes:** Keep parity with 256 config to ensure failures are attributable to hash-mode differences, not environment drift.

