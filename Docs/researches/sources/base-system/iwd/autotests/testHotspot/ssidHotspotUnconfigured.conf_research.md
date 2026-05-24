# Research: sources/base-system/iwd/autotests/testHotspot/ssidHotspotUnconfigured.conf

Source group: `group-003419-9f713a9ed464`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/iwd/autotests/testHotspot/anqp_disabled.conf`
- Purpose: Test-time `main.conf` variant that disables ANQP behavior in iwd.
- Important symbols/configuration: `[General] DisableANQP=1`; `[Scan] DisableMacAddressRandomization=true`.
- Dependencies: Loaded via `IWD.copy_to_storage(..., storage_dir=IWD_CONFIG_DIR, name='main.conf')` in tests.
- Integration role: Forces hotspot selection logic to run without ANQP enrichment/matching.
- Risks: If ANQP is required for a scenario, this config can mask discovery/matching regressions.
- Study notes: Paired directly with `anqp_enabled.conf` to isolate ANQP-on vs ANQP-off behavior.

## FILE: `sources/base-system/iwd/autotests/testHotspot/anqp_enabled.conf`
- Purpose: Test-time `main.conf` variant that explicitly enables ANQP behavior.
- Important symbols/configuration: `[General] DisableANQP=0`; MAC randomization disabled for deterministic scans.
- Dependencies: Same copy mechanism as above into iwd config dir.
- Integration role: Used in autoconnect/hotspot tests where ANQP-driven hotspot metadata is expected.
- Risks: Assumes test AP advertises valid ANQP/HS2.0 elements; failures may be AP-side, not client-side.
- Study notes: Functional inverse of `anqp_disabled.conf`; useful control for hotspot matching tests.

## FILE: `sources/base-system/iwd/autotests/testHotspot/autoconnect.conf`
- Purpose: Hotspot provisioning profile for automatic EAP-TTLS connection.
- Important symbols/configuration: `EAP-Method=TTLS`, phase2 `Tunneled-MSCHAPv2`, phase2 creds `domain\\user` / `testpasswd`; hotspot selectors `NAIRealmNames=realm1.random.net,example.com`; `Name=AutoConnect hotspot`.
- Dependencies: Consumed by iwd hotspot provisioning; credentials must match hostapd `eap_users.text`.
- Integration role: Enables iwd to recognize and auto-connect to compatible Hotspot 2.0 network after ANQP.
- Risks: Plaintext credentials in test fixture; selector mismatch causes non-selection even if AP is reachable.
- Study notes: No `[Settings] AutoConnect=False`, so profile is intended for auto-connect path.

## FILE: `sources/base-system/iwd/autotests/testHotspot/autoconnect_test.py`
- Purpose: End-to-end autoconnect behavior test across WPA-PSK and hotspot EAP candidates.
- Important symbols/configuration: `test_connection_success`; uses `HostapdCLI` for `ssidHotspot.conf` and `ssidWPA2-1.conf`; dynamic file removal/re-add in `/tmp/iwd/*`; waits on string conditions (`obj.scanning`, `DeviceState.connected/disconnected`).
- Dependencies: `iwd` test utilities (`IWD`, `NetworkType`, `IWD_CONFIG_DIR`), `hostapd` wrapper, `testutil`, provisioning files.
- Integration role: Verifies priority and fallback: connect to provisioned WPA first, then hotspot after WPA profile removal, then back to WPA when restored.
- Risks: Highly stateful and timing-sensitive; hardcoded `/tmp` paths; relies on background scan cadence and cleanup correctness.
- Study notes: Strong regression signal for network ordering, autoconnect transitions, and config hot-reload behavior.

## FILE: `sources/base-system/iwd/autotests/testHotspot/eap_users.text`
- Purpose: hostapd embedded EAP user database for TTLS auth.
- Important symbols/configuration: Phase1 identity `"anonymous@example.com" TTLS`; Phase2 `"domain\user" TTLS-MSCHAPV2 "testpasswd" [2]`.
- Dependencies: Referenced by hostapd via `eap_user_file=/tmp/eap_users.text`.
- Integration role: Provides server-side credentials matching client hotspot profiles/tests.
- Risks: Escape differences (`\` vs `\\` in Python strings) can cause silent auth mismatches.
- Study notes: Central fixture for all EAP-TTLS hotspot tests.

## FILE: `sources/base-system/iwd/autotests/testHotspot/example.conf`
- Purpose: Generic hotspot provisioning profile matched by NAI realm.
- Important symbols/configuration: TTLS phase1 identity; `[Hotspot] NAIRealmNames=... example.com`; `Name=NAI Hotspot`; `[Settings] AutoConnect=False`.
- Dependencies: Requires ANQP realm info from AP and interactive/manual connect in tests.
- Integration role: Used by `hotspot_test.py` to validate hotspot connect path without autoconnect.
- Risks: If AP realm list changes, this profile stops matching.
- Study notes: `AutoConnect=False` intentionally forces explicit `connect()` in tests.

## FILE: `sources/base-system/iwd/autotests/testHotspot/hessid.conf`
- Purpose: Hotspot provisioning profile matched by HESSID instead of realm/RC.
- Important symbols/configuration: `[Hotspot] HESSID=02:00:00:00:04:00`; `Name=HESSID Hotspot`; manual connect (`AutoConnect=False`).
- Dependencies: AP must advertise same `hessid` value.
- Integration role: Isolates HESSID-based discovery/match logic.
- Risks: Any HESSID typo causes complete mismatch with otherwise valid AP.
- Study notes: Used with ANQP disabled in test, indicating matching can proceed without ANQP.

## FILE: `sources/base-system/iwd/autotests/testHotspot/hessid_test.py`
- Purpose: Validates successful hotspot EAP connection when provisioned by HESSID.
- Important symbols/configuration: Registers `PSKAgent('abc', ('domain\\user','testpasswd'))`; expects network type `NetworkType.eap`; explicit connect/disconnect assertions.
- Dependencies: `hessid.conf`, `anqp_disabled.conf`, hostapd hotspot config, test utilities.
- Integration role: Confirms manual hotspot connect path and credential exchange under HESSID provisioning.
- Risks: Depends on agent lifecycle; missing unregister or stale state can cross-contaminate tests.
- Study notes: Despite name `PSKAgent`, it is used here to supply EAP credentials in this harness.

## FILE: `sources/base-system/iwd/autotests/testHotspot/hotspot_test.py`
- Purpose: Tests hotspot connectivity with DGAF enabled and disabled.
- Important symbols/configuration: `validate_connection(...)`; toggles hostapd `disable_dgaf` via CLI and `reload()`; in DGAF-disabled case expects group-traffic connectivity check failure then unicast-only success.
- Dependencies: `example.conf`, `anqp_enabled.conf`, hostapd hotspot AP, `testutil.test_ifaces_connected`.
- Integration role: Verifies both baseline HS2.0 EAP connectivity and behavior under downstream group-address filtering.
- Risks: Network traffic assertions can be flaky in virtual testbeds; exception-based expected-failure path may hide unrelated failures.
- Study notes: Good coverage of policy-dependent L2 behavior beyond pure association/authentication.

## FILE: `sources/base-system/iwd/autotests/testHotspot/hw.conf`
- Purpose: Testbed topology/config for hwsim + hostapd radios.
- Important symbols/configuration: `num_radios=4`, `start_iwd=0`, `hwsim_medium=yes`; maps `rad0=ssidHotspot.conf`, `rad1=ssidWPA2-1.conf`, `rad2=ssidHotspotUnconfigured.conf`.
- Dependencies: Consumed by autotest harness launcher.
- Integration role: Creates simultaneous AP environment required for ordering/fallback tests.
- Risks: Radio/channel assumptions may differ across environments; unused extra radio count may confuse debugging.
- Study notes: `start_iwd=0` implies tests explicitly control iwd startup.

## FILE: `sources/base-system/iwd/autotests/testHotspot/main.conf`
- Purpose: Minimal baseline iwd config for hotspot tests.
- Important symbols/configuration: `[Scan] DisableMacAddressRandomization=true`.
- Dependencies: Used when copied as main config in some test setups.
- Integration role: Stabilizes scan identity/behavior for deterministic test outcomes.
- Risks: Disabling randomization differs from production privacy defaults.
- Study notes: No ANQP toggle here; specialized ANQP files override that dimension.

## FILE: `sources/base-system/iwd/autotests/testHotspot/roaming.conf`
- Purpose: Hotspot provisioning profile matched by Roaming Consortium OI.
- Important symbols/configuration: `[Hotspot] RoamingConsortium=1020304050`; TTLS settings; `AutoConnect=False`.
- Dependencies: AP must advertise matching roaming consortium element.
- Integration role: Isolates RC-based hotspot matching path.
- Risks: OI formatting/value mismatch can silently prevent match.
- Study notes: Manual-connect profile similar structure to `example.conf`/`hessid.conf`.

## FILE: `sources/base-system/iwd/autotests/testHotspot/roaming_test.py`
- Purpose: Validates connect/disconnect flow using roaming-consortium provisioning.
- Important symbols/configuration: Creates hotspot AP; checks ordered network type EAP; explicit connect then interface connectivity checks; class-level PSK/EAP agent registration.
- Dependencies: `roaming.conf`, `anqp_disabled.conf`, hostapd hotspot config, `testutil`.
- Integration role: Confirms RC match path works without ANQP-enabled main config.
- Risks: Global agent in `setUpClass` can leak if teardown fails; timing-based waits may flake.
- Study notes: Similar to `hessid_test.py` but exercises different hotspot selector semantics.

## FILE: `sources/base-system/iwd/autotests/testHotspot/ssidHotspot.conf`
- Purpose: Primary hostapd AP fixture emulating a Hotspot 2.0 / interworking EAP network.
- Important symbols/configuration: `ssid=Hotspot`, WPA-EAP (`wpa_key_mgmt=WPA-EAP`, `ieee8021x=1`), interworking/HS2.0 fields (`interworking=1`, `hs20=1`, venue, RCs, domain names, NAI realms, WAN metrics, conn capabilities), `hessid=02:00:00:00:04:00`, `disable_dgaf=0`; EAP server cert/key paths and `eap_user_file=/tmp/eap_users.text`.
- Dependencies: TLS cert fixtures under `/tmp/certs`, EAP users file, hostapd with HS2.0 support.
- Integration role: Canonical AP used across hotspot tests to exercise multiple provisioning selectors.
- Risks: Dense config means many failure modes (certs, realm formatting, HS2.0 IE encoding); small beacon interval may affect timing.
- Study notes: Contains all matching dimensions used by tests: NAI realm, RC, HESSID.

## FILE: `sources/base-system/iwd/autotests/testHotspot/ssidHotspotUnconfigured.conf`
- Purpose: Alternate HS2.0 AP fixture with intentionally different NAI realm values.
- Important symbols/configuration: Mostly mirrors `ssidHotspot.conf`; key difference is `nai_realm` entries use `naiexample.com` domains.
- Dependencies: Same cert/EAP file dependencies as primary hotspot AP.
- Integration role: Negative/contrast AP for selection logic when provisioning expects `example.com`.
- Risks: Very similar config can cause mistaken assumptions during debugging unless realm difference is noticed.
- Study notes: Useful for validating “in range but not provisioned” behavior.

## FILE: `sources/base-system/iwd/autotests/testHotspot/ssidWPA2-1.conf`
- Purpose: Standard WPA2-PSK AP fixture competing with hotspot AP in ordering/autoconnect tests.
- Important symbols/configuration: `ssid=ssidWPA2-1`, `channel=2`, `wpa=2`, `wpa_passphrase=secret123`, `CCMP`.
- Dependencies: Requires matching client PSK profile (`ssidWPA2-1.psk`).
- Integration role: Baseline non-hotspot network to test priority/fallback transitions.
- Risks: Passphrase mismatch immediately breaks autoconnect baseline and downstream test logic.
- Study notes: Minimal secure AP config to keep focus on hotspot decision behavior.

## FILE: `sources/base-system/iwd/autotests/testHotspot/ssidWPA2-1.psk`
- Purpose: iwd client provisioning for WPA2 network fixture.
- Important symbols/configuration: `[Security] Passphrase=secret123`.
- Dependencies: Must align with `ssidWPA2-1.conf`.
- Integration role: Seed known-network list and enable initial non-hotspot autoconnect path.
- Risks: File removal/recreation is part of test flow; stale file state can invalidate assertions.
- Study notes: Central toggle in `autoconnect_test.py` for forcing WPA-to-hotspot transition.

