# Research: sources/base-system/iwd/autotests/testDisconnectOnConnect/connection_test.py

Source group: `group-003396-bc548647243a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/iwd/autotests/testDisconnectOnConnect/connection_test.py`
- **Purpose:** End-to-end autotest for IWD connection behavior when connecting to a second network after already connecting to a first one (test name suggests “disconnect on connect” semantics).
- **Important symbols/config:**
  - `IWD()`: test harness/controller.
  - `PSKAgent("secret123")`: supplies WPA-PSK credentials matching `ssidTKIP`.
  - `device.get_ordered_network('ssidTKIP'/'ssidOpen')`: fetches target networks.
  - Type checks: `NetworkType.psk` and `NetworkType.open`.
  - State/condition waits via `wd.wait_for_object_condition(...)` using string predicates (`obj.connected`, `obj.state == DeviceState.connected`).
  - Cleanup: `device.disconnect()`, `IWD.clear_storage()` in `tearDownClass`.
- **Dependencies:**
  - Local test utilities: `../util/iwd`, `testutil`.
  - Runtime enum/objects exposed by `iwd` module (including `DeviceState` in condition-eval context, though not imported directly here).
  - External AP configs in this directory (`hw.conf`, `ssid*.conf`) to make SSIDs available.
- **Integration role:** Serves as a Python unittest scenario in IWD autotest suite, validating multi-network connect flow across open + PSK network types.
- **Risks/gaps:**
  - No explicit assertion that connecting `ssidOpen` disconnected `ssidTKIP`; behavior is inferred indirectly.
  - Duplicate wait for `DeviceState.connected` appears redundant and may hide timing issues rather than assert a new property.
  - Relies on string-evaluated conditions and implicit symbols (`DeviceState`), which can fail opaquely if harness context changes.
- **Study notes:** Good example of IWD test harness flow: register agent → connect/wait → switch network → disconnect → unregister agent/clear storage.

### `sources/base-system/iwd/autotests/testDisconnectOnConnect/hw.conf`
- **Purpose:** Testbed topology definition for this autotest.
- **Important symbols/config:**
  - `[SETUP] num_radios=3`: requires three radios in harness.
  - `[HOSTAPD]` maps AP configs:
    - `rad0=ssidTKIP.conf`
    - `rad1=ssidOpen.conf`
- **Dependencies:** Hostapd config files referenced by name in same directory.
- **Integration role:** Supplies infrastructure so the Python test can discover/connect to both SSIDs.
- **Risks/gaps:**
  - Hard requirement on radio count may make test fragile in constrained CI/hardware emulation.
  - Only two radios are assigned AP configs despite `num_radios=3`; expected use of third radio is implicit.
- **Study notes:** This file is the binding layer between logical test script and concrete AP instances.

### `sources/base-system/iwd/autotests/testDisconnectOnConnect/ssidOpen.conf`
- **Purpose:** Hostapd config for an open (unencrypted) AP used in the switch/connect sequence.
- **Important symbols/config:**
  - `hw_mode=g`
  - `channel=1`
  - `ssid=ssidOpen`
- **Dependencies:** Loaded via `hw.conf` on `rad1`.
- **Integration role:** Provides the open network target verified as `NetworkType.open` in Python test.
- **Risks/gaps:**
  - Fixed channel could conflict in broader shared-radio scenarios (depends on harness isolation).
  - Minimal config intentionally omits security settings; only validates open-network path.
- **Study notes:** Keep SSID string synchronized with `get_ordered_network('ssidOpen')`.

### `sources/base-system/iwd/autotests/testDisconnectOnConnect/ssidTKIP.conf`
- **Purpose:** Hostapd config for a WPA/TKIP-protected AP used as initial connection target.
- **Important symbols/config:**
  - `hw_mode=g`
  - `channel=1`
  - `ssid=ssidTKIP`
  - `wpa=1`
  - `wpa_pairwise=TKIP`
  - `wpa_passphrase=secret123`
- **Dependencies:** Loaded via `hw.conf` on `rad0`; passphrase must match `PSKAgent("secret123")`.
- **Integration role:** Exercises PSK-authenticated connection path before switching to open network.
- **Risks/gaps:**
  - TKIP is legacy; useful for compatibility testing but not representative of modern secure defaults.
  - Any passphrase mismatch immediately invalidates test intent.
- **Study notes:** Central cross-file contract: `ssidTKIP` + `secret123` must stay aligned with test script.

