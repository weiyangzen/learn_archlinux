# Research: sources/base-system/iwd/autotests/testDisconnectByAP/disconnect_by_ap_test.py

Source group: `group-003395-0ece2de55fc1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/iwd/autotests/testDisconnectByAP/disconnect_by_ap_test.py`

**Purpose**
- End-to-end `iwd` autotest validating client behavior when AP forcibly deauthenticates: client should transition `connected -> connecting -> connected`, then support manual disconnect to `disconnected`.

**Important symbols / configuration**
- `IWD()`: test harness entrypoint for controlling/querying iwd over D-Bus.
- `DeviceState`: expected state enum values used in wait conditions.
- `HostapdCLI(config='ssidOpen.conf')`: launches/controls AP side for test SSID.
- `device.get_ordered_network('ssidOpen', full_scan=True)`: finds target network with active scan.
- `hostapd.deauthenticate(device.address)`: injects AP-side deauth event.
- `IWD.clear_storage()` in `tearDownClass`: cleanup persistent state between runs.

**Dependencies**
- Local test utilities via `sys.path.append('../util')` and `import iwd`.
- `hostapd` test wrapper (`HostapdCLI`) and valid hostapd config file.
- At least one iwd-managed Wi-Fi device returned by `wd.list_devices(1)`.

**Integration role**
- Behavioral regression test in iwd autotest suite for roaming/reconnect resilience after AP-initiated disconnect.
- Exercises interaction among scan/association state machine, AP control plane, and explicit disconnect API.

**Risks / fragility**
- Assumes `devices[0]` exists and is correct; no guard for empty list.
- Timing-sensitive state waits can flake under slow RF/CI environments.
- `connecting` intermediate state may be implementation/timing dependent.
- Uses open network (`ssidOpen`) only; does not cover secured profiles.

**Study notes**
- Good reference for iwd state-transition assertions using `wait_for_object_condition`.
- Demonstrates AP fault injection pattern (`deauthenticate`) to test recovery logic.
- Cleanup strategy suggests tests can pollute persistent iwd storage if not cleared.

---

## FILE: `sources/base-system/iwd/autotests/testDisconnectByAP/hw.conf`

**Purpose**
- Declares testbed topology and AP mapping for this autotest scenario.

**Important symbols / configuration**
- `[SETUP] num_radios=2`: requires two radios in the harness.
- `[HOSTAPD] rad0=ssidOpen.conf`: binds AP instance on radio 0 to given hostapd config.

**Dependencies**
- Test framework parser for `hw.conf`.
- Available hardware/virtual radios matching declared count.
- Presence of `ssidOpen.conf` in expected path.

**Integration role**
- Infrastructure contract ensuring AP and client resources exist before Python test execution.

**Risks / fragility**
- Hard requirement of 2 radios may reduce portability in constrained CI setups.
- Misalignment between radio indexing and actual environment can cause setup failures.

**Study notes**
- Shows iwd autotest convention: separate hardware manifest (`hw.conf`) from test logic.

---

## FILE: `sources/base-system/iwd/autotests/testDisconnectByAP/ssidOpen.conf`

**Purpose**
- Minimal hostapd configuration for an open 2.4GHz AP used by disconnect/reconnect test.

**Important symbols / configuration**
- `hw_mode=g`, `channel=1`: 2.4GHz operation, fixed channel.
- `ssid=ssidOpen`: SSID targeted in Python test lookup.
- `ctrl_interface=/var/run/hostapd`: enables control socket for `HostapdCLI`.

**Dependencies**
- hostapd binary/runtime with control interface access.
- Regulatory/environment support for channel 1 operation.

**Integration role**
- AP-side fixture that provides deterministic open network for client connection and forced deauth.

**Risks / fragility**
- Open network omits authentication-path behaviors.
- Fixed channel may conflict with local RF policies/interference in non-isolated environments.

**Study notes**
- Useful as a minimal baseline hostapd config for control-driven iwd association tests.

