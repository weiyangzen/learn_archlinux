# Research: sources/base-system/iwd/autotests/testClientNonInteractive/eap-user-ttls-mschap.text

Source group: `group-003392-e0a5a3494d51`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/iwd/autotests/testClientNonInteractive/connect_command_test.py`
- **Purpose:** End-to-end unittest coverage for `iwctl` non-interactive connect flows (PSK and 802.1X) plus CLI failure paths.
- **Important symbols/configuration:**
- `Test.check_connection_success(ssid)`: waits for device connected state, then disconnects and verifies network object disconnect state.
- `Test.establish_network(ssid)`: primes network discovery/order before connect commands.
- `test_connection_with_passphrase()`: verifies connect fails without credentials (`-d` path) and succeeds with `-P passphrase`.
- `test_connection_with_username_and_password()`: validates `-u user -p password` path.
- `test_connection_with_password()`: validates password-only `-p` path (with identity preconfigured in profile).
- `test_connection_failure()`, `test_invalid_command_line_option()`, `test_invalid_command()`: negative CLI behavior checks via `CalledProcessError`.
- `setUpClass()`: copies `.8021x` profiles into IWD storage; initializes `IWD()` controller.
- `tearDownClass()`: clears IWD storage.
- **Dependencies:**
- Internal test utilities: `iwd`, `IWD`, `testutil`, `config.ctx`.
- External runtime: `iwctl` CLI, D-Bus/device state model (`DeviceState.connected`), `subprocess`.
- **Integration role:** Core orchestrator for this test directory; consumes AP/auth configs and validates client behavior against live test radios.
- **Risks:**
- Assumes exactly one visible target device at call sites (`list_devices(1)[0]`); fragile under extra devices/noise.
- Timing/state waits rely on backend stability; potential flakiness in CI under slow association/auth.
- Comment says “--dontaks” (likely typo for `--dontask`), which may confuse maintainers.
- **Study notes:** Map each test to corresponding SSID/profile pair (`ssidPassphrase`, `ssidUNameAndPWord`, `ssidPWord`) to understand credential source precedence (CLI vs stored profile).

### `sources/base-system/iwd/autotests/testClientNonInteractive/eap-user-ttls-mschap.text`
- **Purpose:** Hostapd EAP user database for TTLS/MSCHAP authentication during test AP operation.
- **Important symbols/configuration:**
- Enables TTLS users in phase 1.
- Defines phase 2 credential tuple: `"user"` with `TTLS-MSCHAP` and password `"password"`.
- **Dependencies:** Referenced by hostapd configs via `eap_user_file=/tmp/eap-user-ttls-mschap.text`.
- **Integration role:** Server-side credential authority matched by client `.8021x` identity/password inputs.
- **Risks:** Any mismatch with client identity/password (`user`/`password`) will convert positive tests into failures.
- **Study notes:** This file is central to both username+password and password-only client test variants.

### `sources/base-system/iwd/autotests/testClientNonInteractive/hw.conf`
- **Purpose:** Testbed topology definition for multi-radio setup and AP config assignment.
- **Important symbols/configuration:**
- `num_radios=4`.
- Hostapd mapping: `rad0 -> ssidPassphrase.conf`, `rad1 -> ssidUNameAndPWord.conf`, `rad2 -> ssidPWord.conf`.
- **Dependencies:** Consumed by harness that provisions radios/hostapd instances.
- **Integration role:** Binds logical SSID scenarios to physical/virtual radios used by `connect_command_test.py`.
- **Risks:** Unused `rad3` may indicate reserved capacity or stale config; mismatched radio availability can break suite startup.
- **Study notes:** Useful first file when diagnosing “SSID not found” or wrong auth-mode selection in this group.

### `sources/base-system/iwd/autotests/testClientNonInteractive/ssidPWord.8021x`
- **Purpose:** Client-side IWD network profile for TTLS/MSCHAP where phase-2 identity is stored, password supplied at runtime.
- **Important symbols/configuration:**
- `EAP-Method=TTLS`, `EAP-TTLS-Phase2-Method=Tunneled-MSCHAP`.
- Outer identity `EAP-Identity=anonymous`.
- Inner identity preset: `EAP-TTLS-Phase2-Identity=user`.
- `AutoConnect=False` prevents unsolicited connection attempts.
- **Dependencies:** Copied into IWD storage in test setup; paired with `ssidPWord.conf` AP.
- **Integration role:** Enables `test_connection_with_password()` to pass with only `-p password`.
- **Risks:** If inner identity changes or is absent, password-only CLI path may fail unexpectedly.
- **Study notes:** Demonstrates credential split between stored profile and CLI flag.

### `sources/base-system/iwd/autotests/testClientNonInteractive/ssidPWord.conf`
- **Purpose:** Hostapd AP config for WPA-EAP TTLS/MSCHAP test network `ssidPWord`.
- **Important symbols/configuration:**
- SSID and RF: `ssid=ssidPWord`, `hw_mode=g`, `channel=1`.
- Security: `wpa=3`, `wpa_key_mgmt=WPA-EAP`, `ieee8021x=1`, `eap_server=1`.
- EAP backend and TLS materials: `eap_user_file`, `ca_cert`, `server_cert`, `private_key` in `/tmp/...`.
- **Dependencies:** Requires cert/key artifacts and EAP user file staged in `/tmp`.
- **Integration role:** Server endpoint for password-only 802.1X client test.
- **Risks:** Missing `/tmp/certs/*` or wrong file permissions causes auth/server startup failures.
- **Study notes:** Compare with `ssidUNameAndPWord.conf`; they are structurally identical except SSID.

### `sources/base-system/iwd/autotests/testClientNonInteractive/ssidPassphrase.conf`
- **Purpose:** Hostapd AP config for legacy WPA-PSK passphrase scenario.
- **Important symbols/configuration:**
- `ssid=ssidPassphrase`, `wpa=1`, `wpa_pairwise=TKIP`, `wpa_passphrase=passphrase`.
- RF: `hw_mode=g`, `channel=1`.
- **Dependencies:** Used by radio mapping in `hw.conf` and PSK tests in Python.
- **Integration role:** Baseline non-802.1X path for validating `iwctl -P` behavior and wrong-passphrase failure.
- **Risks:** TKIP/WPA1 is legacy; environment hardening might disable it and break tests.
- **Study notes:** Distinct from EAP cases; credentials are fully CLI-supplied (`-P`) in this suite.

### `sources/base-system/iwd/autotests/testClientNonInteractive/ssidUNameAndPWord.8021x`
- **Purpose:** Client-side IWD profile for TTLS/MSCHAP with identity stored but password intentionally omitted.
- **Important symbols/configuration:**
- Same TTLS/MSCHAP base as other 802.1X profile.
- Includes `EAP-TTLS-Phase2-Identity=user`.
- Password line commented: `#EAP-TTLS-Phase2-Password=password`.
- `AutoConnect=False`.
- **Dependencies:** Copied into storage by setup; paired with CLI `-u/-p` inputs.
- **Integration role:** Forces test to exercise explicit runtime username/password provisioning.
- **Risks:** If password is accidentally uncommented, it weakens coverage of non-interactive credential injection.
- **Study notes:** This profile is intentionally incomplete by design to validate CLI credentials path.

### `sources/base-system/iwd/autotests/testClientNonInteractive/ssidUNameAndPWord.conf`
- **Purpose:** Hostapd WPA-EAP TTLS/MSCHAP AP config for `ssidUNameAndPWord`.
- **Important symbols/configuration:**
- Same EAP/TLS server settings pattern as `ssidPWord.conf`.
- SSID-specific binding: `ssid=ssidUNameAndPWord`.
- **Dependencies:** Requires `/tmp/eap-user-ttls-mschap.text` and `/tmp/certs/*`.
- **Integration role:** Server counterpart for username+password CLI test.
- **Risks:** Shared dependency failures (certs/user file) will impact multiple tests simultaneously.
- **Study notes:** Symmetry with `ssidPWord.conf` helps isolate client-profile/CLI differences from AP behavior.

