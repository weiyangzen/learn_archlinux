# Research: sources/base-system/iwd/autotests/testSAE-AntiClogging/ssidSAE-Clogging.conf

Source group: `group-003439-b3a386e2bc9a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/iwd/autotests/testSAE-AntiClogging/clogging_test.py`

**Purpose**  
Validates iwd client behavior for SAE anti-clogging scenarios by connecting multiple stations to one SAE AP, including a variant with explicit H2E/group configuration.

**Important symbols / configuration**  
- `Test.validate_connection(wd)`: core flow used by both test cases.
- `PSKAgent(["secret123"] * 4)`: supplies credentials for four client devices.
- `wd.list_devices(4)`: requires exactly four test devices to participate.
- `get_ordered_network('ssidSAE-Clogging', full_scan=True)`: discovers target SSID.
- `NetworkType.psk` assertion: expects SAE network to appear under PSK type in iwd API.
- Async connect pattern: `connect(wait=False)` for all clients, then wait until each device is `DeviceState.connected`.
- `test_SAE_H2E_Group20`: mutates hostapd runtime settings (`sae_pwe=1`, `sae_groups=20`) before validation.
- `setUpClass`: creates `HostapdCLI(config='ssidSAE-Clogging.conf')`.
- `setUp`: `self.hostapd.default()` resets AP config per test.

**Dependencies**  
- Internal test utilities: `iwd`, `IWD`, `PSKAgent`, `NetworkType`, `HostapdCLI`.
- Python `unittest`.
- External runtime: hostapd control interface and iwd daemon orchestration.

**Integration role**  
Acts as the behavioral test driver for the test directory’s AP/client configs (`hw.conf`, `main.conf`, `ssidSAE-Clogging.conf`), enforcing multi-client connect/disconnect correctness under anti-clogging pressure.

**Risks / fragility**  
- Hard dependency on 4 devices and 5 radios testbed topology.
- Timing/event sensitivity (`wait_for_object_condition`, `"AP-ENABLED"`).
- `sys.path.append('../util')` couples test to repo-relative layout.
- Runtime AP mutation may leak between tests if reset fails (mitigated by `setUp` default reset).

**Study notes**  
- Good example of parallel client connection stress in iwd tests.
- Shows hostapd runtime reconfiguration path and iwd storage cleanup usage.

---

## FILE: `sources/base-system/iwd/autotests/testSAE-AntiClogging/hw.conf`

**Purpose**  
Declares hardware/simulation topology for this test suite.

**Important symbols / configuration**  
- `num_radios=5`: test expects five radios available.
- `start_iwd=0`: framework should not auto-start iwd.
- `[HOSTAPD] rad0=ssidSAE-Clogging.conf`: AP on radio 0 with provided hostapd config.

**Dependencies**  
- Consumed by iwd autotest harness.
- Tied to `ssidSAE-Clogging.conf` path/name.

**Integration role**  
Provides environment contract required by `clogging_test.py` (`list_devices(4)` implies one AP radio + four client radios).

**Risks / fragility**  
- Mismatch between declared radios and actual environment will fail test setup.
- Manual iwd lifecycle assumption (`start_iwd=0`) requires test code to instantiate iwd correctly.

**Study notes**  
- Confirms this is a multi-station contention test, not single-client connectivity.

---

## FILE: `sources/base-system/iwd/autotests/testSAE-AntiClogging/main.conf`

**Purpose**  
Overrides scan behavior for reliability in simulated hidden-network discovery.

**Important symbols / configuration**  
- `[Scan] DisableMacAddressRandomization=true`.

**Dependencies**  
- Consumed by iwd runtime/test harness config loading.

**Integration role**  
Stabilizes scan/discovery behavior for this test environment, reducing hwsim-related hidden-network issues.

**Risks / fragility**  
- Test behavior may diverge from production defaults where MAC randomization is enabled.
- Comment references hidden-network handling; actual SSID here is not explicitly hidden in provided AP config, so this may be broader test-suite defensive config.

**Study notes**  
- Useful clue that mac80211_hwsim can behave differently from real hardware for scan/discovery edge cases.

---

## FILE: `sources/base-system/iwd/autotests/testSAE-AntiClogging/ssidSAE-Clogging.conf`

**Purpose**  
Defines hostapd AP parameters for SAE anti-clogging testing.

**Important symbols / configuration**  
- `ssid=ssidSAE-Clogging`.
- WPA3-SAE setup: `wpa_key_mgmt=SAE`, `wpa_pairwise=CCMP`.
- Credential rule: `sae_password=secret123|mac=ff:ff:ff:ff:ff:ff`.
- Anti-clogging trigger: `sae_anti_clogging_threshold=2` (low threshold to force path under load).
- PMF required: `ieee80211w=2`.
- Default SAE params: `sae_pwe=0`, `sae_groups=19` (overridden in one test method to `1` and `20`).

**Dependencies**  
- Loaded by `HostapdCLI` via `setUpClass` and `hw.conf`.
- Credentials must match `PSKAgent` values in test code.

**Integration role**  
Serves as baseline AP profile; test script mutates select SAE parameters at runtime to cover variant behavior.

**Risks / fragility**  
- Very low anti-clogging threshold can increase timing sensitivity.
- Group/PWE compatibility depends on client and hostapd support.
- Strict PMF requirement may reject clients lacking mandatory management frame protection.

**Study notes**  
- Central file for understanding intended handshake stress conditions and SAE parameter coverage.

