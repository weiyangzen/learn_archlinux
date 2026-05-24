# Research: sources/base-system/iwd/autotests/testAgent/agent_test.py

Source group: `group-003388-f48e82c89962`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/iwd/autotests/testAgent/agent_test.py`

**Purpose**
- Defines automated unit/integration-style tests for iwd PSK agent behavior during WPA connection flows.
- Verifies connection outcomes with no agent, one valid agent, and multiple registered agents.

**Important symbols / behavior**
- `Test.check_connection(wd, ssid)`: shared helper that:
  - selects first device via `wd.list_devices(1)[0]`
  - resolves target network by SSID
  - calls `connect()`, waits for `DeviceState.connected`, validates `connected_network`, checks interface operstate, disconnects, waits for `DeviceState.disconnected`.
- `test_connection_with_no_agent`: expects `iwd.NoAgentEx` when no PSK agent exists.
- `test_connection_with_own_agent`: registers `PSKAgent("secret_ssid1")`, connects to `ssid1`, unregisters agent.
- `test_connection_use_first_from_multiple_registered`: registers two agents (`secret_ssid1`, then `secret_ssid2`) and expects successful connect to `ssid1` (implicitly tests selection/ordering behavior).
- Storage cleanup via `IWD.clear_storage()` in each test path and `tearDownClass`.

**Dependencies**
- Python libs: `unittest`, `sys`, `dbus`, `subprocess` (imported but unused in this file).
- Project test utilities: `iwd`, `IWD`, `PSKAgent`, `NetworkType` (imported but unused), `testutil`, `config.ctx` (imported but unused).
- Relies on iwd test harness and device/network object model (`DeviceState` referenced in string conditions).

**Integration role**
- Part of iwd autotest suite under `testAgent`, coupled with local AP configs (`hw.conf`, `ssid1.conf`, `ssid2.conf`).
- Exercises agent registration semantics against live/simulated radios managed by test infra.

**Risks / caveats**
- Assumes at least one device exists; `list_devices(1)[0]` can fail if environment provisioning is wrong.
- String-based condition checks can be brittle to API/state-name changes.
- In multiple-agent test, only last `psk_agent` variable is kept for unregister; earlier registered agent may remain unless framework auto-cleans.
- Several unused imports suggest minor maintenance drift.

**Study notes**
- Confirm agent-selection rule in iwd docs/code (FIFO vs LIFO vs first matching capability).
- Inspect whether `wd.unregister_psk_agent()` should be called for all registered agents in tests.
- Trace `testutil.test_iface_operstate` for exact network-state assertions.

---

## `sources/base-system/iwd/autotests/testAgent/hw.conf`

**Purpose**
- Testbed hardware/topology configuration for this autotest group.

**Important configuration**
- `[SETUP] num_radios=3`: requests three radios in test environment.
- `[HOSTAPD]`:
  - `rad0=ssid1.conf`
  - `rad1=ssid2.conf`
- Maps hostapd instances/radios to SSID configs used by Python tests.

**Dependencies**
- Consumed by autotest harness that provisions radios and hostapd.
- Depends on sibling files `ssid1.conf` and `ssid2.conf`.

**Integration role**
- Provides the AP landscape that makes `ssid1`/`ssid2` discoverable for agent credential tests.

**Risks / caveats**
- Declares 3 radios but only configures 2 hostapd radios; behavior of unused radio depends on harness defaults.
- Any mismatch between radio availability and this config can invalidate test assumptions.

**Study notes**
- Check harness semantics for unassigned radios and whether `num_radios` is strict or minimum.

---

## `sources/base-system/iwd/autotests/testAgent/ssid1.conf`

**Purpose**
- Hostapd AP config defining WPA network `ssid1` used by positive credential test cases.

**Important configuration**
- `hw_mode=g`, `channel=1`
- `ssid=ssid1`
- `wpa=1`
- `wpa_pairwise=TKIP`
- `wpa_passphrase=secret_ssid1`

**Dependencies**
- Referenced by `hw.conf` as `rad0`.
- Credential must match `PSKAgent("secret_ssid1")` in `agent_test.py`.

**Integration role**
- Supplies the AP/security parameters that validate PSK agent correctness for `ssid1`.

**Risks / caveats**
- Uses TKIP (`wpa_pairwise=TKIP`), legacy/weak by modern standards; acceptable for regression testing but not representative of current best-practice WLAN security.

**Study notes**
- Verify whether test objective is agent plumbing only (not cipher-policy behavior), which would explain legacy cipher choice.

---

## `sources/base-system/iwd/autotests/testAgent/ssid2.conf`

**Purpose**
- Secondary hostapd AP config for `ssid2`, used to exercise multi-agent registration behavior.

**Important configuration**
- `hw_mode=g`, `channel=1`
- `ssid=ssid2`
- `wpa=1`
- `wpa_pairwise=TKIP`
- `wpa_passphrase=secret_ssid2`

**Dependencies**
- Referenced by `hw.conf` as `rad1`.
- Credential corresponds to second registered `PSKAgent("secret_ssid2")` in multi-agent test.

**Integration role**
- Enables a distinct credential domain so tests can detect which registered agent is actually used.

**Risks / caveats**
- Same legacy TKIP caveat as `ssid1.conf`.
- Shares channel 1 with `ssid1`; potential RF/channel contention is environment-dependent (though often virtualized in test setups).

**Study notes**
- Useful for extending tests to assert explicit `ssid2` connection path and disambiguate agent-selection strategy further.

