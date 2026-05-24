# Research: sources/base-system/iwd/autotests/testKnownNetworks/known_network_test.py

Source group: `group-003420-8a2f6ce48874`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/iwd/autotests/testKnownNetworks/eap_users.text`
- **Purpose**: Hostapd EAP user database used by the Hotspot/HS2.0 test AP for TTLS authentication.
- **Important symbols/config**:  
  - `"anonymous@example.com" TTLS` defines Phase 1 outer identity support.  
  - `"domain\user" TTLS-MSCHAPV2 "testpasswd" [2]` defines Phase 2 tunneled credential (`MSCHAPv2`) with password and phase tag.
- **Dependencies**: Referenced by `ssidHotspot.conf` via `eap_user_file=/tmp/eap_users.text`; credentials must match client test agent tuple in Python tests.
- **Integration role**: Enables successful EAP-TTLS onboarding during known-network/frequency persistence tests.
- **Risks**: Backslash escaping (`domain\user`) and phase semantics are parser-sensitive; mismatch with client credential tuple will cause auth failures unrelated to frequency logic.
- **Study notes**: Correlate with `PSKAgent('abc', ('domain\\user', 'testpasswd'))` in `frequency_test.py` to understand end-to-end EAP path.

### `sources/base-system/iwd/autotests/testKnownNetworks/example.conf`
- **Purpose**: IWD known-network profile for Hotspot 2.0 style EAP-TTLS network used in tests.
- **Important symbols/config**:  
  - `[Security]` sets `EAP-Method=TTLS`, anonymous outer identity, and `EAP-TTLS-Phase2-Method=Tunneled-MSCHAPv2`.  
  - `[Hotspot]` includes `NAIRealmNames` and display `Name=NAI Hotspot`.  
  - `[Settings] AutoConnect=False` prevents unsolicited autoconnect.
- **Dependencies**: Copied into hotspot storage by `IWD.copy_to_hotspot('example.conf')` in `setUpClass`.
- **Integration role**: Produces a known-network entry (`example.conf`) whose frequencies are validated in `.known_network.freq`.
- **Risks**: Realm names and EAP phase2 must align with AP ANQP/EAP config; drift can break HS2.0 selection/auth.
- **Study notes**: Compare with `ssidHotspot.conf` `nai_realm` values (`example.com`) for compatibility assumptions.

### `sources/base-system/iwd/autotests/testKnownNetworks/frequency_test.py`
- **Purpose**: Verifies IWD known-frequency persistence, ordering by signal rank, quick-scan bounds, and UUID regeneration after forget.
- **Important symbols/config**:  
  - `connect_network(...)` helper enforces connect/disconnect cycle and state waits.  
  - `test_connection_success()` checks `.known_network.freq` entries for `ssidCCMP.psk` and `example.conf`, ordering (`2412` vs `5180`), and new UUID after forget/reconnect.  
  - `test_maximum_frequencies()` injects long frequency list to force quick-scan miss and full-scan recovery.  
  - Class-level hwsim rules: `ssidccmp_2g_rule`, `ssidccmp_5g_rule` signal manipulation.
- **Dependencies**: `iwd` test util API (`IWD`, `PSKAgent`), `hwsim`, hostapd configs from `hw.conf`, hotspot profile and EAP files under `/tmp`.
- **Integration role**: Regression coverage for scanning/autoconnect behavior tied to persisted known-network frequency metadata.
- **Risks**: Hardcoded `/tmp/iwd/.known_network.freq` format assumptions; timing/event races (`autoconnect_quick/full` waits); reliance on exact section `name` basenames.
- **Study notes**: Key behavioral contract: forget should delete old UUID state, reconnect creates fresh section while preserving ranking logic.

### `sources/base-system/iwd/autotests/testKnownNetworks/hw.conf`
- **Purpose**: Testbed orchestration config defining radios, regulatory domain, and AP-to-radio mapping.
- **Important symbols/config**:  
  - `[SETUP] num_radios=5`, `start_iwd=0`, `reg_domain=US`, `hwsim_medium=yes`.  
  - `[HOSTAPD]` maps `rad0..rad3` to specific AP configs.
- **Dependencies**: Consumed by autotest harness that launches hwsim/hostapd instances.
- **Integration role**: Establishes multi-BSS environment: new open SSID, dual-band same SSID (`ssidCCMP`), and HS2.0 hotspot.
- **Risks**: Radio/AP mapping drift breaks signal-ranking logic in `frequency_test.py`; regulatory/channel mismatch can invalidate 5 GHz setup.
- **Study notes**: `rad1`/`rad2` separation is central to deterministic 2.4 vs 5 GHz ranking tests.

### `sources/base-system/iwd/autotests/testKnownNetworks/known_network_test.py`
- **Purpose**: Validates known-network list lifecycle via D-Bus API and `iwctl` CLI commands.
- **Important symbols/config**:  
  - `list_removal_and_addition()` asserts count transitions (4→3→4→5→4→0), forget behavior, and dynamic storage file detection.  
  - `test_client_known_networks()` exercises `iwctl known-networks list/show/forget` and expected failure after forget.  
  - `setUp()` seeds storage with `ssidOpen`, `ssidTKIP`, `ssidEAP-TLS`, hotspot profile.
- **Dependencies**: `IWD` util wrapper, `ctx.start_process` command runner, preexisting fixture files under `known_networks/`.
- **Integration role**: Cross-validates backend known-network state and user-facing CLI semantics.
- **Risks**: Classmethod `setUp` usage is atypical for `unittest` and may depend on harness behavior; hardcoded initial count assumes exact fixture integrity.
- **Study notes**: Useful for understanding storage watcher behavior (`copy_to_storage` triggers list update without restart).

### `sources/base-system/iwd/autotests/testKnownNetworks/ssidCCMP-2G.conf`
- **Purpose**: Hostapd config for 2.4 GHz WPA2-PSK AP broadcasting `ssidCCMP`.
- **Important symbols/config**: `hw_mode=g`, `channel=1`, `wpa=2`, `wpa_pairwise=CCMP`, `wpa_passphrase=secret123`, `beacon_int=10`.
- **Dependencies**: Loaded as `rad1` AP by `hw.conf`; credentials used by `PSKAgent("secret123")`.
- **Integration role**: One half of dual-band same-SSID setup to test frequency ranking/order persistence.
- **Risks**: Credential mismatch breaks PSK path; beacon/channel changes may affect scan ranking determinism.
- **Study notes**: Same SSID/passphrase as 5 GHz config is intentional to model multi-band candidate ordering.

### `sources/base-system/iwd/autotests/testKnownNetworks/ssidCCMP-5G.conf`
- **Purpose**: Hostapd config for 5 GHz counterpart of `ssidCCMP`.
- **Important symbols/config**: `hw_mode=a`, `channel=36`, `country_code=US`, WPA2-CCMP with same passphrase and beacon interval.
- **Dependencies**: Loaded as `rad2` AP by `hw.conf`; US reg domain alignment required with harness setup.
- **Integration role**: Provides alternate band candidate used to verify ordering flips when signal rules are swapped.
- **Risks**: Regulatory domain/channel incompatibility can suppress AP availability and invalidate frequency assertions.
- **Study notes**: Frequency `5180` expected in tests corresponds to channel 36.

### `sources/base-system/iwd/autotests/testKnownNetworks/ssidHotspot.conf`
- **Purpose**: Feature-rich hostapd Hotspot 2.0 / interworking AP config with WPA-EAP and embedded EAP server.
- **Important symbols/config**:  
  - Security/interworking: `wpa_key_mgmt=WPA-EAP`, `ieee80211w=1`, `interworking=1`, `hs20=1`, roaming consortiums, venue/domain/NAI realm attributes.  
  - EAP server: `eap_server=1`, `eap_user_file=/tmp/eap_users.text`, certificate/key paths under `/tmp/certs/`.
- **Dependencies**: Needs cert material and `eap_users.text` at expected `/tmp` locations; matched by client hotspot profile and credentials.
- **Integration role**: Supplies enterprise/HS2.0 target network for known-network storage and frequency inclusion checks.
- **Risks**: High configuration complexity increases brittleness; any ANQP/EAP mismatch can fail association/auth before target logic is exercised.
- **Study notes**: Test focus is not ANQP correctness itself, but this config creates realistic metadata/auth context for known-network handling.

### `sources/base-system/iwd/autotests/testKnownNetworks/ssidNew.conf`
- **Purpose**: Minimal open AP config for onboarding a previously unknown network.
- **Important symbols/config**: `hw_mode=g`, `channel=1`, `ssid=ssidNew`.
- **Dependencies**: Loaded as `rad0` by `hw.conf`; used by `connect_to_new_network()` in `known_network_test.py`.
- **Integration role**: Exercises transition from unknown to known network and list count increments.
- **Risks**: Open network simplicity can hide auth-path issues; mainly validates discovery/state persistence only.
- **Study notes**: Serves as clean control path for known-network addition independent of PSK/EAP complexity.

