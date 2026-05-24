# Research: sources/base-system/iwd/autotests/testSAQuery-spoofing/connection_test.py

Source group: `group-003443-a992d66fc627`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/iwd/autotests/testSAQuery-spoofing/connection_test.py`

- **Purpose**
  - End-to-end autotest for iwd SA Query behavior under a **spoofed disassociation** while connected to a WPA2-PSK-SHA256 + PMF-required AP.
  - Verifies client remains connected (no false disconnect) after spoofed management frame.

- **Important symbols / flow**
  - `Hwsim()` and `HostapdCLI(config='ssidCCMP.conf')`: create simulated radio + AP.
  - `IWD()`, `PSKAgent("secret123")`, `register_psk_agent`: bring up iwd test client with credentials.
  - `device.get_ordered_network('ssidCCMP')` + `ordered_network.network_object.connect()`: connect path.
  - State waits via `wait_for_object_condition(...)`:
    - pre-connect: `not obj.connected`
    - post-connect: `obj.state == DeviceState.connected`
    - post-spoof: expects **no** `DeviceState.disconnected` within 4s (`assertRaises(TimeoutError)`), then confirms still connected.
  - `hwsim.spoof_disassociate(radio, hostapd.frequency, device.address)`: trigger SA Query procedure.
  - Cleanup: `device.disconnect()`, unregister PSK agent, `IWD.clear_storage()` in `tearDownClass`.

- **Dependencies**
  - Local autotest utilities from `../util`: `iwd`, `hwsim`, `hostapd`.
  - Python `unittest`, `sys`, `time.sleep` (imported but not used).

- **Integration role**
  - Acts as a regression/security behavior test: protects against accepting forged disassociation when PMF/SA Query should defend session continuity.

- **Risks / fragility**
  - Timing-sensitive waits (`4s`) may be flaky on slow/loaded CI.
  - Relies on scan quiescence workaround (`if device.scanning`) due to hwsim off-channel/CMD_FRAME behavior.
  - Uses string-evaluated conditions referencing `DeviceState` without explicit import in file; depends on test framework eval context.

- **Study notes**
  - Key assertion pattern is inverse timeout: “disconnect must **not** happen quickly.”
  - Test intent is tightly coupled to AP config (`ieee80211w=2`, `WPA-PSK-SHA256`, `ocv=1`) from companion files.

---

### FILE: `sources/base-system/iwd/autotests/testSAQuery-spoofing/hw.conf`

- **Purpose**
  - Testbed topology/config for this autotest scenario.

- **Important configuration**
  - `[SETUP]`
    - `num_radios=2`: provision two simulated radios.
    - `hwsim_medium=yes`: use shared hwsim medium behavior.
  - `[HOSTAPD]`
    - `rad0=ssidCCMP.conf`: bind AP config to radio `rad0`.

- **Dependencies**
  - Consumed by autotest harness that provisions mac80211_hwsim + hostapd instances.

- **Integration role**
  - Supplies the hardware simulation context needed by `connection_test.py` (`get_radio('rad0')`, AP frequency, spoofed frame injection target).

- **Risks**
  - Mismatch between radio naming/availability and test expectations (`rad0`) can hard-fail setup.
  - Two-radio assumption may hide single-radio edge behavior.

- **Study notes**
  - Minimal but critical glue file; changing radio count/labels affects both AP bring-up and spoofing path.

---

### FILE: `sources/base-system/iwd/autotests/testSAQuery-spoofing/ssidCCMP.conf`

- **Purpose**
  - hostapd profile defining security properties required to exercise SA Query handling.

- **Important configuration**
  - RF/basic:
    - `hw_mode=g`, `channel=1`, `ssid=ssidCCMP`
  - WPA2/CCMP:
    - `wpa=2`, `wpa_pairwise=CCMP`, `wpa_passphrase=secret123`
  - PMF + AKM:
    - `ieee80211w=2` (PMF required)
    - `wpa_key_mgmt=WPA-PSK-SHA256`
  - Additional:
    - `beacon_int=10` (short beacon interval)
    - `ocv=1` (Operating Channel Validation enabled)

- **Dependencies**
  - hostapd with support for PMF/SA Query, PSK-SHA256, and OCV options.
  - Credential/SSID must match test script (`PSKAgent("secret123")`, `get_ordered_network('ssidCCMP')`).

- **Integration role**
  - Defines the exact security mode under which spoofed disassociation should be rejected/handled via SA Query rather than causing disconnect.

- **Risks**
  - Feature support variance (especially `ocv`) can cause environment-dependent failures.
  - Tight coupling to test constants; drifting passphrase/SSID breaks connection setup.

- **Study notes**
  - This config is the core reason SA Query is expected; without PMF-required + SHA256 AKM, test semantics would differ.

