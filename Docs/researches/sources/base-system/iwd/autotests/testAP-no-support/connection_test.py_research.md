# Research: sources/base-system/iwd/autotests/testAP-no-support/connection_test.py

Source group: `group-003382-83713999dd0d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/iwd/autotests/testAP-no-support/TestAP2.ap`

**Purpose**
- AP profile fixture used by iwd autotests to control security/cipher constraints for SSID `TestAP2`.

**Important symbols/config**
- `[Security]` section:
  - `Passphrase=secret123`
  - `PairwiseCiphers=CCMP` (explicitly restricts pairwise cipher to CCMP only)

**Dependencies**
- Consumed by test harness via `IWD.copy_to_ap('TestAP2.ap')` in `connection_test.py`.
- Interpreted by iwd AP profile parser/loader.

**Integration role**
- Drives negative capability testing: if radio lacks CCMP, AP startup should fail (`NotSupportedEx`).

**Risks**
- Passphrase here (`secret123`) differs from runtime AP start calls (`Password2`), which can confuse readers about which credential path is authoritative in each test.
- Single-cipher restriction is intentional but brittle if parser defaults or cipher naming change.

**Study notes**
- Distinguish “profile-based AP startup” (uses `.ap` file constraints) vs direct `start_ap(ssid, passphrase)` behavior in tests.

---

### `sources/base-system/iwd/autotests/testAP-no-support/connection_test.py`

**Purpose**
- Python `unittest` suite validating iwd AP-mode behavior when hardware lacks required support (AP mode disabled, limited cipher support).

**Important symbols/config**
- `IWD(True)`: initializes test controller (exact meaning of `True` depends on util layer, not shown).
- `dev.start_ap(...)` expected to raise `iwd.NotSupportedEx` in unsupported scenarios.
- `NetworkType.psk`, `PSKAgent`, `ordered_network.network_object.connect()` validate STA association flow.
- `wd.wait_for_object_condition(dev_sta, 'obj.state == DeviceState.connected')` waits for connection completion.

**Dependencies**
- Local test utility module: `../util/iwd` and exported symbols `IWD`, `NetworkType`, `PSKAgent`.
- iwd DBus/object model (implied by object condition/wait API).
- Hardware emulation/config from `hw.conf`.
- AP profile fixture `TestAP2.ap`.

**Integration role**
- End-to-end autotest layer between static profile/hw capabilities and runtime AP/STA operations.
- Verifies:
  - `test_no_ap_mode`: radio with AP disabled rejects AP start.
  - `test_only_tkip_support`: AP starts with downgraded/available cipher (`TKIP`) and STA can connect.
  - `test_no_ccmp_support`: profile requiring CCMP fails on radio without CCMP capability.

**Risks**
- Device indexing assumptions (`list_devices(2)[1]`, etc.) can make tests flaky if enumeration order changes.
- String-based condition (`'obj.state == DeviceState.connected'`) is fragile to API/state naming changes.
- Credential mismatch between fixture (`secret123`) and runtime (`Password2`) may hide subtle profile-vs-runtime precedence issues unless explicitly intended.

**Study notes**
- Clarify in util docs how `start_ap('TestAP2', 'Password2')` interacts with preloaded `TestAP2.ap` security fields.
- Useful for understanding iwd’s capability negotiation and exception surface (`NotSupportedEx`).

---

### `sources/base-system/iwd/autotests/testAP-no-support/hw.conf`

**Purpose**
- Testbed hardware capability matrix for this suite; defines two radios with different feature restrictions.

**Important symbols/config**
- `[SETUP]`
  - `num_radios=2`
  - `start_iwd=0` (harness likely controls iwd startup manually)
- `[rad0]`
  - `iftype_disable=ap` (AP interface type unavailable)
- `[rad1]`
  - `cipher_disable=ccmp,bip_cmac,gcmp,gcmp_256,ccmp_256,bip_gmac,bip_gmac_256,bip_cmac_256` (removes CCMP and related suites)

**Dependencies**
- Parsed by iwd autotest infrastructure (exact parser not shown).
- Coupled directly to `connection_test.py` expectations about device behavior.

**Integration role**
- Encodes deterministic capability constraints that trigger expected success/failure paths in AP startup and cipher selection tests.

**Risks**
- Strong coupling to specific cipher token names; rename/normalization changes can silently alter test meaning.
- If radio-to-index mapping changes, tests may validate the wrong capability profile.

**Study notes**
- `rad0` validates “no AP mode” path; `rad1` validates “AP mode exists but modern ciphers disabled” path, enabling downgrade/unsupported checks.

