# Research: sources/base-system/iwd/autotests/testHiddenNetworks/connect_after_hidden_connect_test.py

Source group: `group-003418-a13dac681bd6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/iwd/autotests/testHiddenNetworks/connect_after_hidden_connect_test.py`
- **Purpose:** Regression test for a reported memory-leak path: calling `connect_hidden_network_async(...)` and then a normal `connect()` in close sequence.
- **Important symbols/config:** `TestConnectionAfterHiddenNetwork`, callback flags (`_done`, `_ex`), `_success/_failure` handlers, `IWD(True)`, `PSKAgent("secret123")`, `wait_for_object_condition(...)`.
- **Dependencies:** `iwd` test utilities, D-Bus-driven `IWD`/device objects, `HostapdCLI`, `testutil.test_iface_operstate`, `time`.
- **Integration role:** Validates state-machine stability across hidden-connect attempt + regular connect/disconnect lifecycle; setup disables overlapping AP configs to isolate scenario.
- **Risks:** Busy-wait loop (`while not _done`) has no timeout; async hidden-connect result is accepted if error is `net.connman.iwd.Failed`, so some failures are intentionally tolerated.
- **Study notes:** Focus on ordering: async hidden request starts first, then open network connect is forced; this is likely targeting cleanup paths in iwd internals.

## FILE: `sources/base-system/iwd/autotests/testHiddenNetworks/exceptions_test.py`
- **Purpose:** Negative-path coverage for hidden-network API exceptions.
- **Important symbols/config:** `TestHiddenNetworks.validate(...)` cases for `NotFoundEx`, `ServiceSetOverlapEx`, `NotHiddenEx`, `AlreadyProvisionedEx`.
- **Dependencies:** `validation.py` helper class, `iwd` exception types, `IWD.copy_to_storage(...)`, `HostapdCLI`.
- **Integration role:** Ensures contract-level error signaling is stable when hidden-network assumptions are violated.
- **Risks:** Relies on AP topology and storage precondition (`ssidAlreadyKnown.open`) being exact; environment drift can flip expected exception type.
- **Study notes:** The `NotHiddenEx` path uses `wait_periodic_scan=True` to force scan timing before manual hidden connect.

## FILE: `sources/base-system/iwd/autotests/testHiddenNetworks/hw.conf`
- **Purpose:** Testbed topology definition for hwsim/hostapd radios.
- **Important symbols/config:** `num_radios=7`, `start_iwd=0`, `rad0..rad5` mapped to specific hostapd configs.
- **Dependencies:** Harness parser for `[SETUP]`/`[HOSTAPD]`; external AP config files.
- **Integration role:** Provides deterministic multi-SSID environment for hidden/open/overlap scenarios.
- **Risks:** `num_radios=7` but only `rad0..rad5` listed; may depend on harness defaults for unused radios.
- **Study notes:** Co-channel setup (`channel=1` everywhere) intentionally creates overlap pressure.

## FILE: `sources/base-system/iwd/autotests/testHiddenNetworks/main.conf`
- **Purpose:** Per-test iwd runtime override.
- **Important symbols/config:** `[Scan] DisableMacAddressRandomization=true`.
- **Dependencies:** iwd config loader for test runtime.
- **Integration role:** Stabilizes hidden-network discovery under `mac80211_hwsim` where randomized MAC scanning is unreliable.
- **Risks:** Test behavior diverges from privacy-default production behavior; may mask randomization-related regressions.
- **Study notes:** Comment explains this is a simulation workaround, not a feature preference.

## FILE: `sources/base-system/iwd/autotests/testHiddenNetworks/open_network_test.py`
- **Purpose:** Positive-path hidden open-network connection tests (manual connect + autoconnect).
- **Important symbols/config:** `tca.validate('ssidHiddenOpen', False)` and `tca.validate('ssidHiddenOpen', True)`.
- **Dependencies:** `validation.TestHiddenNetworks`, `HostapdCLI`, iwd harness.
- **Integration role:** Confirms hidden SSID without WPA credentials can connect in both workflows.
- **Risks:** No explicit timeout handling in this file; depends on helper waits and AP disable list correctness.
- **Study notes:** Setup disables all unrelated APs to avoid ambiguity and ensure single-target hidden-open behavior.

## FILE: `sources/base-system/iwd/autotests/testHiddenNetworks/ssidAlreadyKnown.open`
- **Purpose:** Storage fixture placeholder for a pre-provisioned open network profile.
- **Important symbols/config:** File content is empty in snippet; significance is filename and presence.
- **Dependencies:** `IWD.copy_to_storage('ssidAlreadyKnown.open')`.
- **Integration role:** Triggers “already provisioned” test state in `exceptions_test.py`.
- **Risks:** If harness expects structured content, emptiness could be format-fragile; currently tests imply filename-based provisioning behavior is sufficient.
- **Study notes:** Verify in broader repo how `.open` files are parsed to confirm whether content is ignored or defaulted.

## FILE: `sources/base-system/iwd/autotests/testHiddenNetworks/ssidHiddenOpen.conf`
- **Purpose:** Hostapd config for hidden, open SSID.
- **Important symbols/config:** `ssid=ssidHiddenOpen`, `ignore_broadcast_ssid=1`, `hw_mode=g`, `channel=1`.
- **Dependencies:** hostapd runtime.
- **Integration role:** Source AP for hidden open-network test cases.
- **Risks:** 2.4 GHz/channel 1 shared with others can introduce contention side effects.
- **Study notes:** Hidden behavior is controlled solely via `ignore_broadcast_ssid`.

## FILE: `sources/base-system/iwd/autotests/testHiddenNetworks/ssidHiddenWPA.conf`
- **Purpose:** Hostapd config for hidden WPA network.
- **Important symbols/config:** `ssid=ssidHiddenWPA`, `wpa=1`, `wpa_pairwise=TKIP`, `wpa_passphrase=secret123`, `ignore_broadcast_ssid=1`.
- **Dependencies:** hostapd WPA support; matching PSK agent in tests.
- **Integration role:** Credential-requiring hidden network for positive and mixed-path scenarios.
- **Risks:** Uses legacy `TKIP`; modern-only environments may treat this differently.
- **Study notes:** Passphrase aligns with `PSKAgent("secret123")` and list-based agent in helper.

## FILE: `sources/base-system/iwd/autotests/testHiddenNetworks/ssidOpen.conf`
- **Purpose:** Baseline visible/open AP config.
- **Important symbols/config:** `ssid=ssidOpen`, no WPA/hidden flags.
- **Dependencies:** hostapd runtime.
- **Integration role:** Used as control network and in mixed connect ordering (`connect_after_hidden_connect_test.py`).
- **Risks:** Same channel as others can affect scan ordering.
- **Study notes:** Acts as deterministic visible target when hidden connect path is exercised.

## FILE: `sources/base-system/iwd/autotests/testHiddenNetworks/ssidOverlap1.conf`
- **Purpose:** First AP in overlapping-SSID pair (open hidden).
- **Important symbols/config:** `ssid=ssidOverlap`, `ignore_broadcast_ssid=1`, no WPA.
- **Dependencies:** hostapd runtime.
- **Integration role:** Creates ambiguity for `ServiceSetOverlapEx` validation.
- **Risks:** Overlap semantics depend on iwd’s conflict detection policy.
- **Study notes:** Must be paired with `ssidOverlap2.conf` to trigger intended exception path.

## FILE: `sources/base-system/iwd/autotests/testHiddenNetworks/ssidOverlap2.conf`
- **Purpose:** Second AP in overlapping-SSID pair (WPA hidden).
- **Important symbols/config:** Same SSID `ssidOverlap` plus `wpa=1`, `wpa_pairwise=TKIP`, `wpa_passphrase=secret123`, hidden flag.
- **Dependencies:** hostapd WPA support.
- **Integration role:** Introduces security-profile mismatch under same SSID for overlap exception testing.
- **Risks:** Same SSID with mixed security can produce nondeterministic client behavior if overlap checks regress.
- **Study notes:** Critical for distinguishing “not found” vs “overlap” error behavior.

## FILE: `sources/base-system/iwd/autotests/testHiddenNetworks/ssidSomeHidden.conf`
- **Purpose:** Hidden WPA AP used in async-hidden-connect regression test.
- **Important symbols/config:** `ssid=ssidSomeHidden`, WPA TKIP with passphrase `secret123`, hidden flag.
- **Dependencies:** hostapd WPA support; test PSK agent.
- **Integration role:** Target of `connect_hidden_network_async(...)` while another connect is attempted.
- **Risks:** Legacy cipher and co-channel setup may influence timing-sensitive behavior.
- **Study notes:** Likely chosen to force auth path work before eventual connection to another network.

## FILE: `sources/base-system/iwd/autotests/testHiddenNetworks/validation.py`
- **Purpose:** Shared validation harness for hidden-network tests (manual connect and autoconnect flows).
- **Important symbols/config:** `TestHiddenNetworks` methods: `check_connect_hidden_network`, `check_autoconnect_hidden_network`, `validate_connection`, `validate`; optional PSK agent registration; `device.autoconnect` toggling.
- **Dependencies:** `iwd` classes/exceptions, D-Bus object conditions, `PSKAgent`, `NetworkType` import (appears unused in snippet).
- **Integration role:** Centralizes repetitive sequencing/wait logic across `open_network_test.py`, `wpa_network_test.py`, and `exceptions_test.py`.
- **Risks:** Some branches depend on scan timing (`wait_periodic_scan`), which can be flaky; helper owns disconnect behavior only in autoconnect-success path.
- **Study notes:** `autoconnect=True` path does not explicitly initiate connect; it validates that background logic reaches connected state.

## FILE: `sources/base-system/iwd/autotests/testHiddenNetworks/wpa_network_test.py`
- **Purpose:** Positive-path hidden WPA tests for manual connect and autoconnect.
- **Important symbols/config:** `tca.validate('ssidHiddenWPA', False, None, True)` and `(..., True, None, True)`; `use_agent=True`.
- **Dependencies:** `validation.TestHiddenNetworks`, `PSKAgent` usage via helper, `HostapdCLI`.
- **Integration role:** Verifies credentialed hidden-network behavior under both connection modes.
- **Risks:** Depends on PSK agent lifecycle correctness and AP isolation list.
- **Study notes:** Mirrors `open_network_test.py` structure but exercises auth path, making it a key complement in coverage.

