# Research: sources/base-system/iwd/autotests/testSAE-roam/connection_test.py

Source group: `group-003440-1168ab46d8fc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/iwd/autotests/testSAE-roam/TestFT.psk`
- **Purpose**: Client-side iwd network profile used by tests to authenticate to SSID `TestFT`.
- **Important configuration**:
  - `[Security] Passphrase=EasilyGuessedPassword`: PSK used by client.
  - `[Settings] AutoConnect=False`: prevents background auto-join so tests control connect/roam timing explicitly.
- **Dependencies**: Must match AP-side credentials in `ft-psk-3.conf` / `ft-sae-*.conf` and is staged via `IWD.copy_to_storage('TestFT.psk')`.
- **Integration role**: Baseline credential artifact consumed by `connection_test.py` during explicit `connect_bssid()` and roam flows.
- **Risks**:
  - Hardcoded weak passphrase is intentional for tests but unsafe if reused outside lab.
  - Credential mismatch with hostapd configs will cause false-negative roam/auth failures.
- **Study notes**: This file is intentionally minimal; test behavior control is mostly in Python and hostapd configs.

## FILE: `sources/base-system/iwd/autotests/testSAE-roam/connection_test.py`
- **Purpose**: End-to-end autotest for iwd roaming behavior across SAE/FT-SAE/FT-PSK APs, including PMKSA cache reuse checks.
- **Important symbols / logic**:
  - `connect(...)`: scans, connects to explicit BSSID, asserts station appears on expected AP only, validates iface state/link.
  - `roam(...)`: forces roam to target BSSID and asserts state transition `roaming -> connected` without intermediate disconnect flow.
  - `validate_connection(...)`: shared scenario runner; checks whether `sae_group` appears in station status to infer PMKSA usage.
  - Test cases:
    - `test_ft_roam_success`, `test_ft_roam_pmksa`, `test_ft_roam_with_pmksa`
    - `test_reassociate_roam_success`, `test_reassociate_roam_pmksa`
  - `setUpClass`: creates 3 `HostapdCLI` instances, pins BSS MACs, groups neighbors, copies PSK profile.
  - `tearDown`: bounces AP interfaces down/up to reset state between tests.
- **Dependencies**:
  - Internal test libs: `iwd`, `hostapd`, `testutil`, `config.ctx`.
  - External runtime: hostapd control sockets/events, Linux networking tools (`ip`), iwd daemon behavior.
- **Integration role**: Orchestrator tying hw/config files to runtime assertions about roam correctness and cache semantics.
- **Risks**:
  - Timing/race sensitivity (`wait_for_event`, `wait_for_object_change`, fixed `wd.wait(5)`).
  - `sae_group` key presence as PMKSA proxy is implementation-coupled; upstream hostapd output changes could break assertions.
  - `os.system` teardown lacks error handling.
- **Study notes**:
  - Mixed key-management reconfiguration per test (`set_value('wpa_key_mgmt', ...)`) is central to coverage breadth.
  - Distinguishes FT roam path from non-FT reassociation roam by `ft` flag in `validate_connection`.

## FILE: `sources/base-system/iwd/autotests/testSAE-roam/ft-psk-3.conf`
- **Purpose**: Third AP config using `FT-PSK` for roaming matrix where first two APs are SAE/FT-SAE.
- **Important configuration**:
  - RF/SSID: `hw_mode=g`, `channel=1`, `ssid=TestFT`.
  - Security: `wpa=2`, `wpa_key_mgmt=FT-PSK`, `wpa_passphrase=...`, `ieee80211w=2`.
  - FT mobility: `mobility_domain=1234`, `r0kh`/`r1kh` entries for all 3 AP identities, `reassociation_deadline=60000`.
  - PMK/cache behavior: `disable_pmksa_caching=0`, `okc=1`, `pmk_r1_push=0`.
  - Neighbor/reporting: `rrm_neighbor_report=1`, AP table limits.
- **Dependencies**:
  - Must align with other AP configs on mobility domain and key hierarchy material.
  - Controlled by `HostapdCLI(config='ft-psk-3.conf')`.
- **Integration role**: Provides target AP for FT transitions from SAE APs and PMKSA/OKC behavior validation.
- **Risks**:
  - Shared/static R0KH/R1KH keys are test-only and insecure in production.
  - Channel overlap with AP1 (`channel=1`) may affect reproducibility depending on RF environment.
- **Study notes**: Commented `ft_psk_generate_local` suggests test runner intentionally avoids bridge-dependent setup.

## FILE: `sources/base-system/iwd/autotests/testSAE-roam/ft-sae-1.conf`
- **Purpose**: Primary AP config for initial association and FT-SAE roam source.
- **Important configuration**:
  - `wpa_key_mgmt=FT-SAE SAE`: supports both, enabling FT while still allowing SAE.
  - `sae_password=...|mac=ff:ff:ff:ff:ff:ff`: wildcard SAE credential.
  - FT/common params mirror AP2/AP3: `mobility_domain`, `r0kh`/`r1kh`, `pmk_r1_push=0`, `ft_over_ds=0`, `rrm_neighbor_report=1`.
- **Dependencies**:
  - Symmetric FT key-holder and neighbor data across all AP configs.
  - Runtime mutation in tests via `set_value('wpa_key_mgmt', ...)`.
- **Integration role**: Baseline AP for first connect and one endpoint in back-and-forth roam tests.
- **Risks**:
  - If AP configs drift (IDs/keys/domain), roam failures may look like iwd regressions but are config errors.
- **Study notes**: `ieee80211w=2` enforces PMF; this may intentionally raise security baseline for SAE-related paths.

## FILE: `sources/base-system/iwd/autotests/testSAE-roam/ft-sae-2.conf`
- **Purpose**: Secondary SAE/FT-SAE AP, primarily roam target from AP1.
- **Important configuration**:
  - Same security/FT settings as AP1, with distinct identity:
    - `channel=2`
    - `r1_key_holder=120000000002`
    - `nas_identifier=dummy2`
- **Dependencies**:
  - Must remain consistent with AP1/AP3 for mobility domain and key material.
- **Integration role**: Enables deterministic inter-AP roam path and neighbor-based FT operation.
- **Risks**:
  - Any mismatch in `nas_identifier`/key-holder mapping vs `r0kh`/`r1kh` tables can break FT handshake.
- **Study notes**: Channel separation from AP1 (1 vs 2) helps roam triggering while keeping same SSID/security domain.

## FILE: `sources/base-system/iwd/autotests/testSAE-roam/hw.conf`
- **Purpose**: Test harness hardware/topology declaration.
- **Important configuration**:
  - `num_radios=4`: expected radio resources.
  - `start_iwd=0`: harness should not auto-start iwd (test controls daemon lifecycle via `IWD(True)`).
  - Hostapd mapping:
    - `rad0=ft-sae-1.conf`
    - `rad1=ft-sae-2.conf`
    - `rad2=ft-psk-3.conf`
- **Dependencies**: Consumed by autotest infrastructure to launch hostapd instances on specific radios.
- **Integration role**: Binds logical AP configs to physical/virtual radios used in the roam scenario.
- **Risks**:
  - Environment with fewer/mismatched radios will fail before functional assertions.
- **Study notes**: `rad3` unused despite `num_radios=4`, likely reserving one radio for DUT/client side.

## FILE: `sources/base-system/iwd/autotests/testSAE-roam/main.conf`
- **Purpose**: iwd runtime tweak for deterministic test behavior.
- **Important configuration**:
  - `[Scan] DisableMacAddressRandomization=true`: disables randomized scan MAC.
- **Dependencies**: Must be loaded by iwd test instance.
- **Integration role**: Reduces variability in AP/client interaction and event matching across scans/roams.
- **Risks**:
  - If ignored by runtime/environment, scan/association behavior may still vary and increase flakiness.
- **Study notes**: This complements explicit BSSID connect/roam control in Python to keep state transitions reproducible.

