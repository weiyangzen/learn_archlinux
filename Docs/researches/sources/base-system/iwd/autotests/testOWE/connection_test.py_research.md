# Research: sources/base-system/iwd/autotests/testOWE/connection_test.py

Source group: `group-003428-3c600d485a67`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/iwd/autotests/testOWE/connection_test.py`

**Purpose**
- End-to-end OWE (Opportunistic Wireless Encryption) functional tests for connect, roam/reassociate, and ECC group fallback behavior in IWD.

**Important symbols / behavior**
- `Test.test_connection_success`: connects to `ssidOWE` via explicit `bssid`, waits for `DeviceState.connected`, validates link state and peer connectivity, then disconnects.
- `Test.test_reassociate`: starts two APs, connects to AP0, roams to AP1 using `device.roam()`, waits for `roaming -> connected`, confirms AP1 got `AP-STA-CONNECTED`, verifies old AP link is gone.
- `Test.test_auto_default_group`: validates ECC group rejection event handling:
  - first connect expects `"ecc-group-rejected" == True` (initial mismatch/fallback path),
  - second connect expects no rejection (`False`) due to learned/default group use.
- `tearDownClass`: `IWD.clear_storage()` resets persisted state across class run.

**Dependencies**
- Local test utilities: `iwd`, `hostapd.HostapdCLI`, `testutil`.
- External environment assumptions: hwsim radios/AP configs defined in companion files; D-Bus state polling via `wait_for_object_condition` / `wait_for_object_change`.

**Integration role**
- Serves as core positive-path OWE regression coverage, especially roaming and ECC negotiation persistence/defaulting across reconnects.

**Risks / fragility**
- Timing-sensitive state transitions (`roaming`, `connected`) can be flaky under slow CI.
- Event-name coupling (`"ecc-group-rejected"`) is brittle if event strings change.
- Imports `NetworkType` but does not use it (minor hygiene issue).

**Study notes**
- Verify how `event_ocurred` is implemented (and spelling) in util layer.
- Correlate expected first/second-connect ECC behavior with AP `owe_groups` and IWD group selection policy docs.

---

## `sources/base-system/iwd/autotests/testOWE/hw.conf`

**Purpose**
- Declares hwsim testbed topology for OWE autotests.

**Important configuration**
- `[SETUP] num_radios=3`, `hwsim_medium=yes`.
- `[HOSTAPD] rad0=ssidOWE-1.conf`, `rad1=ssidOWE-2.conf`.

**Dependencies**
- Consumed by test harness that provisions radios and hostapd instances.
- References AP config files in same test directory.

**Integration role**
- Provides deterministic multi-radio environment needed for roaming and timeout scenarios.

**Risks**
- `num_radios=3` while only `rad0`/`rad1` are mapped in `[HOSTAPD]`; if harness assumptions differ, unused radio handling may vary.
- Any radio naming mismatch (`rad0`, `rad1`) breaks tests that fetch by name.

**Study notes**
- Confirm why third radio is required (reserved for DUT vs BSS radios, or legacy harness convention).

---

## `sources/base-system/iwd/autotests/testOWE/main.conf`

**Purpose**
- IWD runtime override for this suite.

**Important configuration**
- `[Scan] DisableMacAddressRandomization=true`.

**Dependencies**
- Consumed by IWD daemon during test execution.

**Integration role**
- Stabilizes scan/association identity to reduce nondeterminism in hwsim-based assertions.

**Risks**
- Test behavior may diverge from production defaults where MAC randomization is enabled.
- Could mask issues related to randomized-address association flows.

**Study notes**
- Check if any tests explicitly depend on fixed MAC beyond general stability.

---

## `sources/base-system/iwd/autotests/testOWE/ssidOWE-1.conf`

**Purpose**
- Hostapd config for first OWE AP (channel 1).

**Important configuration**
- `ssid=ssidOWE`, `wpa=2`, `wpa_key_mgmt=OWE`, `rsn_pairwise=CCMP`.
- `owe_groups=19` restricts ECC group to 19.

**Dependencies**
- Used by `HostapdCLI(config='ssidOWE-1.conf')` and harness mapping in `hw.conf`.

**Integration role**
- Baseline AP for initial connection and ECC group negotiation tests.

**Risks**
- Single allowed group may expose compatibility edge cases; intentional for test, but brittle if defaults/policy change.
- Channel-specific assumptions can conflict with shared CI environments.

**Study notes**
- Group 19 setting is central to `test_auto_default_group` expectations; compare with client offered group list/order.

---

## `sources/base-system/iwd/autotests/testOWE/ssidOWE-2.conf`

**Purpose**
- Second hostapd OWE AP config for roaming target (channel 2).

**Important configuration**
- Same security profile as AP1 (`OWE`, `CCMP`, `owe_groups=19`), different `channel=2`.

**Dependencies**
- Used by `HostapdCLI(config='ssidOWE-2.conf')`; mapped to `rad1` in `hw.conf`.

**Integration role**
- Provides same-SSID different-BSSID target for roam/reassociation testing.

**Risks**
- If AP profiles drift between `ssidOWE-1.conf` and `ssidOWE-2.conf`, roam assertions may fail for non-roaming reasons.
- Same SSID on separate channels depends on correct hwsim medium behavior.

**Study notes**
- Keep configs intentionally parallel except roaming-relevant differences (BSSID/channel).

---

## `sources/base-system/iwd/autotests/testOWE/timeout_test.py`

**Purpose**
- Negative-path timeout tests for OWE connect flow by packet dropping via hwsim rules.

**Important symbols / behavior**
- Creates `Hwsim`, gets `rad0`/`rad1`, acquires ordered network for `ssidOWE`.
- Asserts `ordered_network.type == NetworkType.open` (OWE appears as open network type at scan-selection layer).
- Installs two drop rules (`bidirectional=True`, `drop=True`) by source address:
  - `prefix='b0'`: tests authenticate timeout path.
  - then `prefix='00'`: tests association timeout path.
- Expects `ordered_network.network_object.connect()` to raise `iwd.FailedEx` in both cases.
- `tearDown` clears all hwsim rules after each test.
- `tearDownClass` clears IWD storage.

**Dependencies**
- `iwd`, `testutil` (imported but unused here), `hostapd` (imported but unused directly), `Hwsim`.

**Integration role**
- Complements positive tests with explicit failure-mode validation for connect timeout handling.

**Risks / fragility**
- Prefix-based frame matching (`'b0'`, `'00'`) is low-level and potentially sensitive to frame format/driver changes.
- Broad rule deletion in `tearDown` assumes isolated test environment; could interfere if rules are shared unexpectedly.
- Unused imports may indicate stale code paths.

**Study notes**
- Trace how hwsim `prefix` matches frame bytes to ensure authenticate/associate mapping is still valid.
- Confirm expected exception type (`FailedEx`) remains stable for timeout classes.

