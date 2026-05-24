# Research: sources/base-system/iwd/autotests/testOWE-transition/connection_test.py

Source group: `group-003429-48d9103c4a8a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/iwd/autotests/testOWE-transition/connection_test.py`
- **Purpose**
  - End-to-end iwd autotest suite for OWE Transition Mode behavior (open BSS advertising a hidden OWE partner).
  - Verifies normal selection, multi-BSS cases, malformed transition IEs, missing peers, direct-hidden connect behavior, band-info handling, and autoconnect.
- **Important symbols/config**
  - `Test.validate(...)`: shared test path for connect flow and post-connect assertions.
    - Controls `autoconnect` and direct `connect_hidden_network`.
    - Waits for `DeviceState.connected`, checks operstate and L2 peer visibility (`list_sta()`), then disconnects.
  - `test_owe_transition_*` methods mutate hostapd runtime fields via `set_value(...); reload()` and assert target association outcome.
  - `test_owe_transition_extra_open` uses `Hwsim` rule to reduce signal (`-4000`) and force candidate ordering edge case.
  - `setUp/tearDown` bootstraps four APs + iwd instance, clears storage between runs.
- **Dependencies**
  - Local test harness modules: `iwd`, `hostapd`, `hwsim`, `testutil`.
  - External runtime: kernel `mac80211_hwsim`, hostapd control, iwd DBus/control stack.
- **Integration role**
  - Behavioral regression guard for iwd’s OWE transition network selection and fallback logic under realistic multi-AP simulation.
- **Risks**
  - Heavy reliance on raw `vendor_elements` hex and AP runtime mutation; small encoding mistakes can silently change semantics.
  - Test assumptions depend on harness internals (`get_ordered_network`, storage format, exception types), so harness changes may break tests without iwd regressions.
  - Radio/signal ordering sensitivity can introduce flakiness if hwsim conditions vary.
- **Study notes**
  - Read `validate()` first; all scenarios route through it.
  - Group tests by expected outcome:
    - connect OWE (`hapd_owe`)
    - fallback open (`hapd_open`)
    - expected failure (`assertRaises(iwd.NotFoundEx)`).

## FILE: `sources/base-system/iwd/autotests/testOWE-transition/hw.conf`
- **Purpose**
  - Testbed topology definition for this autotest.
- **Important symbols/config**
  - `num_radios=5`: provisions five simulated radios.
  - `hwsim_medium=yes`: shared medium simulation enabled.
  - `start_iwd=0`: harness won’t auto-start iwd (test starts `IWD(True)` explicitly).
  - `HOSTAPD` mappings assign AP configs to `rad0..rad3`.
- **Dependencies**
  - Consumed by iwd autotest runner/harness and hwsim setup logic.
- **Integration role**
  - Binds AP config fixtures to deterministic radio identities used by tests and `Hwsim` rule targeting.
- **Risks**
  - Radio index drift or changed harness interpretation can invalidate assumptions in `connection_test.py` (especially signal-rule source selection).
- **Study notes**
  - Keep this aligned with AP fixture count and any code that assumes specific radio names/addresses.

## FILE: `sources/base-system/iwd/autotests/testOWE-transition/main.conf`
- **Purpose**
  - iwd runtime override for this test suite.
- **Important symbols/config**
  - `[Scan] DisableMacAddressRandomization=true`.
- **Dependencies**
  - Loaded by iwd during autotest run.
- **Integration role**
  - Stabilizes scan/association identity, making BSSID-based assertions deterministic.
- **Risks**
  - If removed, randomized MACs may break station-address checks against `hostapd list_sta()`.
- **Study notes**
  - This is a determinism control, not feature logic.

## FILE: `sources/base-system/iwd/autotests/testOWE-transition/ssidOWE-2.conf`
- **Purpose**
  - Secondary hidden OWE AP fixture for multi-network/multi-BSS scenarios.
- **Important symbols/config**
  - Hidden SSID: `ignore_broadcast_ssid=1`, `ssid=owe-hidden-2`.
  - OWE security: `wpa=2`, `wpa_key_mgmt=OWE`, `rsn_pairwise=CCMP`, `ieee80211w=1`.
  - Identity/channel: `bssid=...:f3:00`, `channel=1`.
  - `vendor_elements=...` carries transition mapping toward open SSID partner.
- **Dependencies**
  - Hostapd with OWE support; interpreted by tests that rewrite fields dynamically.
- **Integration role**
  - Provides second OWE endpoint to test chooser behavior when multiple transition pairs exist.
- **Risks**
  - Raw IE hex is brittle; mismatch vs open peer fixture changes expected roam/selection behavior.
- **Study notes**
  - Compare with `ssidOpen-2.conf`; they form a logical pair.

## FILE: `sources/base-system/iwd/autotests/testOWE-transition/ssidOWE.conf`
- **Purpose**
  - Primary hidden OWE AP fixture.
- **Important symbols/config**
  - Hidden OWE network (`ssid=owe-hidden`, `ignore_broadcast_ssid=1`).
  - OWE/RSN/MFP enabled (`wpa_key_mgmt=OWE`, `CCMP`, `ieee80211w=1`).
  - `vendor_elements=...` used instead of native hostapd `owe_transition_*` options (explicitly documented in comments).
- **Dependencies**
  - Hostapd behavior around OWE transition IE emission.
- **Integration role**
  - Main secure target for baseline transition success tests.
- **Risks**
  - Comment indicates hostapd limitation; test correctness depends on manual IE encoding workaround.
- **Study notes**
  - The commented `owe_transition_*` lines explain why this fixture uses vendor IE injection.

## FILE: `sources/base-system/iwd/autotests/testOWE-transition/ssidOpen-2.conf`
- **Purpose**
  - Secondary open AP fixture paired with `ssidOWE-2.conf`.
- **Important symbols/config**
  - Open network identity: `ssid=transition-2`, `bssid=...:f2:00`, `channel=1`.
  - `vendor_elements=...` advertises OWE hidden counterpart.
- **Dependencies**
  - Hostapd vendor element injection.
- **Integration role**
  - Enables multi-pair and alternative-candidate coverage.
- **Risks**
  - Incorrect transition IE content can convert tests from “OWE upgrade” to unintended open fallback.
- **Study notes**
  - Several tests dynamically rewrite this file’s live values to simulate alternate topology.

## FILE: `sources/base-system/iwd/autotests/testOWE-transition/ssidOpen.conf`
- **Purpose**
  - Primary open AP fixture paired with `ssidOWE.conf`.
- **Important symbols/config**
  - `ssid=transition`, `bssid=...:f0:00`, `channel=1`.
  - `vendor_elements=...` points to hidden OWE SSID.
  - Comments mirror hostapd limitation and manual IE approach.
- **Dependencies**
  - Hostapd runtime + iwd transition parser.
- **Integration role**
  - Entry network selected by scans; expected to trigger transition to OWE peer when valid.
- **Risks**
  - Any drift between this IE and OWE peer config directly affects primary success/fallback behavior across most tests.
- **Study notes**
  - This is the most frequently mutated fixture in negative/pathological test cases.

## FILE: `sources/base-system/iwd/autotests/testOWE-transition/transition.open`
- **Purpose**
  - Storage fixture used by `IWD.copy_to_storage('transition.open')` in autoconnect scenario.
- **Important symbols/config**
  - File content is empty in this snapshot.
- **Dependencies**
  - Meaning depends on iwd test harness/storage parser behavior.
- **Integration role**
  - Acts as a known-network seed artifact for `test_owe_transition_autoconnect`.
- **Risks**
  - Empty content is non-self-describing; if storage format validation tightens, this may stop functioning.
- **Study notes**
  - Confirm expected minimal profile semantics in `iwd` test utility code before modifying.

