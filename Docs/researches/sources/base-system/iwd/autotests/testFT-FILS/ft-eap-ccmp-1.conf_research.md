# Research: sources/base-system/iwd/autotests/testFT-FILS/ft-eap-ccmp-1.conf

Source group: `group-003415-7f27e1ec1788`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/iwd/autotests/testFT-FILS/TestFT.8021x`
**Purpose:** Client-side iwd 802.1X profile for SSID `TestFT`, used by the test to authenticate with EAP-PWD.

- **Important symbols/config:** `EAP-Method=PWD`, identity `pwd@example.com`, password `Password`, `AutoConnect=False`.
- **Dependencies:** Consumes server-side EAP-PWD support from the test RADIUS config (`pwd_group=19`, matching realm/user backend files).
- **Integration role:** Copied into iwd storage in `setUpClass()` so connection attempts can use explicit credentials instead of autoconnect behavior.
- **Risks:** Static plaintext credential fixture; if backend secrets/realm mismatch, failures look like generic EAP auth failures.
- **Study notes:** `AutoConnect=False` ensures test flow is deterministic and driven by explicit `connect_bssid()` calls.

## FILE: `sources/base-system/iwd/autotests/testFT-FILS/connection_test.py`
**Purpose:** Main autotest validating FILS + FT roaming behavior for EAP networks under SHA256 and SHA384 AKM combinations.

- **Important symbols/config:** `validate_connection()`, `test_fils_ft_roam_sha256()`, `test_fils_ft_roam_sha384()`, `HostapdCLI.group_neighbors()`, `device.roam()`, state transitions (`roaming` -> `connected`).
- **Dependencies:** iwd test utilities (`IWD`, `NetworkType`, `testutil`), hostapd control wrapper (`HostapdCLI`), two hostapd configs, storage profile `TestFT.8021x`.
- **Integration role:** Orchestrates AP reconfiguration, connects to BSS0, disconnects/reconnects, then triggers roam to BSS1 and validates L2/L3 link continuity + AP association events.
- **Risks:** Known test gap (`TODO` does not verify FILS actually used on second connection); relies on timing-sensitive scan/roam behavior and event ordering.
- **Study notes:** Forced `full_scan=True` is critical to avoid cached AKM causing wrong method selection across SHA variant tests.

## FILE: `sources/base-system/iwd/autotests/testFT-FILS/ft-eap-ccmp-1.conf`
**Purpose:** Hostapd config for AP/BSS #1 in FT+FILS+802.1X roaming scenario.

- **Important symbols/config:** `ssid=TestFT`, `channel=1`, `wpa=2`, `wpa_key_mgmt=FT-EAP FILS-SHA256 FT-FILS-SHA256` (default), `ieee8021x=1`, `fils_realm=example.com`, `mobility_domain=1234`, `r0kh/r1kh`, `pmk_r1_push=1`, `rrm_neighbor_report=1`.
- **Dependencies:** Local RADIUS auth server at `127.0.0.1:1812` with shared secret `secret`; peer AP FT keyholder entries must match AP2.
- **Integration role:** Acts as initial association target and FT source AP before roam.
- **Risks:** Any mismatch in FT key hierarchy (`r0kh/r1kh`, mobility domain, NAS IDs) breaks fast transition and may degrade to reconnect/failure.
- **Study notes:** `disable_pmksa_caching=1` + `okc=1` intentionally shape PMK/roaming behavior for this test matrix.

## FILE: `sources/base-system/iwd/autotests/testFT-FILS/ft-eap-ccmp-2.conf`
**Purpose:** Hostapd config for AP/BSS #2, FT roam destination.

- **Important symbols/config:** `channel=2`, same SSID/realm/FT domain as AP1; default `wpa_key_mgmt=WPA-EAP FT-FILS-SHA256`; unique `r1_key_holder`, `nas_identifier=nas2.w1.fi`.
- **Dependencies:** Same RADIUS endpoint and matching FT key material with AP1.
- **Integration role:** Destination BSS used in `device.roam()` validation; grouped as neighbor with AP1.
- **Risks:** Default AKM line differs from AP1 and is superseded at runtime by test method overrides; if overrides fail, AP asymmetry can produce misleading failures.
- **Study notes:** Presence of both enterprise and FT/FILS-related controls enables testing AKM switching and roaming compatibility.

## FILE: `sources/base-system/iwd/autotests/testFT-FILS/hw.conf`
**Purpose:** Test harness topology/config for hwsim + hostapd + radius.

- **Important symbols/config:** `num_radios=3`, `start_iwd=0`, `hwsim_medium=yes`; maps `rad0`/`rad1` to AP configs and `radius_server=radius.conf`.
- **Dependencies:** Requires mac80211_hwsim environment and harness runner that interprets this file.
- **Integration role:** Boots two AP radios plus one client radio; keeps iwd startup controlled by Python test (`IWD(True)`).
- **Risks:** Radio count or AP mapping mismatch breaks device indexing assumptions (`list_devices(1)[0]`).
- **Study notes:** Explicit medium simulation likely used to support deterministic roam/neighbor-report behavior.

## FILE: `sources/base-system/iwd/autotests/testFT-FILS/main.conf`
**Purpose:** iwd runtime tweak for test determinism during scanning/association.

- **Important symbols/config:** `[Scan] DisableMacAddressRandomization=true`.
- **Dependencies:** Consumed by iwd startup in autotest context.
- **Integration role:** Stabilizes identity/association behavior so hostapd event checks and connectivity assertions remain predictable.
- **Risks:** Disables privacy behavior; not suitable as production recommendation.
- **Study notes:** Helps avoid flaky results where randomized MAC could alter AP-side station tracking.

## FILE: `sources/base-system/iwd/autotests/testFT-FILS/radius.conf`
**Purpose:** RADIUS server config used by hostapd for external EAP auth + ERP/FILS parameters.

- **Important symbols/config:** `radius_server_auth_port=1812`, `eap_user_file=/tmp/secrets/eap-user.text`, `eap_server=0`, `eap_server_erp=1`, `erp_domain=example.com`, `fils_realm=example.com`, `pwd_group=19`, `disable_pmksa_caching=1`.
- **Dependencies:** External cert/client/user files under `/tmp/certs` and `/tmp/secrets`; hostapd AP configs must share realm/domain/secret.
- **Integration role:** Provides backend auth context aligned with FILS realm and ERP for fast reauthentication semantics.
- **Risks:** Missing temp files or realm/domain mismatch causes auth failures that can look like roaming regressions.
- **Study notes:** `eap_server=0` indicates proxy/relay mode expectations rather than embedded EAP server behavior.

