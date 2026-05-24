# Research: sources/base-system/iwd/autotests/testPSK-roam/disconnect_during_handshake_test.py

Source group: `group-003433-e6516a243ac1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/iwd/autotests/testPSK-roam/TestFT.psk`
- **Purpose:** IWD network profile used by roam tests to authenticate to SSID `TestFT` with PSK.
- **Important config:** `Passphrase=EasilyGuessedPassword`, `AutoConnect=False` (tests control connection/roam timing explicitly).
- **Dependencies:** Loaded by `IWD.copy_to_storage('TestFT.psk')` in test setup.
- **Integration role:** Shared credential anchor across all FT-PSK roam scenarios.
- **Risks:** Hardcoded weak passphrase is intentional for testability but unsuitable outside test fixtures.
- **Study notes:** `AutoConnect=False` prevents background auto-join from hiding roam-state transitions.

### `sources/base-system/iwd/autotests/testPSK-roam/chan_switch_test.py`
- **Purpose:** Verifies behavior when FT roam is attempted while target AP is in channel switch (CSA); expects temporary disconnect then recovery.
- **Important symbols/config:** `kernel_is_newer(min_version="6.8")` gate; `device.roam(...)`; waits for `ft-authenticating`, `ft-roaming`, then state transitions `connected -> disconnected -> connected`.
- **Dependencies:** `iwd` test API (`IWD`, `NetworkType`), `HostapdCLI`, `packaging.version`, `testutil`; hostapd configs `ft-psk-ccmp-{1,2,3}.conf`.
- **Integration role:** Regression coverage for kernel+iwd interaction during CSA rejection path.
- **Risks:** Version parsing only uses major.minor from `uname -r`; distro kernels with backports may behave differently than version gate implies.
- **Study notes:** Third AP is instantiated then disabled to keep neighbor table topology while reducing active candidates.

### `sources/base-system/iwd/autotests/testPSK-roam/connection_test.py`
- **Purpose:** Main “happy-path + variants” FT roam suite: normal FT, FT-over-DS, non-FT reassociation path, packet-loss-triggered roam.
- **Important symbols/config:** `validate_connection(...)` orchestrates connect→roam to BSS1→rekey→roam back→deauth; hwsim rules `rule0/1/2` inject RF/pkt conditions; checks avoid transient `disconnected/autoconnect/connecting`.
- **Dependencies:** `iwd` (`IWD`, `NetworkType`), `Hwsim`, `HostapdCLI`, `testutil`.
- **Integration role:** Core behavioral contract for roam state machine and hostapd interoperability.
- **Risks:** Timing/event-order sensitivity can cause flaky failures; reloading hostapd mid-test (`set_value` + `reload`) can shift event timing.
- **Study notes:** Packet-loss case uses dropped data frames plus signal shaping to force beacon-loss roam trigger.

### `sources/base-system/iwd/autotests/testPSK-roam/disconnect_during_handshake_test.py`
- **Purpose:** Ensures deauth during roam handshake leads to clean transition to `disconnected`.
- **Important symbols/config:** Enables frame-drop rule, starts roam, waits `handshake-started`, AP sends `deauthenticate(... reason=15, test=1)`, expects `roaming -> disconnected`.
- **Dependencies:** `iwd`, `Hwsim`, `HostapdCLI`, `testutil`; hostapd switched to `WPA-PSK` (non-FT) in test method.
- **Integration role:** Negative-path coverage for handshake interruption robustness.
- **Risks:** Uses event sequencing (`clear_events` then wait) that can race on slow/fast environments.
- **Study notes:** `rule0` drops frames by destination MAC/prefix and is central to forcing the edge condition.

### `sources/base-system/iwd/autotests/testPSK-roam/failed_roam_test.py`
- **Purpose:** Comprehensive FT failure-mode matrix: auth drop, assoc timeout, fallback-to-reassoc, retry-FT to alternate candidate, deauth-before-assoc.
- **Important symbols/config:** Helper `connect`/`verify_roam`; multiple hwsim rules (`rule0..rule3`, `assoc_rule`, `rule_bss*`) manipulate management frame delivery and signal ranking; key events `ft-roam-failed`, `ft-fallback-to-reassoc`, `ft-authenticating`, `ft-roaming`.
- **Dependencies:** `iwd` (`DeviceState`), `Hwsim`, `HostapdCLI`, `testutil`.
- **Integration role:** High-value resilience coverage for roam candidate ranking and fallback logic.
- **Risks:** Complex rule interactions increase nondeterminism risk; comments mention expected ranking behavior that may shift if scoring heuristics change.
- **Study notes:** `ft_psk_generate_local=0` on one AP is used to induce Invalid PMKID FT failure without changing SSID/PSK.

### `sources/base-system/iwd/autotests/testPSK-roam/ft-psk-ccmp-1.conf`
- **Purpose:** Hostapd AP config for BSS1 in FT-PSK test domain.
- **Important config:** `wpa_key_mgmt=FT-PSK`, `mobility_domain=1234`, `r0kh/r1kh` key holder mapping, `ft_psk_generate_local=1`, `rrm_neighbor_report=1`, `ocv=1`, `ft_over_ds=0`.
- **Dependencies:** Consumed by `HostapdCLI(config=...)`; paired with matching BSS configs.
- **Integration role:** Defines one roaming endpoint with shared FT trust/keying.
- **Risks:** Security relaxations (`ieee80211w=0`) are test-oriented; mismatch in KH tuples across files would break FT.
- **Study notes:** Local FT response generation avoids bridge/push/pull complexity in per-process test AP setup.

### `sources/base-system/iwd/autotests/testPSK-roam/ft-psk-ccmp-2.conf`
- **Purpose:** Second AP config for same FT mobility domain.
- **Important config:** Mirrors file 1 with AP identity changes (`r1_key_holder`, `nas_identifier`); same PSK/FT/OCV/neighbor capabilities.
- **Dependencies:** Used as target/source AP in most roam transitions.
- **Integration role:** Primary roam counterpart to `ft-psk-ccmp-1.conf`.
- **Risks:** If identity/key-holder values diverge from r0kh/r1kh map expectations, roam fails in opaque ways.
- **Study notes:** Kept almost identical intentionally to isolate roam behavior from config drift.

### `sources/base-system/iwd/autotests/testPSK-roam/ft-psk-ccmp-3.conf`
- **Purpose:** Third AP profile used for alternate-candidate and fallback tests; often disabled in simpler scenarios.
- **Important config:** Same FT domain/PSK settings as others.
- **Dependencies:** Instantiated in suites that need >2 candidates (`failed_roam_test`, `chan_switch_test`, etc.).
- **Integration role:** Enables ranking/fallback behavior validation when first roam target fails.
- **Risks:** Duplicate `nas_identifier`/`r1_key_holder` with file 2 can be confusing when debugging logs.
- **Study notes:** Often created then disabled to preserve topology assumptions in neighbor-group logic.

### `sources/base-system/iwd/autotests/testPSK-roam/hw.conf`
- **Purpose:** Testbed wiring for hwsim/hostapd environment.
- **Important config:** `num_radios=4`, `start_iwd=0`, `hwsim_medium=yes`; maps `rad0..rad2` to the three FT hostapd configs.
- **Dependencies:** Autotest harness reads this to spawn radios/APs.
- **Integration role:** Establishes deterministic multi-radio lab needed by roaming tests.
- **Risks:** Radio index assumptions (`rad0`, `rad1`, etc.) are baked into Python tests and hwsim rules.
- **Study notes:** `start_iwd=0` implies tests explicitly launch IWD instances themselves.

### `sources/base-system/iwd/autotests/testPSK-roam/main.conf`
- **Purpose:** IWD runtime tuning for this test directory.
- **Important config:** `DisableMacAddressRandomization=true`, `RoamRetryInterval=1`, `ManagementFrameProtection=0`.
- **Dependencies:** Applied by test harness when running this suite.
- **Integration role:** Reduces nondeterminism (stable MAC identity) and accelerates roam retry timings.
- **Risks:** `ManagementFrameProtection=0` weakens security model, but needed for targeted handshake/disconnect scenarios.
- **Study notes:** Explicitly documented as needed for `disconnect_during_handshake_test`.

### `sources/base-system/iwd/autotests/testPSK-roam/roam_ap_disconnect_test.py`
- **Purpose:** Regression test for crash scenario: repeated roam scans plus AP disconnect should not crash IWD scan-result handling.
- **Important symbols/config:** Waits for `roam-scan-triggered` and `no-roam-candidates`, then disables AP and expects clean transition to `disconnected`; two variants with/without neighbor reports.
- **Dependencies:** `iwd`, `Hwsim`, `HostapdCLI`; signal-degrading hwsim rules keep candidates weak.
- **Integration role:** Stability test around scan/roam/disconnect race conditions.
- **Risks:** Event timeout dependence may be flaky under load; deliberately disabling OCV/MFP (`set_value('ocv','0')`, `ieee80211w=0`) changes security posture for test.
- **Study notes:** `setUp` reloads AP each test to recover from prior `disable()` and keep cases independent.

