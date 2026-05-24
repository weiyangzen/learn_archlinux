# Research: sources/base-system/iwd/autotests/testAPRoam/bad_neighbor_report_test.py

Source group: `group-003384-abd6cfb782d1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: [sources/base-system/iwd/autotests/testAPRoam/TestAPRoam.psk](/home/sansha/Github/learn_archlinux/sources/base-system/iwd/autotests/testAPRoam/TestAPRoam.psk)
- **Purpose:** Defines the PSK profile used by IWD autotests for SSID `TestAPRoam`.
- **Important config:** `[Security] Passphrase=secret123`.
- **Dependencies:** Loaded via `IWD.copy_to_storage('TestAPRoam.psk')` in test setup.
- **Integration role:** Supplies credentials so roaming tests can focus on AP selection/transition behavior rather than auth failures.
- **Risks:** Static plaintext secret; acceptable for test fixtures but easy to accidentally reuse outside test contexts.
- **Study notes:** This file must stay aligned with `wpa_passphrase` in all `ssid*.conf` hostapd configs.

## FILE: [sources/base-system/iwd/autotests/testAPRoam/bad_neighbor_report_test.py](/home/sansha/Github/learn_archlinux/sources/base-system/iwd/autotests/testAPRoam/bad_neighbor_report_test.py)
- **Purpose:** Validates IWD behavior for AP-directed roaming when candidate lists/neighbor reports are bad or should be ignored.
- **Important symbols/configuration:** `initial_connection`, test cases `test_full_scan`, `test_bad_candidate_list`, `test_bad_neighbor_report`, `test_ignore_candidate_list_quirk`; event assertions like `roam-scan-triggered`, `full-roam-scan`, `no-roam-candidates`, `roaming`, `connected`.
- **Dependencies:** `iwd` test utilities (`IWD`, `NetworkType`), `HostapdCLI`; relies on three AP configs (`ssid1.conf`..`ssid3.conf`) and PSK profile.
- **Integration role:** Exercises roaming decision pipeline: limited scan from candidate/neighbor info, fallback full scan, stop conditions after repeated failures, vendor OUI quirk behavior.
- **Risks:** Timing-sensitive event waits may be flaky in slower CI; string-encoded neighbor/candidate IE blobs are opaque and brittle; `DeviceState` is referenced in condition strings without explicit import, relying on framework eval context.
- **Study notes:** Good map of expected roaming event sequence; useful for understanding when IWD blacklists/abandons roam attempts.

## FILE: [sources/base-system/iwd/autotests/testAPRoam/connection_test.py](/home/sansha/Github/learn_archlinux/sources/base-system/iwd/autotests/testAPRoam/connection_test.py)
- **Purpose:** Tests basic AP-directed roam success and no-candidate behavior after blacklist effects.
- **Important symbols/configuration:** `validate_roam(from_bss, to_bss, expect_roam=True)`, `neighbor_list` with two BSS entries, tests `test_disassoc_imminent` and `test_no_candidates`.
- **Dependencies:** Same IWD/hostapd harness; disables `ssid3` AP in `setUpClass` to constrain candidate space.
- **Integration role:** Baseline functional test for BSS transition handling and candidate exhaustion.
- **Risks:** Assumes deterministic blacklist lifecycle across two transitions; no explicit hostapd reload in `tearDown`, so failures may leave AP state affecting later tests.
- **Study notes:** Minimal, readable entry point for roam flow before studying more complex blacklist/RSSI scenarios.

## FILE: [sources/base-system/iwd/autotests/testAPRoam/hw.conf](/home/sansha/Github/learn_archlinux/sources/base-system/iwd/autotests/testAPRoam/hw.conf)
- **Purpose:** Declares hwsim/hostapd testbed topology for this suite.
- **Important config:** `num_radios=4`, `hwsim_medium=true`, `start_iwd=false`; maps `rad0..rad2` to `ssid1..ssid3.conf`.
- **Dependencies:** Consumed by autotest infrastructure that provisions radios and AP processes.
- **Integration role:** Provides physical simulation layout required for multi-BSS roaming tests.
- **Risks:** Radio count/topology mismatches can cause opaque setup failures; `start_iwd=false` means tests must instantiate IWD explicitly (they do).
- **Study notes:** `rad3` appears unused by hostapd, likely reserved for the client station side.

## FILE: [sources/base-system/iwd/autotests/testAPRoam/main.conf.roaming](/home/sansha/Github/learn_archlinux/sources/base-system/iwd/autotests/testAPRoam/main.conf.roaming)
- **Purpose:** Overrides IWD roaming and blacklist behavior for deterministic testing.
- **Important config:** `RoamThreshold=-72`, `CriticalRoamThreshold=-72`, `InitialAccessPointBusyTimeout=20`.
- **Dependencies:** Copied to IWD config path as `main.conf` in `roam_blacklist_test.py`.
- **Integration role:** Forces predictable roam-trigger threshold and blacklist timeout behavior under controlled RSSI values.
- **Risks:** Tight threshold coupling means tests can break if signal units/interpretation change.
- **Study notes:** Central to understanding why `-7300` style hwsim rule values in tests map to pass/fail roam decisions around `-72 dBm`.

## FILE: [sources/base-system/iwd/autotests/testAPRoam/roam_blacklist_test.py](/home/sansha/Github/learn_archlinux/sources/base-system/iwd/autotests/testAPRoam/roam_blacklist_test.py)
- **Purpose:** Validates AP-roam blacklist behavior under varying RSSI conditions and mid-scan transitions.
- **Important symbols/configuration:** Helpers `validate_connected`, `validate_ap_roamed`; tests for optimal candidate walk-down, under-threshold avoidance, reconnecting to blacklisted BSS when necessary, and blacklist addition during active roam scan.
- **Dependencies:** `IWD`, `IWD_CONFIG_DIR`, `HostapdCLI`, `Hwsim`; uses `HostapdCLI.group_neighbors`; signal shaping via `hwsim.rules`.
- **Integration role:** High-value policy tests for real roaming heuristics, combining AP directives with local signal-based decision logic.
- **Risks:** Heavy reliance on asynchronous events and simulated RF conditions can be flaky; hardcoded IE payloads are difficult to audit; assumes blacklist event names remain stable.
- **Study notes:** Best file for understanding IWD’s prioritization order: candidate quality, blacklist state, and threshold exceptions.

## FILE: [sources/base-system/iwd/autotests/testAPRoam/ssid1.conf](/home/sansha/Github/learn_archlinux/sources/base-system/iwd/autotests/testAPRoam/ssid1.conf)
- **Purpose:** Hostapd config for BSS #1 on channel 1.
- **Important config:** `ssid=TestAPRoam`, WPA2-CCMP with passphrase `secret123`, `rrm_neighbor_report=1`.
- **Dependencies:** Instantiated by `HostapdCLI(config='ssid1.conf')`.
- **Integration role:** Primary initial AP in most tests; participates in BSS transition and neighbor report flows.
- **Risks:** Uses legacy `hw_mode=g` (2.4 GHz only), which simplifies tests but limits realism.
- **Study notes:** Neighbor report enablement is required for `test_bad_neighbor_report` paths.

## FILE: [sources/base-system/iwd/autotests/testAPRoam/ssid2.conf](/home/sansha/Github/learn_archlinux/sources/base-system/iwd/autotests/testAPRoam/ssid2.conf)
- **Purpose:** Hostapd config for BSS #2 on channel 2.
- **Important config:** Same SSID/security as BSS #1; channel differs (`2`); neighbor report enabled.
- **Dependencies:** Used as common roam target in connection and blacklist tests.
- **Integration role:** Secondary candidate AP to validate directed roaming and blacklist progression.
- **Risks:** Channel 2 overlaps in 2.4 GHz; fine for simulation, but RF behavior may differ from production non-overlapping channel planning.
- **Study notes:** Consistency with `ssid1.conf` isolates roaming logic from auth/config drift.

## FILE: [sources/base-system/iwd/autotests/testAPRoam/ssid3.conf](/home/sansha/Github/learn_archlinux/sources/base-system/iwd/autotests/testAPRoam/ssid3.conf)
- **Purpose:** Hostapd config for BSS #3 on channel 3.
- **Important config:** Same SSID/security template; channel `3`; neighbor report enabled.
- **Dependencies:** Used in blacklist tests; disabled in some scenarios (`connection_test`, selective disables in others).
- **Integration role:** Provides a third-choice candidate for ranking and threshold edge-case tests.
- **Risks:** Like other BSS configs, plaintext passphrase and tight coupling to test PSK fixture.
- **Study notes:** Presence/absence toggling of this AP is a key lever for forcing candidate exhaustion and fallback behavior.

