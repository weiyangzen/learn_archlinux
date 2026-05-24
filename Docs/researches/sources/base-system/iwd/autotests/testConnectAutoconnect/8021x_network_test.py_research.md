# Research: sources/base-system/iwd/autotests/testConnectAutoconnect/8021x_network_test.py

Source group: `group-003393-282a46b494b2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/iwd/autotests/testConnectAutoconnect/8021x_network_test.py`
- **Purpose:** Verifies 802.1X connect/autoconnect behavior across three storage/config states.
- **Important symbols/configuration:** `Test8021xNetwork.test_8021x`, `TestConnectAutoConnect.validate`, `IWD.copy_to_storage`, `IWD.clear_storage`, expected exceptions `iwd.NotConfiguredEx` and `iwd.NotSupportedEx`.
- **Dependencies:** `../util/iwd` test harness, local `validation.py`, unittest.
- **Integration role:** Scenario driver for EAP-TLS success path and unsupported EAP failure path using `.8021x` profile files.
- **Risks:** Relies on precise pre-test storage state; stale profiles could produce false positives/negatives.
- **Study notes:** Comments describe a matrix; implementation maps each row to one `validate` call sequence.

### `sources/base-system/iwd/autotests/testConnectAutoconnect/hw.conf`
- **Purpose:** Declares testbed topology and AP startup mapping for this suite.
- **Important symbols/configuration:** `num_radios=5`, `start_iwd=0`, `rad0..rad3` mapped to SSID config files.
- **Dependencies:** Autotest infra that parses `[SETUP]` and `[HOSTAPD]`.
- **Integration role:** Ensures required open/WPA/EAP APs are available before Python tests run.
- **Risks:** Radio/AP mismatch or missing hostapd configs will break multiple tests at once.
- **Study notes:** `start_iwd=0` implies tests explicitly control iwd startup via `IWD(True)`.

### `sources/base-system/iwd/autotests/testConnectAutoconnect/open_network_test.py`
- **Purpose:** Tests open-network connect and autoconnect with profile pre-seeded.
- **Important symbols/configuration:** `test_open`, `setUp` copies `ssidOpen.open`, `tearDown` clears storage.
- **Dependencies:** `validation.TestConnectAutoConnect`, `IWD` storage helpers.
- **Integration role:** Baseline non-authenticated connectivity/autoconnect behavior.
- **Risks:** Docstring table suggests one “config absent” case, but `setUp` always seeds config; behavior may differ from comment intent.
- **Study notes:** Uses `validate('ssidOpen', False)` then `validate('ssidOpen', True)` to cover manual connect and autoconnect paths.

### `sources/base-system/iwd/autotests/testConnectAutoconnect/ssidEAP-Other.8021x`
- **Purpose:** Client-side 802.1X profile intentionally using unsupported EAP.
- **Important symbols/configuration:** `[Security]`, `EAP-Method=UNSUPPORTED`.
- **Dependencies:** iwd profile parser and EAP method support checks.
- **Integration role:** Negative fixture for `NotSupportedEx` validation.
- **Risks:** If parser behavior changes (reject at parse time vs connect time), test expectations may need updates.
- **Study notes:** Minimal file by design; isolates unsupported-method handling.

### `sources/base-system/iwd/autotests/testConnectAutoconnect/ssidEAP-Other.conf`
- **Purpose:** Hostapd config for enterprise AP (`ssidEAP-Other`).
- **Important symbols/configuration:** WPA-EAP/802.1X server mode, cert/key paths, `eap_user_file`.
- **Dependencies:** hostapd, generated certs/secrets under `/tmp/certs` and `/tmp/secrets`.
- **Integration role:** AP-side counterpart to unsupported-client-EAP test.
- **Risks:** Hardcoded `/tmp` assets are environment-sensitive; missing files fail setup, not test logic.
- **Study notes:** Server advertises EAP-capable AP regardless of client’s unsupported method.

### `sources/base-system/iwd/autotests/testConnectAutoconnect/ssidEAP-TLS.8021x`
- **Purpose:** Valid client 802.1X TLS profile fixture.
- **Important symbols/configuration:** `EAP-Method=TLS`, CA cert, client cert/key, `EAP-Identity`.
- **Dependencies:** iwd TLS/EAP implementation; `/tmp/certs` assets.
- **Integration role:** Positive fixture for successful enterprise connect/autoconnect.
- **Risks:** Certificate path/key format issues can masquerade as connectivity regressions.
- **Study notes:** Uses PKCS#8 client key (`cert-client-key-pkcs8.pem`), relevant for parser/crypto compatibility.

### `sources/base-system/iwd/autotests/testConnectAutoconnect/ssidEAP-TLS.conf`
- **Purpose:** Hostapd config for enterprise TLS AP (`ssidEAP-TLS`).
- **Important symbols/configuration:** `wpa=3`, `wpa_key_mgmt=WPA-EAP`, `ieee8021x=1`, cert/key/eap user paths.
- **Dependencies:** hostapd EAP server + matching cert material.
- **Integration role:** AP-side positive environment for `ssidEAP-TLS.8021x`.
- **Risks:** Cert mismatch between AP and client trust chain causes auth failure unrelated to autoconnect logic.
- **Study notes:** Structurally same as `ssidEAP-Other.conf`; only SSID differs for scenario separation.

### `sources/base-system/iwd/autotests/testConnectAutoconnect/ssidOpen.conf`
- **Purpose:** Hostapd config for open AP.
- **Important symbols/configuration:** `ssid=ssidOpen`, no WPA/EAP directives.
- **Dependencies:** hostapd basic AP mode.
- **Integration role:** Simplest connectivity fixture for open-network tests.
- **Risks:** Very low; mainly susceptible to channel/radio conflicts.
- **Study notes:** Good control case to distinguish auth issues from scan/association issues.

### `sources/base-system/iwd/autotests/testConnectAutoconnect/ssidOpen.open`
- **Purpose:** Stored iwd profile placeholder for open SSID.
- **Important symbols/configuration:** Empty file content.
- **Dependencies:** iwd profile discovery by filename/type.
- **Integration role:** Presence in storage marks network as configured for autoconnect tests.
- **Risks:** Empty format assumptions depend on iwd accepting open profiles without explicit keys.
- **Study notes:** Used by `open_network_test.setUp()` to enforce configured-at-start state.

### `sources/base-system/iwd/autotests/testConnectAutoconnect/ssidWPA.conf`
- **Purpose:** Hostapd config for WPA-PSK AP.
- **Important symbols/configuration:** `wpa=1`, `wpa_pairwise=TKIP`, `wpa_passphrase=secret123`.
- **Dependencies:** hostapd WPA support; test PSK agent must provide matching passphrase.
- **Integration role:** Fixture for WPA connect/autoconnect path in `wpa_network_test.py`.
- **Risks:** TKIP-only config is legacy; future defaults/policy hardening may reject or warn.
- **Study notes:** Passphrase matches `PSKAgent("secret123")` in validation flow.

### `sources/base-system/iwd/autotests/testConnectAutoconnect/validation.py`
- **Purpose:** Shared validation helper implementing connect/autoconnect workflows.
- **Important symbols/configuration:** `TestConnectAutoConnect` methods `check_connect`, `check_autoconnect`, `validate_connection`, `validate`; uses `IWD(True)`, `PSKAgent`, state waits.
- **Dependencies:** `../util/iwd` API (`DeviceState` names referenced in wait condition strings), unittest assertions.
- **Integration role:** Central execution logic reused by open/WPA/8021X test drivers; reduces duplication and standardizes assertions.
- **Risks:** String-based wait conditions are brittle to API/state-name changes; imports `NetworkType` but unused.
- **Study notes:** `check_autoconnect` disconnects only in success path, then always waits for disconnected state; exception-path semantics depend on iwd behavior.

### `sources/base-system/iwd/autotests/testConnectAutoconnect/wpa_network_test.py`
- **Purpose:** Tests WPA network connect and autoconnect using PSK agent.
- **Important symbols/configuration:** `test_wpa`, `validate('ssidWPA', False, None, True)` and `validate('ssidWPA', True, None, True)`, final `IWD.clear_storage()`.
- **Dependencies:** `validation.TestConnectAutoConnect`, iwd PSK agent flow.
- **Integration role:** Covers authenticated non-enterprise path complementary to open and 802.1X tests.
- **Risks:** Lacks `setUp/tearDown`; cleanup happens at end of test only, so interrupted runs may leak storage state.
- **Study notes:** Explicit `use_agent=True` is required for passphrase provisioning in both connect modes.

