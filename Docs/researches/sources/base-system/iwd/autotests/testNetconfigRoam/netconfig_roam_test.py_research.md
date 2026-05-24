# Research: sources/base-system/iwd/autotests/testNetconfigRoam/netconfig_roam_test.py

Source group: `group-003427-d1a850a472d3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/iwd/autotests/testNetconfigRoam/TestFT.psk`
- **Purpose:** IWD network profile credential used by the test client for SSID `TestFT`.
- **Important symbols/configuration:** `[Security] Passphrase=EasilyGuessedPassword`.
- **Dependencies:** Must match `wpa_passphrase` in both hostapd FT configs.
- **Integration role:** Seeded into IWD storage via `IWD.copy_to_storage('TestFT.psk')` in test setup so client can authenticate before/while roaming.
- **Risks:** Deliberately weak passphrase is test-only; accidental reuse outside test context would be insecure.
- **Study notes:** This file validates credential path + profile lookup, not security strength.

## FILE: `sources/base-system/iwd/autotests/testNetconfigRoam/ft-psk-ccmp-1.conf`
- **Purpose:** hostapd AP #1 config for FT-PSK roaming test on channel 1.
- **Important symbols/configuration:**  
  - `ssid=TestFT`, `wpa_key_mgmt=FT-PSK`, `wpa_pairwise=CCMP`, `ieee80211w=1`.  
  - FT domain setup: `mobility_domain=1234`, `r0kh`/`r1kh` keys, `r1_key_holder=120000000001`, `nas_identifier=dummy1`.  
  - Test-friendly FT behavior: `ft_psk_generate_local=1`, `pmk_r1_push=0`, `ft_over_ds=0`.  
  - Roam support signals: `rrm_neighbor_report=1`, `okc=1`, `ocv=1`.
- **Dependencies:** Paired with AP #2 config; keyholder IDs/MACs/keys must be mutually consistent across both files.
- **Integration role:** One side of the two-BSS FT environment used by Python test to force roam transitions.
- **Risks:** Misaligned FT key material or mobility domain across APs will cause roam/auth failures that may look like client bugs.
- **Study notes:** `ft_psk_generate_local=1` avoids external push/pull complexity and is central to this isolated autotest setup.

## FILE: `sources/base-system/iwd/autotests/testNetconfigRoam/ft-psk-ccmp-2.conf`
- **Purpose:** hostapd AP #2 counterpart for FT-PSK roaming test on channel 2.
- **Important symbols/configuration:** Mirrors AP #1 but with `r1_key_holder=120000000002`, `nas_identifier=dummy2`; same SSID/security/FT domain and key tables.
- **Dependencies:** Must stay synchronized with AP #1 on FT-sensitive fields (`mobility_domain`, `r0kh/r1kh`, passphrase, AKM/cipher).
- **Integration role:** Second roam target; initial stronger signal in setup causes first association here, then test flips signal rules to trigger repeated FT roams.
- **Risks:** Any drift from AP #1 reduces determinism and may break bidirectional roam loop.
- **Study notes:** Channel split (`1` vs `2`) helps emulate distinct BSSs while sharing one ESS (`TestFT`).

## FILE: `sources/base-system/iwd/autotests/testNetconfigRoam/hw.conf`
- **Purpose:** hwsim/runner environment definition for this autotest.
- **Important symbols/configuration:** `num_radios=3`, `start_iwd=0`, `hwsim_medium=yes`; hostapd mapping `rad0`/`rad1` to the two FT configs.
- **Dependencies:** Requires test harness support for `hwsim` and hostapd launcher semantics.
- **Integration role:** Binds virtual radios to AP configs and leaves IWD startup controlled by the test code (`wd = IWD(True)`).
- **Risks:** Wrong radio count or mapping can silently invalidate topology assumptions in `setUpClass`.
- **Study notes:** `hwsim_medium=yes` is key because test manipulates simulated signal propagation rules.

## FILE: `sources/base-system/iwd/autotests/testNetconfigRoam/main.conf`
- **Purpose:** IWD runtime config overrides for this scenario.
- **Important symbols/configuration:** `EnableNetworkConfiguration=true`, `RoamRetryInterval=1`.
- **Dependencies:** Consumed by IWD during test runtime.
- **Integration role:** Ensures netconfig path is active while roaming and retries are frequent, matching assertions about `"connecting (netconfig)"` state churn.
- **Risks:** Changing retry interval may alter event timing and make waits/assertions flaky.
- **Study notes:** This file is small but behavior-critical: test intent is specifically “roam before netconfig completion”.

## FILE: `sources/base-system/iwd/autotests/testNetconfigRoam/netconfig_roam_test.py`
- **Purpose:** End-to-end unittest verifying IWD DBus/device state behavior when FT roaming occurs before network configuration completes.
- **Important symbols/configuration:**  
  - Core test: `test_roam_before_netconfig`.  
  - APIs/classes: `IWD`, `DeviceState`, `Hwsim`, `HostapdCLI`.  
  - Event assertions: `"connecting (netconfig)"`, `"ft-roaming"`.  
  - Signal control via `hwsim.rules` (`-2000` vs `-8000`) to force roam direction flips.
- **Dependencies:**  
  - Local helper modules from `../util` (`iwd`, `hwsim`, `hostapd`, `testutil`).  
  - External tools via shell in `tearDown`: `ip link set`.  
  - Config assets: `TestFT.psk`, both `ft-psk-ccmp-*.conf`.
- **Integration role:** Orchestrates full test lifecycle: seed credentials, start APs, set FT neighbor grouping, manipulate RF conditions, assert state transitions, clean storage/environment.
- **Risks:**  
  - Event-timing sensitivity may cause flakes under slow environments.  
  - `os.system` teardown is not checked for failures.  
  - Hardcoded event strings tightly couple to IWD log/state text.
- **Study notes:** Key semantic check is that internal roaming occurs while DBus-visible state remains `DeviceState.connecting` until netconfig progress resumes, repeated across 5 roam cycles.

