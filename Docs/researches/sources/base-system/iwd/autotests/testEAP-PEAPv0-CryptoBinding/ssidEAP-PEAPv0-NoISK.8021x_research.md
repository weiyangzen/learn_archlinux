# Research: sources/base-system/iwd/autotests/testEAP-PEAPv0-CryptoBinding/ssidEAP-PEAPv0-NoISK.8021x

Source group: `group-003399-272cfffa8d53`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/iwd/autotests/testEAP-PEAPv0-CryptoBinding/ISK_test.py`
- Purpose: Verifies iwd can connect and disconnect to a PEAPv0 EAP network configured for the “ISK” variant (`ssidEAP-PEAPv0-ISK`).
- Important symbols/configuration: `Test.validate_connection`, `IWD(True)`, `device.get_ordered_network(...)`, `ordered_network.network_object.connect()`, wait conditions using string expressions (`'not obj.connected'`, `'obj.state == DeviceState.connected'`), `IWD.copy_to_storage('ssidEAP-PEAPv0-ISK.8021x')`.
- Dependencies: `unittest`, local test utilities from `../util` (`iwd`, `testutil`), iwd D-Bus test wrapper (`IWD`, `NetworkType`), and `HostapdCLI` import (not used directly in this file).
- Integration role: Acts as the client-side assertion for the ISK profile while AP/radio setup is defined by test harness config (`hw.conf`) and hostapd conf files.
- Risks: Relies on string-evaluated state conditions (brittle if object model names change); `DeviceState` is referenced in condition strings without explicit import in this file; unused imports (`time`, `iwd`, `testutil`, `HostapdCLI`) can hide intent.
- Study notes: Compare behavior against `NoISK_test.py` to isolate what changes when Phase 2 method and reauth path differ.

### `sources/base-system/iwd/autotests/testEAP-PEAPv0-CryptoBinding/NoISK_test.py`
- Purpose: Tests PEAPv0 connection flow for the “NoISK” variant and explicitly exercises EAPOL reauthentication stability.
- Important symbols/configuration: `HostapdCLI(config='ssidEAP-PEAPv0-NoISK.conf')`, `hostapd.eapol_reauth(device.address)`, post-reauth checks `testutil.test_iface_operstate()` and `testutil.test_ifaces_connected()`, storage profile `ssidEAP-PEAPv0-NoISK.8021x`.
- Dependencies: Same iwd test framework pieces as ISK test, plus active hostapd control via `HostapdCLI`.
- Integration role: Adds runtime reauth validation path not present in ISK test; validates client stays connected after AP-triggered EAPOL reauth.
- Risks: Same string-condition brittleness; hostapd control assumptions are implicit (test depends on correct AP instance/control socket mapping); repeated connected-state waits may mask transient failure modes.
- Study notes: This is the stronger regression detector for session continuity because it includes reauth and interface health assertions.

### `sources/base-system/iwd/autotests/testEAP-PEAPv0-CryptoBinding/hw.conf`
- Purpose: Declares autotest hardware/runtime topology.
- Important symbols/configuration: `[SETUP] num_radios=3`, `start_iwd=0`; `[HOSTAPD] rad0=...NoISK.conf`, `rad1=...ISK.conf`.
- Dependencies: Consumed by iwd autotest harness to start radio/AP environment.
- Integration role: Binds both AP configs into one test environment and indicates iwd startup is controlled externally (not auto-started by harness).
- Risks: Radio index assumptions (`rad0`, `rad1`) can break on environment mismatch; `num_radios=3` is stricter than minimum used by listed APs.
- Study notes: Central file for reproducing testbed conditions; verify harness semantics for `start_iwd=0` when debugging startup order.

### `sources/base-system/iwd/autotests/testEAP-PEAPv0-CryptoBinding/ssidEAP-PEAPv0-ISK.8021x`
- Purpose: Client credential/profile for ISK scenario.
- Important symbols/configuration: `EAP-Method=PEAP`; TLS trust and client cert/key paths under `/tmp/certs`; inner auth `EAP-PEAP-Phase2-Method=MSCHAPV2`; `AutoConnect=false`.
- Dependencies: Requires cert/key material at declared `/tmp/certs` paths and matching server-side EAP users/certs.
- Integration role: Loaded into iwd storage by `ISK_test.py` setUpClass; defines how client authenticates for that SSID.
- Risks: Hardcoded temp paths are environment-sensitive; certificate/key mismatch will fail before phase-2 semantics are tested.
- Study notes: Main distinction vs NoISK profile is phase-2 method (`MSCHAPV2` vs `MD5`), likely the protocol pivot under test.

### `sources/base-system/iwd/autotests/testEAP-PEAPv0-CryptoBinding/ssidEAP-PEAPv0-ISK.conf`
- Purpose: hostapd AP/EAP server config for ISK SSID.
- Important symbols/configuration: `ssid=ssidEAP-PEAPv0-ISK`, `wpa=3`, `wpa_key_mgmt=WPA-EAP`, `ieee8021x=1`, `eap_server=1`, EAP user file `/tmp/secrets/eap-user.text`, server CA/cert/key paths.
- Dependencies: hostapd, secrets file, server cert/key assets under `/tmp`.
- Integration role: Provides authentication endpoint matching ISK client profile.
- Risks: Uses shared cert/secrets paths; misprovisioned files affect both ISK/NoISK scenarios and can create cross-test failure coupling.
- Study notes: AP-level config is nearly identical to NoISK AP config; scenario differentiation is mostly client profile and SSID naming.

### `sources/base-system/iwd/autotests/testEAP-PEAPv0-CryptoBinding/ssidEAP-PEAPv0-NoISK.8021x`
- Purpose: Client profile for NoISK scenario.
- Important symbols/configuration: Same outer PEAP and cert material as ISK profile; inner auth `EAP-PEAP-Phase2-Method=MD5`; `AutoConnect=false`.
- Dependencies: Same cert/key path requirements and matching server-side EAP user database.
- Integration role: Copied into iwd storage by `NoISK_test.py`; pairs with NoISK SSID and reauth test path.
- Risks: MD5 phase-2 method may have compatibility/security-policy sensitivity depending on test environment policy.
- Study notes: Comparing this file to ISK profile is key to understanding what protocol branch this test suite tries to cover.

### `sources/base-system/iwd/autotests/testEAP-PEAPv0-CryptoBinding/ssidEAP-PEAPv0-NoISK.conf`
- Purpose: hostapd AP/EAP server config for NoISK SSID.
- Important symbols/configuration: `ssid=ssidEAP-PEAPv0-NoISK` plus same WPA-EAP/802.1X/EAP server and cert/secrets settings as ISK conf.
- Dependencies: hostapd + `/tmp/secrets/eap-user.text` + `/tmp/certs/*`.
- Integration role: AP endpoint used in NoISK flow, including explicit reauth trigger from test code.
- Risks: Similar shared-path coupling as ISK conf; AP conf itself does not encode phase-2 distinction, so behavior depends heavily on client-side `.8021x` profile and server user definitions.
- Study notes: If NoISK fails while ISK passes, inspect eap-user definitions and phase-2 method negotiation rather than AP top-level WPA settings.

