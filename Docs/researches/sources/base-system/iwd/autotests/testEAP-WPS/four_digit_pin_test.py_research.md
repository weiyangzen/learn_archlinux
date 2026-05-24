# Research: sources/base-system/iwd/autotests/testEAP-WPS/four_digit_pin_test.py

Source group: `group-003404-a7afebad5748`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/iwd/autotests/testEAP-WPS/four_digit_pin_test.py`
- **Purpose:** Verifies WPS enrollment with a 4-digit PIN in two paths: direct D-Bus-style API (`device.wps_start_pin`) and CLI path (`iwctl wsc ... start-user-pin`).
- **Important symbols/config:**
  - `four_digit_pin_success(wd, client=False)`: shared test flow.
  - Fixed PIN: `'1234'`.
  - `HostapdCLI.wps_pin(pin)` primes AP-side WPS registrar.
  - Connection checks via `wd.wait_for_object_condition(... 'obj.state == DeviceState.connected')` and then disconnected state.
- **Dependencies:** `IWD`, `HostapdCLI`, `ctx.start_process`, unittest, util path injection (`sys.path.append('../util')`).
- **Integration role:** Confirms iwd WPS PIN flow interoperates with hostapd and validates both internal API and user-facing `iwctl` command behavior.
- **Risks/fragility:**
  - `DeviceState` is referenced in condition strings but not explicitly imported here; relies on evaluator context.
  - Hardcoded single device selection (`list_devices(1)[0]`) and static PIN can make failures environment-sensitive.
  - No explicit `del wd`/cleanup inside tests; relies on class teardown and framework lifecycle.
- **Study notes:** Compare against `pin_test.py` to see generated-PIN coverage vs fixed short PIN coverage; this file specifically stresses 4-digit acceptance and CLI parity.

### `sources/base-system/iwd/autotests/testEAP-WPS/hw.conf`
- **Purpose:** Testbed orchestration config for this autotest suite.
- **Important symbols/config:**
  - `num_radios=2`
  - `start_iwd=false`
  - `[HOSTAPD] rad0=ssidWPS.conf`
- **Dependencies:** Consumed by autotest harness (not shown) to provision radios/services.
- **Integration role:** Ensures hostapd is started with WPS config while iwd startup is controlled by test code (`IWD(True)`).
- **Risks/fragility:** Requires a harness/environment matching 2-radio expectation; mismatch can cause setup failures before test logic runs.
- **Study notes:** `start_iwd=false` explains why each test explicitly instantiates `IWD`.

### `sources/base-system/iwd/autotests/testEAP-WPS/pin_test.py`
- **Purpose:** Validates normal WPS PIN onboarding where the client generates a PIN.
- **Important symbols/config:**
  - `pin_success(wd)` core flow.
  - `pin = device.wps_generate_pin()` then AP registrar call `self.hostapd.wps_pin(pin)`.
  - `device.wps_start_pin(pin)` performs enrollment.
  - Imports `DeviceState` explicitly for condition checks.
- **Dependencies:** `iwd` test utilities, `IWD`, `DeviceState`, `HostapdCLI`, unittest.
- **Integration role:** Baseline positive-path WPS PIN interoperability test between iwd and hostapd.
- **Risks/fragility:**
  - Assumes exactly one usable client device.
  - Positive-path only; no invalid PIN/timeout/locked-AP negative cases here.
- **Study notes:** Includes `try/finally: del wd`, making lifecycle intent clearer than sibling tests.

### `sources/base-system/iwd/autotests/testEAP-WPS/push_button_test.py`
- **Purpose:** Verifies WPS push-button configuration (PBC) flow via both direct API and `iwctl`.
- **Important symbols/config:**
  - `push_button_success(wd, client=False)`.
  - AP side trigger: `self.hostapd.wps_push_button()`.
  - Client side trigger: `device.wps_push_button()` or CLI `iwctl wsc <dev> push-button`.
  - Same connected/disconnected condition checks and known-network assertion.
- **Dependencies:** `IWD`, `HostapdCLI`, `ctx.start_process`, unittest, util path setup.
- **Integration role:** Confirms PBC interoperability and checks CLI route behavior against internal API route.
- **Risks/fragility:**
  - Like `four_digit_pin_test.py`, `DeviceState` is referenced but not explicitly imported.
  - Depends on timing-sensitive WPS window alignment between AP and client triggers.
- **Study notes:** Complements PIN tests by covering alternate WPS method advertised by AP config.

### `sources/base-system/iwd/autotests/testEAP-WPS/ssidWPS.conf`
- **Purpose:** hostapd configuration used by this suite’s AP side.
- **Important symbols/config:**
  - Radio/basic: `hw_mode=g`, `channel=1`, `ssid=ssidWPS`.
  - WPS: `wps_state=2` (configured), `ap_setup_locked=1`, `config_methods=virtual_push_button`.
  - Security/EAP: `eap_server=1`, `wpa=2`, `wpa_key_mgmt=WPA-PSK`, `wpa_pairwise=CCMP`, `wpa_passphrase=secret123`.
  - Control socket: `ctrl_interface=/var/run/hostapd`.
- **Dependencies:** Loaded by `HostapdCLI(config='ssidWPS.conf')`.
- **Integration role:** Defines AP behavior for all three test scripts; enables both WPS PBC and PIN registrar interactions while using WPA2-PSK network settings.
- **Risks/fragility:**
  - `config_methods=virtual_push_button` may constrain advertised methods; test expectations must align.
  - Channel/mode are fixed and can conflict with lab RF constraints.
- **Study notes:** This single config is the shared anchor for WPS behavior across PIN/PBC test variants.

