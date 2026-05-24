# Research: sources/base-system/iwd/autotests/testMFP-Options/connection_test.py

Source group: `group-003422-54e123a780b1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/iwd/autotests/testMFP-Options/connection_test.py`
**Purpose**
Validates IWD Management Frame Protection (MFP/PMF) behavior across client-side policy modes (`/tmp/IWD-MFP0|1|2`) against APs advertising PMF disabled/optional/required (`ssidMFP0|1|2`).

**Important symbols/configuration**
- `TestMFP` test matrix in docstring defines expected pass/fail outcomes for all IWD/AP PMF combinations.
- `check_mfp_connection(...)`:
  - Waits for network visibility and disconnected state.
  - Calls `connect()`, expecting `iwd.NotSupportedEx` when capability/policy mismatch should fail.
  - On success, waits for connected state, disconnects, and clears storage.
- `stage_iwd(...)`:
  - Registers `PSKAgent(['secret123', ...])`.
  - Selects first listed device and runs 3 SSID checks with conditional expected failures based on config dir.
- `test_iwd_mfp0/1/2` instantiate `IWD(True, '/tmp/IWD-MFP*')`.

**Dependencies**
- Python `unittest`.
- Local autotest utility module `../util/iwd` (`IWD`, `PSKAgent`, exceptions, device/network wrappers).
- External test environment: hostapd APs and radios from `hw.conf`.
- Implicit symbol dependency in condition string: `DeviceState.connected` must exist in wait-eval context.

**Integration role**
Core behavioral assertion layer for this testcase directory; consumes AP configs and checks runtime compatibility policy of IWD PMF options.

**Risks**
- `NetworkType` is imported but unused (minor hygiene issue).
- Condition strings are string-evaluated; brittle if eval context changes.
- Hardcoded `/tmp/IWD-MFP*` paths and passphrase assumptions couple tightly to harness setup.
- `IWD.clear_storage()` after each attempt may mask persistence-related regressions.

**Study notes**
- Failure signal is `NotSupportedEx`, indicating policy/capability mismatch rather than auth failure.
- This file encodes expected PMF negotiation semantics and is the best place to confirm intended behavior matrix.

---

### FILE: `sources/base-system/iwd/autotests/testMFP-Options/hw.conf`
**Purpose**
Declares autotest lab topology and AP config mapping for PMF option tests.

**Important symbols/configuration**
- `[SETUP]`
  - `num_radios=4`
  - `start_iwd=0` (harness should not auto-start iwd).
- `[HOSTAPD]`
  - `rad0=ssidMFP0.conf`
  - `rad1=ssidMFP1.conf`
  - `rad2=ssidMFP2.conf`

**Dependencies**
- Harness parser for `hw.conf`.
- Hostapd config files referenced by name in same directory.

**Integration role**
Binds logical PMF scenarios to concrete AP instances used by `connection_test.py`.

**Risks**
- `num_radios=4` but only 3 AP mappings shown; remaining radio usage is implicit.
- If harness path resolution differs, relative config names may fail.

**Study notes**
- `start_iwd=0` aligns with Python tests explicitly creating `IWD(...)` instances per mode.

---

### FILE: `sources/base-system/iwd/autotests/testMFP-Options/ssidMFP0.conf`
**Purpose**
Defines AP profile with PMF disabled.

**Important symbols/configuration**
- WPA2-PSK settings: `wpa=2`, `wpa_pairwise=CCMP`, `wpa_passphrase=secret123`.
- PMF setting: `ieee80211w=0` (disabled).
- AKM: `wpa_key_mgmt=WPA-PSK-SHA256`.
- RF basics: `hw_mode=g`, `channel=1`, `ssid=ssidMFP0`.

**Dependencies**
- hostapd support for WPA2/CCMP/SHA256 key management.

**Integration role**
Represents AP_MFP=0 case in the test matrix.

**Risks**
- Same channel as other AP configs can introduce contention in non-isolated environments.

**Study notes**
- Pairing PMF disabled with SHA256 AKM is intentional in this test set and should not be “normalized away” without checking expectations.

---

### FILE: `sources/base-system/iwd/autotests/testMFP-Options/ssidMFP1.conf`
**Purpose**
Defines AP profile with PMF optional.

**Important symbols/configuration**
- Same WPA2 baseline as other profiles.
- PMF setting: `ieee80211w=1` (optional).
- `ssid=ssidMFP1`.

**Dependencies**
- hostapd PMF optional mode support.

**Integration role**
Represents AP_MFP=1 case for compatibility testing across all IWD PMF modes.

**Risks**
- Behavioral differences may depend on client policy precedence; failures here are often negotiation-policy regressions.

**Study notes**
- This case is expected to succeed for all IWD modes in the encoded matrix.

---

### FILE: `sources/base-system/iwd/autotests/testMFP-Options/ssidMFP2.conf`
**Purpose**
Defines AP profile with PMF required.

**Important symbols/configuration**
- Same WPA2 baseline as peers.
- PMF setting: `ieee80211w=2` (required).
- `ssid=ssidMFP2`.

**Dependencies**
- hostapd PMF-required enforcement.

**Integration role**
Represents AP_MFP=2 strictest scenario; key for validating `NotSupportedEx` when client PMF is disabled.

**Risks**
- If client-side config parsing changes, this case is likely first to expose regressions in strict PMF enforcement.

**Study notes**
- Expected to fail only when IWD is in PMF-disabled mode (`IWD-MFP0`) per current test logic.

