# Research: sources/base-system/iwd/autotests/testAddressRandomization/connection_test.py

Source group: `group-003386-1bb6d8b4f693`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/iwd/autotests/testAddressRandomization/connection_test.py`
- **Purpose:** End-to-end autotest for iwd MAC address behavior across three modes: per-network deterministic randomization, fully random per connection, and explicit override.
- **Important symbols/configuration:**
  - `Test.try_connection(wd)`: connects to `ssidCCMP`, validates link state, disconnects, returns runtime `device.address`.
  - `test_connection_success()`: swaps PSK profile files via `IWD.copy_to_storage(...)` and asserts address semantics (`!=`, `==`, fixed override).
  - Uses conditions like `'not obj.connected'` and `'obj.state == DeviceState.connected'` for async state waits.
- **Dependencies:** `iwd` test utility module (`IWD`, `NetworkType`), `testutil` link checks, configured AP/profile files in same test directory.
- **Integration role:** Central orchestrator tying daemon config + profile settings + hostapd test AP into one behavioral validation.
- **Risks:** String-based state expressions depend on evaluator context; if `DeviceState` is not available there, waits can fail. Timing/race sensitivity around connect/disconnect transitions may cause flaky runs.
- **Study notes:** Verify how `wait_for_object_condition` evaluates expressions and where `DeviceState` is sourced; inspect `testutil.test_iface_operstate()`/`test_ifaces_connected()` for stricter pass criteria.

## FILE: `sources/base-system/iwd/autotests/testAddressRandomization/full_random.psk`
- **Purpose:** Network profile variant to force full MAC randomization.
- **Important symbols/configuration:**
  - `[Settings] AlwaysRandomizeAddress=true`
  - `AutoConnect=false` to keep connection attempts test-driven.
- **Dependencies:** Must match AP credentials (`Passphrase=secret123`) and SSID mapping (`ssidCCMP.psk` naming when copied).
- **Integration role:** Used in step 2 of test to assert two consecutive connections produce different MACs.
- **Risks:** If daemon-level policy overrides per-network setting, expected randomness assertions may fail.
- **Study notes:** Compare precedence against `main.conf` global `AddressRandomization=network`.

## FILE: `sources/base-system/iwd/autotests/testAddressRandomization/hw.conf`
- **Purpose:** Testbed topology definition for autotest harness.
- **Important symbols/configuration:**
  - `num_radios=2`
  - `rad0=ssidCCMP.conf` under `[HOSTAPD]`
- **Dependencies:** Harness that provisions radios and hostapd from this schema.
- **Integration role:** Ensures at least one AP radio serves `ssidCCMP`; second radio likely supports station/test separation.
- **Risks:** Environment with insufficient virtual/physical radios will fail setup before logic is tested.
- **Study notes:** Confirm how `rad1` is implicitly used by iwd test client.

## FILE: `sources/base-system/iwd/autotests/testAddressRandomization/main.conf`
- **Purpose:** Global iwd daemon setting baseline for this test suite.
- **Important symbols/configuration:** `[General] AddressRandomization=network`.
- **Dependencies:** iwd config parser and startup path used by autotest harness.
- **Integration role:** Establishes default per-network randomization mode, against which profile overrides are validated.
- **Risks:** Behavior depends on exact precedence rules between global and per-network settings.
- **Study notes:** Check iwd docs/source for priority ordering: global policy vs `AlwaysRandomizeAddress` vs `AddressOverride`.

## FILE: `sources/base-system/iwd/autotests/testAddressRandomization/override.psk`
- **Purpose:** Network profile variant that pins MAC to a specific address.
- **Important symbols/configuration:**
  - `[Settings] AddressOverride=e6:f6:38:a9:02:02`
  - `AutoConnect=false`
- **Dependencies:** Same passphrase/AP config alignment as other profiles.
- **Integration role:** Used in step 3 to assert exact MAC equals override value.
- **Risks:** Locally administered/unicast bit validity of override is assumed accepted by iwd/kernel; strict validators could reject malformed overrides.
- **Study notes:** Useful fixture to test deterministic policy precedence over randomization defaults.

## FILE: `sources/base-system/iwd/autotests/testAddressRandomization/pernetwork.psk`
- **Purpose:** Baseline profile for default per-network deterministic randomization behavior.
- **Important symbols/configuration:** No explicit randomization flags; relies on global `AddressRandomization=network`.
- **Dependencies:** Correct credential pairing with AP (`secret123`).
- **Integration role:** Used in step 1 to confirm generated address differs from permanent MAC but remains stable across reconnects.
- **Risks:** If storage identity inputs (SSID/security tuple) change, deterministic output may also change and break expectation.
- **Study notes:** This file is intentionally minimal to exercise default path rather than explicit overrides.

## FILE: `sources/base-system/iwd/autotests/testAddressRandomization/ssidCCMP.conf`
- **Purpose:** hostapd AP config fixture providing WPA2-PSK/CCMP network target.
- **Important symbols/configuration:**
  - `ssid=ssidCCMP`
  - `wpa=2`, `wpa_pairwise=CCMP`
  - `wpa_passphrase=secret123`
- **Dependencies:** hostapd in autotest environment; radio/channel compatibility (`hw_mode=g`, `channel=1`).
- **Integration role:** Canonical AP endpoint that all profile variants connect to.
- **Risks:** Channel/regulatory constraints or hostapd capability mismatches can cause false negatives unrelated to MAC randomization logic.
- **Study notes:** Security mode aligns with `NetworkType.psk` assertion in test code.

