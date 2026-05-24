# Research: sources/base-system/iwd/autotests/testWPA2-ext-key-id/connection_test.py

Source group: `group-003449-8f8753f104b5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/iwd/autotests/testWPA2-ext-key-id/connection_test.py`
- **Purpose**: End-to-end iwd/hostapd autotest for WPA2 Extended Key ID behavior, including repeated group rekeys and optional EAPOL M3 retransmission handling.
- **Important symbols/config**:
  - `Test.validate(wd, resend_m3=False)`: core flow (associate, verify connected state, trigger 5 rekeys, verify stability, disconnect/cleanup).
  - `HostapdCLI('ssidCCMP.conf')`: AP control bound to this test’s hostapd config.
  - `PSKAgent("secret123")`: supplies WPA-PSK credential.
  - `NetworkType.psk` assertion ensures expected network classification.
  - `test_ext_key_control_port`, `test_ext_key_control_port_retransmit`, `test_ext_key_index_1`, `test_ext_key_pae`: scenario variants via `extended_key_id` and `main_pae.conf`.
- **Dependencies**:
  - Local test utilities/modules: `iwd`, `hwsim`, `hostapd`, `testutil` (from `../util`).
  - Runtime relies on D-Bus/iwd object waiting helpers (`wait_for_object_condition`), hostapd CLI rekey hooks, and virtual radios from hwsim setup.
- **Integration role**: Validates client/AP interoperability for Extended Key ID in WPA2-PSK-SHA256 + PMF-required mode (`ieee80211w=2`), acting as regression coverage for rekey path correctness.
- **Risks/fragility**:
  - `DeviceState` is referenced in condition strings but not imported in this file; correctness depends on external eval context behavior.
  - `tearDown` uses broad `except` and `os.system('rm -rf ...')`, which can hide cleanup failures.
  - Timing/race sensitivity around reconnect/rekey events is possible in hwsim-based tests.
- **Study notes**:
  - Focus on `hapd.rekey()` vs `hapd.resend_m3()` effect on key index toggling and connection liveness checks.
  - Compare behavior with/without `ControlPortOverNL80211` override (`main_pae.conf` case).

### `sources/base-system/iwd/autotests/testWPA2-ext-key-id/hw.conf`
- **Purpose**: Testbed topology/config for autotest harness.
- **Important configuration**:
  - `num_radios=2`: one AP radio + one STA radio expected.
  - `start_iwd=0`: harness should not auto-start iwd; test starts it explicitly (`IWD(True)`).
  - `[HOSTAPD] rad0=ssidCCMP.conf`: AP on radio0 uses provided WPA2 config.
- **Dependencies**: Consumed by iwd autotest infrastructure/hwsim launcher.
- **Integration role**: Ensures deterministic lab setup matching `connection_test.py` assumptions.
- **Risks**: Mismatch between harness behavior and `start_iwd=0` expectation can cause duplicate daemon/state conflicts.
- **Study notes**: Verify radio mapping and AP startup order when debugging intermittent failures.

### `sources/base-system/iwd/autotests/testWPA2-ext-key-id/main_pae.conf`
- **Purpose**: Alternate iwd main config used in one scenario to force non-nl80211 control-port handling.
- **Important configuration**:
  - `[General]`
  - `ControlPortOverNL80211=false`
- **Dependencies**: Copied into iwd config storage as `main.conf` by `IWD.copy_to_storage(...)` in `test_ext_key_pae`.
- **Integration role**: Expands coverage to a different control-port path while keeping Extended Key ID test logic constant.
- **Risks**: If cleanup fails, persisted `main.conf` could leak into later tests and alter behavior.
- **Study notes**: Useful for isolating regressions between control-port transport implementations.

### `sources/base-system/iwd/autotests/testWPA2-ext-key-id/ssidCCMP.conf`
- **Purpose**: hostapd AP profile for WPA2-PSK-SHA256 + CCMP with Extended Key ID enabled.
- **Important configuration**:
  - `ssid=ssidCCMP`
  - `wpa=2`, `wpa_pairwise=CCMP`, `wpa_passphrase=secret123`
  - `ieee80211w=2` (PMF required)
  - `wpa_key_mgmt=WPA-PSK-SHA256`
  - `extended_key_id=1` (default; tests also mutate this via CLI to `2`)
- **Dependencies**: Loaded by hostapd through `HostapdCLI`; values must match PSK agent/test expectations.
- **Integration role**: Defines the cryptographic/security baseline against which rekey/Extended Key ID behavior is exercised.
- **Risks**:
  - Strict PMF/SHA256 requirements can fail on unsupported stacks, causing setup failures unrelated to Extended Key ID logic.
  - Runtime mutation of `extended_key_id` via `set_value` + `reload` may have hostapd-version-specific semantics.
- **Study notes**: Distinguish `extended_key_id=1` vs `2` interpretation in hostapd for key index/control-port behavior during group rekey.

