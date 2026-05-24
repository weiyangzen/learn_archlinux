# Research: sources/base-system/iwd/autotests/testFT-8021x-roam/ft-eap-ccmp-1.conf

Source group: `group-003414-f055955e410e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [TestFT.8021x](/home/sansha/Github/learn_archlinux/sources/base-system/iwd/autotests/testFT-8021x-roam/TestFT.8021x)
- Purpose: iwd network profile used by the test client for WPA2-Enterprise (EAP-TLS) against SSID `TestFT`.
- Important config: `EAP-Method=TLS`, CA/client cert/key paths under `/tmp/certs`, identity `tls@example.com`, `AutoConnect=False` to prevent autonomous reconnect behavior during controlled roam steps.
- Dependencies: test harness must provision certificate files at the exact `/tmp/certs/*` paths.
- Integration role: copied into iwd storage in `setUpClass()` and selected via `device.get_ordered_network('TestFT')`.
- Risks: hardcoded temp-file paths and cert material coupling; missing/invalid certs will fail auth before roam logic is exercised.
- Study notes: this profile intentionally isolates FT-over-802.1X behavior from auto-connect side effects.

### [connection_test.py](/home/sansha/Github/learn_archlinux/sources/base-system/iwd/autotests/testFT-8021x-roam/connection_test.py)
- Purpose: end-to-end roam validation that a client connects to AP1, roams to AP2, and stays in connected flow (`roaming -> connected`) without full disconnect cycle.
- Important symbols: `IWD`, `NetworkType`, `HostapdCLI`, `testutil`, methods `connect_bssid()`, `roam()`, `wait_for_object_change()`, and hostapd event checks (`AP-STA-CONNECTED`).
- Dependencies: iwd test utilities (`../util`), hostapd control interface, Linux networking tools (`ip link` in `tearDown`), two hostapd configs, and storage profile `TestFT.8021x`.
- Integration role: orchestrator for the whole scenario; asserts station association state on both APs and L2 connectivity mapping before/after roam.
- Risks: string-based state conditions are brittle; `os.system` teardown is non-robust (no error handling); timing-sensitive waits can cause flaky failures in loaded CI.
- Study notes: key semantic check is not just successful roam, but absence of intermediate disconnected/autoconnect states.

### [ft-eap-ccmp-1.conf](/home/sansha/Github/learn_archlinux/sources/base-system/iwd/autotests/testFT-8021x-roam/ft-eap-ccmp-1.conf)
- Purpose: hostapd config for AP/BSS #1 in FT-EAP roam pair.
- Important config: `wpa_key_mgmt=FT-EAP`, `ieee8021x=1`, local EAP server cert/key, shared `mobility_domain=1234`, R0KH/R1KH entries for both APs, `pmk_r1_push=1`, `ft_over_ds=0` (over-the-air FT), `rrm_neighbor_report=1`.
- Dependencies: `/tmp/secrets/eap-user.text`, `/tmp/certs/*`, hostapd FT/802.11r support.
- Integration role: one side of mobility domain; used with fixed BSSID `12:00:00:00:00:01` in test setup.
- Risks: static key-holder/key material and hardcoded cert paths; mismatch with peer AP config breaks FT key hierarchy.
- Study notes: comments indicate test forces FT-only path instead of mixed WPA-EAP/FT-EAP negotiation.

### [ft-eap-ccmp-2.conf](/home/sansha/Github/learn_archlinux/sources/base-system/iwd/autotests/testFT-8021x-roam/ft-eap-ccmp-2.conf)
- Purpose: hostapd config for AP/BSS #2, symmetric peer to AP1 for roaming target.
- Important config: same FT-EAP/802.1X stack as AP1, different `channel=2`, `r1_key_holder=000000000002`, `nas_identifier=dummy2`.
- Dependencies: identical cert/user sources and FT inter-AP key config consistency with AP1.
- Integration role: roam destination with BSSID `12:00:00:00:00:02`; participates in neighbor grouping and FT key exchange.
- Risks: any drift from AP1 in mobility-domain/key lines causes silent roam failures or full reauth fallback.
- Study notes: near-duplicate by design; diff surface is minimal and should stay minimal for deterministic FT behavior.

### [hw.conf](/home/sansha/Github/learn_archlinux/sources/base-system/iwd/autotests/testFT-8021x-roam/hw.conf)
- Purpose: autotest environment wiring for radios and hostapd instances.
- Important config: `num_radios=3`, `start_iwd=0`, AP mapping `rad0` and `rad1` to FT configs.
- Dependencies: test runner that interprets this hardware manifest and provides at least three radios/interfaces.
- Integration role: provisions two AP radios plus one client radio; iwd daemon lifecycle is controlled explicitly in Python (`IWD(True)`).
- Risks: environment-specific radio availability; mismatch in radio indexing can invalidate test topology.
- Study notes: explicit `start_iwd=0` avoids double-start conflicts with manual test control.

### [main.conf](/home/sansha/Github/learn_archlinux/sources/base-system/iwd/autotests/testFT-8021x-roam/main.conf)
- Purpose: iwd runtime tweak for deterministic scanning behavior during test.
- Important config: `DisableMacAddressRandomization=true`.
- Dependencies: iwd honoring this config in test context.
- Integration role: stabilizes AP/client interactions and event matching by keeping a stable client MAC.
- Risks: if ignored/regressed, event checks keyed by `device.address` may become inconsistent and flaky.
- Study notes: useful signal that test correctness depends on identity stability, not privacy-mode behavior.

