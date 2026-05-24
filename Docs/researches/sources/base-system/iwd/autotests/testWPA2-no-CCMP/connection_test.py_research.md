# Research: sources/base-system/iwd/autotests/testWPA2-no-CCMP/connection_test.py

Source group: `group-003450-028b2e484f74`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/iwd/autotests/testWPA2-no-CCMP/connection_test.py`

**Purpose**
- Negative autotest for WPA2-PSK connection when the client side has CCMP disabled.
- Verifies iwd reports the network as PSK but rejects connection with `NotSupportedEx`.

**Important symbols / configuration**
- `IWD()`: test control object for interacting with the iwd test environment.
- `PSKAgent("secret123")`: supplies passphrase for PSK auth flow.
- `device.get_ordered_network('ssidCCMP')`: fetches target AP by SSID.
- `NetworkType.psk`: asserted expected network classification.
- `wd.wait_for_object_condition(..., 'not obj.connected')`: ensures starting disconnected state.
- `with self.assertRaises(iwd.NotSupportedEx): ...connect()`: core expectation.
- `tearDownClass -> IWD.clear_storage()`: cleanup to avoid cross-test state leakage.

**Dependencies**
- Python `unittest`, `sys`.
- Test utility modules from `../util`: `iwd`, `testutil`.
- Runtime dependency on configured AP/radio environment from `hw.conf` + `ssidCCMP.conf`.

**Integration role**
- Works as one scenario in iwd autotest coverage for cipher capability mismatch.
- Validates behavior path where AP requires CCMP but station capability/config forbids it.

**Risks / caveats**
- Assumes `list_devices(1)` returns at least one device and uses index `0`; fragile if device enumeration changes.
- Relies on specific exception type (`NotSupportedEx`); behavior changes in iwd error mapping could break test.
- Hardcoded SSID/passphrase must stay aligned with hostapd config.

**Study notes**
- Key assertion is not authentication failure per se, but capability rejection (`NotSupportedEx`).
- Test explicitly verifies pre-connect state before attempting connect, improving determinism.

---

## `sources/base-system/iwd/autotests/testWPA2-no-CCMP/hw.conf`

**Purpose**
- Defines testbed topology and radio-specific overrides for this scenario.

**Important symbols / configuration**
- `[SETUP]`
- `num_radios=2`: environment expects two radios.
- `radio_confs=rad1`: applies extra config section `rad1`.
- `[HOSTAPD] rad0=ssidCCMP.conf`: AP on radio 0 uses the provided hostapd config.
- `[rad1] cipher_disable=ccmp`: disables CCMP on client-side radio used for connection attempts.

**Dependencies**
- Parsed by autotest harness/orchestration.
- References `ssidCCMP.conf` for AP behavior.

**Integration role**
- Creates the mismatch condition needed by `connection_test.py`: AP requires CCMP while test radio cannot use it.

**Risks / caveats**
- Semantic meaning of `rad0`/`rad1` depends on harness mapping; wrong mapping could invalidate test intent.
- If cipher-disable handling changes, test may pass/fail for the wrong reason.

**Study notes**
- This file is the core scenario switch; Python test mostly validates the resulting behavior.

---

## `sources/base-system/iwd/autotests/testWPA2-no-CCMP/ssidCCMP.conf`

**Purpose**
- Hostapd AP definition requiring WPA2 with CCMP pairwise cipher.

**Important symbols / configuration**
- `ssid=ssidCCMP`: SSID target used in Python test.
- `wpa=2`: WPA2 mode.
- `wpa_pairwise=CCMP`: mandatory cipher.
- `wpa_passphrase=secret123`: credential matched by `PSKAgent`.
- `hw_mode=g`, `channel=1`: RF settings for AP startup.

**Dependencies**
- Consumed by hostapd via `hw.conf` mapping (`rad0=ssidCCMP.conf`).
- Must stay consistent with `connection_test.py` constants.

**Integration role**
- Supplies the AP-side requirement that triggers unsupported-cipher behavior when combined with `cipher_disable=ccmp`.

**Risks / caveats**
- Any drift in SSID/passphrase from test script breaks linkage.
- Channel/mode constraints could be sensitive in constrained CI RF environments.

**Study notes**
- Together with `hw.conf`, this establishes a deterministic “AP requires CCMP” baseline for negative connection testing.

