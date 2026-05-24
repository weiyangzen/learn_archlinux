# Research: sources/base-system/iwd/autotests/testChannelSwitch/connection_test.py

Source group: `group-003391-7eb76ba25396`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/iwd/autotests/testChannelSwitch/connection_test.py`

- **Purpose:** End-to-end regression test that verifies an IWD client remains connected across AP channel switch (with OCV/SA Query behavior implicitly involved), then disconnects cleanly.
- **Important symbols/configuration:**
  - `Test.test_connection_success()` is the main flow.
  - `HostapdCLI()` controls AP behavior (`chan_switch(2)`).
  - `IWD()` manages wireless daemon state and devices.
  - `PSKAgent("secret123")` supplies WPA2-PSK credentials.
  - `NetworkType.psk` assertion ensures expected network class.
  - Condition strings like `'obj.state == DeviceState.connected'` drive async waits.
- **Dependencies:**
  - Local test utilities: `iwd`, `hostapd`, `testutil` (from autotest framework).
  - Python `unittest`.
  - External runtime services: iwd daemon + hostapd test AP.
- **Integration role:** This is a behavioral integration test between station (IWD) and AP (hostapd), validating that channel change does not cause unintended disconnect and that interface/link checks still pass (`test_iface_operstate`, `test_ifaces_connected`).
- **Risks/fragility:**
  - Timing-sensitive waits and `TimeoutError` expectation can be flaky under slow CI.
  - Uses string-evaluated conditions; changes in state naming/context (`DeviceState`) can silently break checks.
  - Hardcoded SSID/passphrase ties test to paired hostapd config.
- **Study notes:**
  - The `with self.assertRaises(TimeoutError)` block is intentional: it proves disconnect **does not** occur within 4s after channel switch.
  - `tearDownClass` clears IWD storage, reducing cross-test residue.

## `sources/base-system/iwd/autotests/testChannelSwitch/hw.conf`

- **Purpose:** Testbed hardware/topology declaration for this autotest scenario.
- **Important symbols/configuration:**
  - `num_radios=2` declares two radios available in setup.
  - `[HOSTAPD] rad0=ssidCCMP.conf` binds hostapd radio 0 to the provided AP config.
- **Dependencies:** Consumed by the autotest harness that provisions radios and launches hostapd instances.
- **Integration role:** Connects the Python test logic to concrete radio/AP configuration files.
- **Risks/fragility:**
  - Mismatch between declared radios and actual environment can fail setup before test logic runs.
  - Only `rad0` is mapped; assumptions about unused `rad1` depend on harness behavior.
- **Study notes:** This file is orchestration metadata, not runtime logic; debugging setup failures should start here.

## `sources/base-system/iwd/autotests/testChannelSwitch/ssidCCMP.conf`

- **Purpose:** Hostapd AP profile used by the channel-switch test.
- **Important symbols/configuration:**
  - `hw_mode=g`, `channel=1`, `ssid=ssidCCMP`.
  - `wpa=2`, `wpa_pairwise=CCMP`, `wpa_passphrase=secret123` define WPA2-PSK/CCMP network.
  - `ocv=1` enables Operating Channel Validation, relevant to SA Query/channel-switch robustness.
- **Dependencies:** Parsed by hostapd; values must match client test expectations (`ssidCCMP`, `secret123`).
- **Integration role:** Supplies security/channel parameters that the Python test validates against and interacts with during `chan_switch(2)`.
- **Risks/fragility:**
  - Security mode or passphrase drift will break association/authentication.
  - OCV support differences across drivers/firmware can change behavior.
- **Study notes:** This config is minimal and purpose-built; the key test lever is OCV + runtime channel change.

