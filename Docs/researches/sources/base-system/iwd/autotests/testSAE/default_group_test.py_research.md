# Research: sources/base-system/iwd/autotests/testSAE/default_group_test.py

Source group: `group-003438-20137c04482d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/iwd/autotests/testSAE/autoconnect_test.py`

- **Purpose**: Verifies SAE auto-connect behavior for normal SAE, H2E SAE, and H2E with password identifier profile data.
- **Important symbols/config**:
  - `validate_connection(wd, ssid)`: enables `device.autoconnect`, waits for connected state, validates selected network, disconnects.
  - `IWD.copy_to_storage(...)` loads profile variants into runtime storage.
  - `hostapd_h2e.set_value('sae_groups', '20')` forces ECC group for H2E cases.
- **Dependencies**: `iwd` test helpers (`IWD`, device/network APIs), `HostapdCLI`, Python `unittest`.
- **Integration role**: Exercises iwd + hostapd interop in simulated testbed, focused on profile-driven autoconnect path rather than explicit `connect()`.
- **Risks / weak points**:
  - Assumes `list_devices(1)[0]` exists and is the intended STA.
  - String-based wait conditions are brittle to API/state name changes.
  - No explicit cleanup of hostapd_h2e state besides per-test setup.
- **Study notes**: Good reference for minimal autoconnect test flow and H2E profile swapping.

---

## `sources/base-system/iwd/autotests/testSAE/connection_test.py`

- **Purpose**: Validates explicit SAE connection and confirms negotiated SAE group against AP station status.
- **Important symbols/config**:
  - `validate_connection(wd, ssid, hostapd, expected_group)` is core helper.
  - Registers `PSKAgent("secret123")`, performs scan (`full_scan=True`), connects asynchronously (`wait=False`), then checks `hostapd.sta_status(...)[ "sae_group" ]`.
  - Test matrix: classic SAE and H2E, each with group 19/20.
- **Dependencies**: `iwd` abstractions, `HostapdCLI`, `testutil` (`test_iface_operstate`, `test_ifaces_connected`).
- **Integration role**: Confirms both control-plane success (iwd connected) and data-plane/negotiation correctness (group actually used on AP side).
- **Risks / weak points**:
  - Fixed `wd.wait(2)` can be timing-sensitive.
  - Single-device assumption.
  - Disconnect before scan may hide pre-existing state issues.
- **Study notes**: Best file for understanding how SAE group validation is asserted end-to-end in this suite.

---

## `sources/base-system/iwd/autotests/testSAE/default_group_test.py`

- **Purpose**: Tests iwd default SAE group selection/retention behavior across reconnects and profile policies.
- **Important symbols/config**:
  - `validate_connection(..., rejected=False)` optionally waits for `ecc-group-rejected` event, then expects final connection with AP reporting group `19`.
  - Profiles used:
    - `ssidSAE.psk.default`
    - `ssidSAE.psk.default_group`
    - `ssidSAE-H2E.psk.default_group`
    - `ssidSAE.psk.most_secure`
  - `setUp()` enforces AP `sae_groups=19`, `sae_pwe=0`.
- **Dependencies**: `iwd`, `HostapdCLI`, `testutil`, `os`.
- **Integration role**: Verifies adaptive behavior after group rejection and whether learned/default-group preference persists across attempts.
- **Risks / weak points**:
  - Uses event name `"ecc-group-rejected"` and `event_ocurred` (note spelling in API call) which may be fragile.
  - Contains debug prints and `os.system("ls /tmp/iwd")` side-effect/noise.
  - Relies on sequential behavior assumptions across two connections.
- **Study notes**: Key place to study policy semantics: auto-selection vs explicit default-group configuration.

---

## `sources/base-system/iwd/autotests/testSAE/failure_test.py`

- **Purpose**: Negative-path coverage for SAE failures (bad passphrase, unsupported AP groups).
- **Important symbols/config**:
  - `validate_connection(wd, passphrase)` expects `network.connect()` to raise `iwd.FailedEx`.
  - `test_no_supported_groups` sets AP `sae_groups=21` before connect attempt.
- **Dependencies**: `iwd` (`FailedEx`, `PSKAgent`, network API), `HostapdCLI`.
- **Integration role**: Ensures iwd rejects failed SAE authentication/negotiation rather than falsely reporting connected.
- **Risks / weak points**:
  - `test_connection_success` name conflicts with expected failure behavior (likely misnamed).
  - No explicit wait for AP enabled event in tests.
  - `setUp` reinstantiates hostapd each test; lifecycle assumptions depend on helper behavior.
- **Study notes**: Use this to map exception behavior for failed connect calls.

---

## `sources/base-system/iwd/autotests/testSAE/hw.conf`

- **Purpose**: Testbed topology and service boot policy for this SAE suite.
- **Important symbols/config**:
  - `num_radios=3`
  - `start_iwd=0` (tests instantiate iwd manually)
  - `hwsim_medium=yes`
  - Hostapd mappings: `rad0=ssidSAE.conf`, `rad1=ssidSAE-H2E.conf`
- **Dependencies**: Harness that consumes `hw.conf` (hwsim + autotest runner).
- **Integration role**: Provides dual-AP setup (SAE + H2E) and multi-radio environment used by Python tests.
- **Risks / weak points**:
  - Implicit dependency on radio naming (`rad0`, `rad1`) matching test code.
  - `num_radios=3` may mask assumptions if only 2 are actively configured for AP.
- **Study notes**: Start here to understand physical/logical test environment assumptions.

---

## `sources/base-system/iwd/autotests/testSAE/main.conf`

- **Purpose**: iwd runtime overrides for stable SAE autotest behavior in hwsim.
- **Important symbols/config**:
  - `[Scan] DisableMacAddressRandomization=true` for hidden-network discovery reliability in simulated environment.
  - `[General] DisablePMKSA=true` to avoid PMKSA caching side effects.
- **Dependencies**: iwd config parser/runtime behavior.
- **Integration role**: Reduces nondeterminism and cache-driven shortcuts that could invalidate SAE flow assertions.
- **Risks / weak points**:
  - Diverges from production defaults; behavior may differ on real hardware or with PMKSA enabled.
- **Study notes**: Essential context when comparing test outcomes vs real deployments.

---

## `sources/base-system/iwd/autotests/testSAE/ssidSAE-H2E.conf`

- **Purpose**: hostapd config for SAE H2E-enabled AP variant.
- **Important symbols/config**:
  - `ssid=ssidSAE-H2E`
  - `wpa_key_mgmt=SAE`, `ieee80211w=2` (PMF required)
  - `sae_pwe=1` (H2E mode)
  - Two `sae_password` entries, including identifier form `withidentifier|id=myidentifier`
  - Default `sae_groups=19` (tests override to 20/19 as needed)
- **Dependencies**: hostapd SAE/H2E support.
- **Integration role**: Backing AP for H2E tests, including password-identifier interoperability coverage.
- **Risks / weak points**:
  - Multiple password lines can complicate auth path interpretation if test profile mismatches.
- **Study notes**: Useful specimen for H2E + password identifier configuration syntax.

---

## `sources/base-system/iwd/autotests/testSAE/ssidSAE.conf`

- **Purpose**: baseline hostapd config for non-H2E SAE AP.
- **Important symbols/config**:
  - `ssid=ssidSAE`
  - `wpa_key_mgmt=SAE`, `wpa_pairwise=CCMP`, `ieee80211w=2`
  - `sae_password=secret123`
  - `sae_groups=19`
  - `sae_pwe=0` (non-H2E)
- **Dependencies**: hostapd SAE support and PMF support.
- **Integration role**: Primary AP used by standard SAE tests and several negative/timeout cases.
- **Risks / weak points**:
  - Static defaults may hide issues with broader group/pwe combinations unless tests override.
- **Study notes**: Baseline comparison point against H2E config deltas.

---

## `sources/base-system/iwd/autotests/testSAE/timeout_test.py`

- **Purpose**: Validates SAE robustness when specific commit/confirm frames are intentionally not ACKed (simulated RF/driver anomalies).
- **Important symbols/config**:
  - `validate_connection`: registers `PSKAgent(["secret123", "secret123"])`, connects, expects eventual `DeviceState.connected`.
  - Uses `Hwsim` rule injection with frame match/prefix/offset and `drop_ack=True`.
  - `vendor_elements` hack forces group behavior so single-use match rule hits intended packet.
- **Dependencies**: `iwd`, `HostapdCLI`, `Hwsim`, test harness frame-rule support.
- **Integration role**: Fault-injection layer ensuring iwd/SAE state machine recovers and still establishes connection under ACK-loss scenarios.
- **Risks / weak points**:
  - Heavily timing/packet-layout dependent (`match_offset=26`, raw match bytes).
  - TODO notes acknowledge workaround and potential fragility.
  - Rule must match first relevant exchange; negotiation ordering changes can break test.
- **Study notes**: Most protocol-mechanics-heavy test here; useful for understanding failure-retry behavior under controlled MAC-layer perturbation.

