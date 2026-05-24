# Research: sources/base-system/iwd/autotests/testWPA2withMFP/connection_test.py

Source group: `group-003451-eed6dad32c79`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/iwd/autotests/testWPA2withMFP/connection_test.py`

**Purpose**
- End-to-end unittest for WPA2-PSK with mandatory Management Frame Protection (802.11w), validating connect/disconnect across multiple AP group management ciphers.

**Important symbols / configuration**
- `Test.validate_connection_success(wd)`: shared flow:
  - Registers `PSKAgent("secret123")`
  - Finds network `ssidWPA2`
  - Asserts `ordered_network.type == NetworkType.psk`
  - Waits for disconnected state, connects, waits for connected, disconnects, waits again, unregisters agent.
- Test cases:
  - `test_cmac`: baseline (`AES-128-CMAC` from hostapd config).
  - `test_gmac`: sets `group_mgmt_cipher=BIP-128-GMAC`.
  - `test_gmac_256`: sets `BIP-256-GMAC`.
  - `test_cmac_256`: sets `BIP-256-CMAC`.
- Lifecycle:
  - `setUpClass`: `HostapdCLI(config='ssidWPA2.conf')`
  - `setUp`: `hostapd.default()` and `self.wd = IWD(True)`
  - `tearDown`: `clear_storage()`.

**Dependencies**
- Local autotest utility path (`sys.path.append('../util')`).
- `iwd` test helpers (`IWD`, `PSKAgent`, `NetworkType`) and implicit `DeviceState` usage in condition string.
- `HostapdCLI` control plane for runtime AP reconfiguration/reload.

**Integration role**
- Acts as protocol-interoperability coverage between iwd client behavior and hostapd AP MFP cipher variants under WPA2-PSK-SHA256.

**Risks / fragility**
- String-evaluated conditions (`'obj.state == DeviceState.connected'`) rely on hidden symbol scope (`DeviceState` not explicitly imported).
- Hardcoded assumptions: one discoverable target device/network and passphrase/SSID fixed to config.
- Timing/event sensitivity around `reload()` and `"AP-ENABLED"`.

**Study notes**
- Good reference for how this test framework orchestrates iwd + hostapd and mutates hostapd runtime parameters between test cases.
- Shows required sequencing for reconnect validation and credential agent registration cleanup.

---

### `sources/base-system/iwd/autotests/testWPA2withMFP/hw.conf`

**Purpose**
- Testbed topology/config bootstrap for this autotest.

**Important symbols / configuration**
- `[SETUP]`
  - `num_radios=2`: requires two radios in test environment.
  - `start_iwd=0`: harness should not auto-start iwd (test code constructs `IWD(True)` itself).
- `[HOSTAPD]`
  - `rad0=ssidWPA2.conf`: binds AP config to radio 0.

**Dependencies**
- Consumed by iwd autotest harness infrastructure (not shown here), plus hostapd config file in same directory.

**Integration role**
- Ensures environment matches expectations of `connection_test.py` lifecycle and AP availability.

**Risks / fragility**
- Hardware/resource dependency (`num_radios=2`) can break in constrained CI/lab setups.
- If harness behavior for `start_iwd` changes, startup ownership could conflict with test setup.

**Study notes**
- Key file to inspect first when reproducing local failures; mismatches here can look like protocol failures but are environment issues.

---

### `sources/base-system/iwd/autotests/testWPA2withMFP/ssidWPA2.conf`

**Purpose**
- Baseline hostapd AP security profile used by the MFP WPA2 tests.

**Important symbols / configuration**
- Radio/basic:
  - `hw_mode=g`, `channel=1`, `ssid=ssidWPA2`.
- WPA2:
  - `wpa=2`, `wpa_pairwise=CCMP`, `wpa_passphrase=secret123`.
- MFP/AKM:
  - `ieee80211w=2` (MFP required).
  - `wpa_key_mgmt=WPA-PSK-SHA256`.
  - `group_mgmt_cipher=AES-128-CMAC` (baseline; overridden in some tests).

**Dependencies**
- Parsed by hostapd via `HostapdCLI(config='ssidWPA2.conf')`.
- Must align with client test credentials (`PSKAgent("secret123")`) and SSID lookup (`'ssidWPA2'`).

**Integration role**
- Defines canonical secure AP state; test cases then pivot only `group_mgmt_cipher` to compare behavior across BIP cipher families.

**Risks / fragility**
- Static channel/mode may conflict with regional constraints/interference in non-isolated labs.
- Security mode is strict (`ieee80211w=2`), so client capability mismatches cause hard failures (expected but can obscure root cause without logs).

**Study notes**
- Useful minimal template for WPA2+mandatory-MFP AP setups; runtime overrides in tests illustrate how to vary only one MFP parameter at a time.

