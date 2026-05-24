# Research: sources/base-system/iwd/autotests/testEAPoL-spoofing/connection_test.py

Source group: `group-003411-90fe9d79a428`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/iwd/autotests/testEAPoL-spoofing/connection_test.py`
**Purpose**
- End-to-end security regression test: verify an already-connected WPA2-PSK station is **not** disconnected by spoofed EAPoL/four-way-handshake frames.

**Important symbols / behavior**
- `Hwsim()`: controls mac80211_hwsim radios and injects spoofed frames.
- `HostapdCLI(config='ssidCCMP.conf')`: brings up AP with the paired config file.
- `IWD()`, `PSKAgent("secret123")`: starts client stack and supplies passphrase.
- `device.get_ordered_network('ssidCCMP')` + `NetworkType.psk`: asserts expected network classification.
- Condition waits via `wd.wait_for_object_condition(...)`:
  - pre-connect: network not connected
  - connect path: `DeviceState.connected`
  - attack phase: expects **no** transition to `DeviceState.disconnected` (uses `assertRaises(TimeoutError)` over 4s)
  - post-check: still connected, then clean disconnect.
- Attack calls:
  - `hwsim.spoof_eap_fail(...)`
  - `hwsim.spoof_invalid_ptk_1_of_4(...)`

**Dependencies**
- Local test utilities from `../util`: `iwd`, `hwsim`, `hostapd`.
- Python `unittest`.
- Runtime objects and enums exposed by utility wrappers (including `DeviceState` resolution in condition expressions).

**Integration role**
- Primary executable test case in this directory; orchestrates DUT (`iwd`) + AP (`hostapd`) + simulated radio medium (`hwsim`) using configs in `hw.conf` and `ssidCCMP.conf`.

**Risks / fragility**
- Timing-sensitive waits; false failures possible on slow/loaded environments.
- Uses string-based condition expressions (brittle to API/name changes).
- Explicit scan-idle guard indicates known hwsim off-channel/CMD_FRAME instability during scans.

**Study notes**
- Negative assertion pattern (`assertRaises(TimeoutError)` on disconnect wait) is central: success means attack did **not** force disconnect.
- Cleanup is partial per-test (`unregister_psk_agent`) plus class-level `IWD.clear_storage()`.

---

### `sources/base-system/iwd/autotests/testEAPoL-spoofing/hw.conf`
**Purpose**
- Testbed wiring for this autotest run.

**Important configuration**
- `[SETUP]`
  - `num_radios=2`: two simulated radios available.
  - `hwsim_medium=yes`: use shared hwsim medium behavior.
- `[HOSTAPD]`
  - `rad0=ssidCCMP.conf`: AP on `rad0` uses the provided hostapd config.

**Dependencies**
- Consumed by the autotest harness/environment (not by the Python test directly).

**Integration role**
- Binds simulated hardware topology to AP config so `connection_test.py` can assume `rad0` exists and is configured.

**Risks / fragility**
- Mismatch between declared radios and harness/runtime can break setup before test logic runs.
- Hard-coded mapping to `rad0` must stay aligned with test code (`get_radio('rad0')`).

**Study notes**
- Keep this file and Python radio/AP assumptions synchronized.

---

### `sources/base-system/iwd/autotests/testEAPoL-spoofing/ssidCCMP.conf`
**Purpose**
- Hostapd AP profile used for the spoofing-resilience test.

**Important configuration**
- RF/basic:
  - `hw_mode=g`, `channel=1`, `ssid=ssidCCMP`
- Security:
  - `wpa=2` (WPA2)
  - `wpa_pairwise=CCMP`
  - `wpa_passphrase=secret123`
  - `wpa_key_mgmt=WPA-PSK-SHA256`
  - `ieee80211w=2` (required PMF)
  - `ocv=1` (Operating Channel Validation)
- `beacon_int=10` (short interval).

**Dependencies**
- Loaded by `HostapdCLI` (from `connection_test.py`) and referenced in `hw.conf`.

**Integration role**
- Defines the exact security posture under which spoofed EAPoL/PTK frames are tested.

**Risks / fragility**
- Security options are strict; older/incompatible components may fail to associate, causing setup failures unrelated to spoofing logic.
- Passphrase/SSID must match test constants (`PSKAgent("secret123")`, `'ssidCCMP'`).

**Study notes**
- This is not a generic AP profile; it is tuned to validate robustness under modern WPA2-PSK-SHA256 + PMF/OCV conditions.

