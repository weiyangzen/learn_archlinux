# Research: sources/base-system/iwd/autotests/testSAQuery/connection_test.py

Source group: `group-003442-7807d272dc9b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/iwd/autotests/testSAQuery/connection_test.py`

**Purpose**
- End-to-end autotest validating iwd behavior around WPA2-PSK + PMF-required (`802.11w`) reconnection, specifically triggering SA Query flow after AP interface disruption.

**Important symbols / configuration**
- `HostapdCLI(config='ssidCCMP.conf')`: starts/manages AP using the paired config file.
- `IWD()`: test control object for iwd operations and state waiting.
- `PSKAgent("secret123")`: supplies passphrase for protected network auth.
- `device.get_ordered_network('ssidCCMP')`: selects target SSID.
- Assertions / waits:
  - `ordered_network.type == NetworkType.psk`
  - wait disconnected (`not obj.connected`)
  - connect and wait `DeviceState.connected`
  - force AP link flap (`set_interface_state('down'/'up')`)
  - wait AP `INTERFACE-ENABLED`
  - expect client disconnect then auto-reconnect
  - wait `AP-STA-CONNECTED`
- Cleanup:
  - `device.disconnect()`
  - `wd.unregister_psk_agent(psk_agent)`
  - `tearDownClass -> IWD.clear_storage()`

**Dependencies**
- Python `unittest`, `sys`.
- Local test utilities: `iwd` module (`IWD`, `PSKAgent`, `NetworkType`) and `hostapd` wrapper (`HostapdCLI`).
- Implicit enums/objects used in string conditions (e.g., `DeviceState`) are expected from utility layer.

**Integration role**
- Works as scenario test in `testSAQuery`, using `hw.conf` and `ssidCCMP.conf` to define testbed and AP security profile.
- Verifies iwd recovery path under AP reset conditions with PMF-required network settings.

**Risks**
- Timing/event race sensitivity (`wait_for_event`, state polling).
- Assumes `list_devices(1)` returns at least one usable station device.
- Depends on exact hostapd/iwd event semantics; behavior may vary with backend/driver quirks.
- String-based condition evaluation can be brittle if object model names/states change.

**Study notes**
- Key behavior under test is reconnection after ungraceful AP restart in PMF-required setup.
- Good reference for iwd autotest patterns: agent registration, ordered network selection, and condition-driven waits.

---

### `sources/base-system/iwd/autotests/testSAQuery/hw.conf`

**Purpose**
- Declares hardware/testbed layout for this autotest case.

**Important symbols / configuration**
- `[SETUP] num_radios=2`: requires two radios in the environment.
- `[HOSTAPD] rad0=ssidCCMP.conf`: binds AP instance on `rad0` to the provided hostapd config.

**Dependencies**
- Consumed by autotest harness that provisions radios and hostapd instances.

**Integration role**
- Connects physical/virtual radio assignment to `ssidCCMP.conf`, enabling `connection_test.py` to run against the intended AP.

**Risks**
- If only one radio is available, scenario setup can fail.
- Radio index assumptions (`rad0`) must match harness/device mapping.

**Study notes**
- Minimal but critical orchestration file; mismatches here can look like logic failures in Python test code.

---

### `sources/base-system/iwd/autotests/testSAQuery/ssidCCMP.conf`

**Purpose**
- Hostapd AP profile for WPA2-PSK CCMP with required management frame protection, used to exercise SA Query-related behavior.

**Important symbols / configuration**
- `ssid=ssidCCMP`
- `wpa=2` (WPA2)
- `wpa_pairwise=CCMP`
- `wpa_passphrase=secret123`
- `ieee80211w=2` (PMF required)
- `wpa_key_mgmt=WPA-PSK-SHA256`
- RF basics: `hw_mode=g`, `channel=1`

**Dependencies**
- Loaded by `HostapdCLI` in `connection_test.py`.
- Passphrase/SSID must match values used by test logic and `PSKAgent`.

**Integration role**
- Defines security mode necessary for the reconnection/SA Query scenario being validated.

**Risks**
- Security parameter incompatibility with client/driver can cause auth failure unrelated to SA Query logic.
- Tight coupling to hardcoded test values (`ssidCCMP`, `secret123`).

**Study notes**
- `ieee80211w=2` is central: PMF-required environments are where SA Query handling matters most.

