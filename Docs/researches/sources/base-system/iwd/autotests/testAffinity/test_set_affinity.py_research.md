# Research: sources/base-system/iwd/autotests/testAffinity/test_set_affinity.py

Source group: `group-003387-413773623f16`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/iwd/autotests/testAffinity/TestFT.psk`
- **Purpose**: IWD network profile used by the test station to join SSID `TestFT`.
- **Important symbols/config**: `[Security] Passphrase=EasilyGuessedPassword` must match hostapd `wpa_passphrase`.
- **Dependencies**: Consumed by `IWD.copy_to_storage('TestFT.psk')` in test setup.
- **Integration role**: Provides client-side credentials for FT-PSK roam scenarios.
- **Risks**: Intentionally weak passphrase; fine for tests, unsafe outside isolated CI/lab.
- **Study notes**: This file is the client-side counterpart to both AP configs; mismatch here causes all higher-level affinity assertions to fail early at connect time.

### `sources/base-system/iwd/autotests/testAffinity/ft-psk-ccmp-1.conf`
- **Purpose**: hostapd config for AP #1 in an FT-PSK roaming pair.
- **Important symbols/config**:
  - Identity/roam domain: `ssid=TestFT`, `mobility_domain=1234`, `r1_key_holder=120000000001`, `nas_identifier=dummy1`.
  - Security: `wpa=2`, `wpa_key_mgmt=FT-PSK`, `wpa_pairwise=CCMP`, `wpa_passphrase=EasilyGuessedPassword`.
  - FT key hierarchy: `r0kh`/`r1kh` entries define both APs and shared keys.
  - Test-runner convenience: `ft_psk_generate_local=1`, `pmk_r1_push=0`, `ft_over_ds=0`.
  - Roam-assist features: `rrm_neighbor_report=1`, `ocv=1`, `okc=1`.
- **Dependencies**: Requires hostapd FT support; paired with `ft-psk-ccmp-2.conf`; selected via `hw.conf`.
- **Integration role**: One side of two-BSS environment used to verify affinity suppression and critical-signal override behavior.
- **Risks**:
  - `ieee80211w=0` disables PMF; acceptable for test simplification but diverges from hardened deployments.
  - Static test keys and identifiers can hide interop issues seen with dynamic/real infra.
- **Study notes**: Comments indicate this config is tuned for isolated process-based tests (no FT key push/pull plumbing).

### `sources/base-system/iwd/autotests/testAffinity/ft-psk-ccmp-2.conf`
- **Purpose**: hostapd config for AP #2; symmetric peer for fast transition testing.
- **Important symbols/config**:
  - Distinguishers from AP #1: `channel=2`, `r1_key_holder=120000000002`, `nas_identifier=dummy2`.
  - Shared roam/security core remains identical: FT-PSK/CCMP, same SSID/passphrase/mobility domain, matching `r0kh`/`r1kh`.
- **Dependencies**: Must stay consistent with AP #1 for valid FT roam; launched as `rad1`.
- **Integration role**: Target BSS for roam events when signal on AP #1 is degraded.
- **Risks**: Any asymmetry in FT/keyholder tables across the two files causes roam/auth failures that may look like affinity logic bugs.
- **Study notes**: Treat both AP configs as one logical artifact; review diffs only for intended AP identity/channel changes.

### `sources/base-system/iwd/autotests/testAffinity/hw.conf`
- **Purpose**: Testbed orchestration config for radios and hostapd instances.
- **Important symbols/config**:
  - `[SETUP] num_radios=3`, `start_iwd=0`, `hwsim_medium=yes`.
  - `[HOSTAPD] rad0=ft-psk-ccmp-1.conf`, `rad1=ft-psk-ccmp-2.conf`.
- **Dependencies**: hwsim environment and test harness that maps `rad*` labels.
- **Integration role**: Binds AP configs to simulated radios; disables auto-IWD startup so test controls lifecycle explicitly.
- **Risks**: Radio count/order mismatches can silently break signal-rule targeting in Python setup.
- **Study notes**: `num_radios=3` suggests one extra radio (likely client side) beyond two AP radios.

### `sources/base-system/iwd/autotests/testAffinity/main.conf`
- **Purpose**: IWD runtime tuning for deterministic roaming behavior in this test suite.
- **Important symbols/config**:
  - `[Scan] DisableMacAddressRandomization=true` to stabilize scan identity/behavior.
  - `[General] RoamRetryInterval=1` to make roam retries quick and observable.
- **Dependencies**: Consumed by IWD process started by test harness.
- **Integration role**: Reduces nondeterminism and test latency for event-driven assertions (`roam-scan-triggered` etc.).
- **Risks**: Settings are test-optimized, not production-representative.
- **Study notes**: Short retry interval is key to making timeout-based assertions practical.

### `sources/base-system/iwd/autotests/testAffinity/test_set_affinity.py`
- **Purpose**: End-to-end autotest for IWD station `Affinities` behavior during FT roaming, including client disconnect/reconnect edge cases.
- **Important symbols/config**:
  - `AffinityClient(IWDDBusAbstract)`: separate DBus connection to set `Affinities` and test bus-lifetime semantics independently of main helper.
  - `connect()`: connects to `TestFT` via explicit BSSID and waits for connected state.
  - Core tests:
    - `test_set_affinity`: affinity suppresses roam scans; clearing affinity re-enables scans.
    - `test_roam_below_critical`: critical low signal overrides suppression.
    - `test_error_conditions`: validates disconnected-state and invalid-path errors.
    - `test_affinity_client_disconnect`: affinity tied to client lifetime; disconnect clears effect.
    - `test_affinity_client_reconnect_during_roam`: reconnect during ongoing roam; affinity reset after reconnect.
    - `test_cleanup_with_connected_client`: cleanup robustness when external client still connected.
    - `test_affinity_removed_after_roam`: affinity auto-cleared after successful roam.
  - Environment setup:
    - `IWD.copy_to_storage('TestFT.psk')`.
    - Two `HostapdCLI` APs grouped as neighbors.
    - `Hwsim` signal rules (`bss0_rule`, `bss1_rule`) used to force roam triggers.
- **Dependencies**:
  - Python modules: `dbus`, `unittest`, local harness modules (`iwd`, `hwsim`, `hostapd`, `config.ctx`).
  - System tools in teardown: `ip link`.
  - Hostapd and hwsim kernel support.
- **Integration role**: Validates policy layer (affinity gating) against actual roaming control path and FT connection transitions.
- **Risks**:
  - Event timing sensitivity (`wait_for_event`, timeout expectations) can cause flaky CI under load.
  - `os.system('ip link ...')` return values ignored; teardown failures may cascade.
  - State coupling across tests if class-level resources are partially torn down after failures.
- **Study notes**:
  - Test intent is strongly behavioral/event-driven rather than unit-level.
  - Affinity appears client-scoped and intentionally ephemeral across roam/reconnect paths; this is the key contract being exercised.

