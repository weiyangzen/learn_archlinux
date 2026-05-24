# Research: sources/base-system/iwd/autotests/testEAP-TLS-Frag/connection_test.py

Source group: `group-003400-ddd82785d40a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/iwd/autotests/testEAP-TLS-Frag/connection_test.py`
**Purpose**
- End-to-end autotest validating that an IWD client can connect/disconnect to an `EAP-TLS` SSID under forced small-packet conditions (paired with test configs that set MTU/fragment size to 100).

**Important symbols / behavior**
- `IWD()`: test harness entrypoint to control/query wireless devices.
- `wd.list_devices(1)`: expects at least one test device; immediately uses index `0`.
- `device.get_ordered_network('ssidEAP-TLS')`: finds target network for this scenario.
- `self.assertEqual(ordered_network.type, NetworkType.eap)`: sanity-check that SSID is treated as EAP.
- Condition waits:
  - `'not obj.connected'` before connect and after disconnect.
  - `'obj.state == DeviceState.connected'` after connect.
- `setUpClass`: `IWD.copy_to_storage('ssidEAP-TLS.8021x')` injects client EAP profile.
- `tearDownClass`: `IWD.clear_storage()` cleans test artifacts.

**Dependencies**
- Python `unittest`.
- Local test utility module path `../util` and `iwd` bindings/classes.
- External config files in same test directory (`.8021x`, hostapd config, `main.conf`, `hw.conf`).

**Integration role**
- Orchestrates the client side; relies on harness provisioning AP/radios via `hw.conf` + hostapd config and IWD daemon behavior via `main.conf`.

**Risks / fragility**
- Hard-coded `devices[0]` can fail if no device is available.
- String-based condition expressions are brittle and may hide symbol-scope issues (notably `DeviceState` is referenced but not explicitly imported in this file).
- Timeout/retry behavior is implicit in `wait_for_object_condition`; failures may be environment-sensitive.

**Study notes**
- This is a “happy-path” connectivity test, not negative/error-path coverage.
- Main verification points are network type, connected state transition, and clean disconnect transition.

---

## `sources/base-system/iwd/autotests/testEAP-TLS-Frag/hw.conf`
**Purpose**
- Testbed topology definition for the autotest harness.

**Important symbols / configuration**
- `[SETUP] num_radios=2`: requests two radios in the test environment.
- `[HOSTAPD] rad0=ssidEAP-TLS.conf`: binds radio 0 to the AP configuration file.

**Dependencies**
- Harness parser for `hw.conf`.
- `ssidEAP-TLS.conf` must exist and be consumable by hostapd.

**Integration role**
- Provides infrastructure side setup required before `connection_test.py` runs.

**Risks**
- If harness cannot provision two radios, test may fail before functional validation.
- Implicit assumption that `rad0` is available/mapped correctly.

**Study notes**
- Only one AP config is declared despite `num_radios=2`; second radio is likely reserved for station/client side by framework convention (not explicit here).

---

## `sources/base-system/iwd/autotests/testEAP-TLS-Frag/main.conf`
**Purpose**
- Overrides IWD EAP runtime behavior for this scenario.

**Important symbols / configuration**
- `[EAP] MTU=100`: forces small EAP packet size to exercise TLS fragmentation paths.

**Dependencies**
- IWD must load this config for test scope.

**Integration role**
- Client-side counterpart to AP-side `fragment_size=100`; together they intentionally stress EAP-TLS fragmentation handling.

**Risks**
- Small MTU can expose timing/interop instability and increase test flakiness in slower environments.

**Study notes**
- This is the key “frag” lever on the IWD side.

---

## `sources/base-system/iwd/autotests/testEAP-TLS-Frag/ssidEAP-TLS.8021x`
**Purpose**
- IWD network profile for authenticating to `ssidEAP-TLS` using certificate-based EAP-TLS.

**Important symbols / configuration**
- `[Security]`
  - `EAP-Method=TLS`
  - `EAP-TLS-CACert=/tmp/certs/cert-ca.pem`
  - `EAP-TLS-ClientCert=/tmp/certs/cert-client.pem`
  - `EAP-TLS-ClientKey=/tmp/certs/cert-client-key-pkcs8.pem`
  - `EAP-Identity=tls@example.com`
- `[Settings] AutoConnect=False`: prevents background auto-join; test controls connect timing explicitly.

**Dependencies**
- Certificate/key files under `/tmp/certs` must be provisioned by harness.
- Copied into IWD storage by `setUpClass`.

**Integration role**
- Supplies client credentials/identity for EAP-TLS handshake against hostapd EAP server.

**Risks**
- Path/cert mismatch or key format mismatch (PKCS#8 expected) will break auth.
- Static identity may be fine for test but not representative of dynamic enterprise identities.

**Study notes**
- Strongly coupled to test PKI fixture; not a generic profile.

---

## `sources/base-system/iwd/autotests/testEAP-TLS-Frag/ssidEAP-TLS.conf`
**Purpose**
- hostapd AP + built-in EAP server configuration for the fragmentation test network.

**Important symbols / configuration**
- Basic radio/SSID:
  - `hw_mode=g`, `channel=1`, `ssid=ssidEAP-TLS`
- Fragmentation trigger:
  - `fragment_size=100`
- WPA-Enterprise/EAP server:
  - `wpa=3`
  - `wpa_key_mgmt=WPA-EAP`
  - `ieee8021x=1`
  - `eap_server=1`
  - `eap_user_file=/tmp/secrets/eap-user.text`
- TLS server credentials:
  - `ca_cert=/tmp/certs/cert-ca.pem`
  - `server_cert=/tmp/certs/cert-server.pem`
  - `private_key=/tmp/certs/cert-server-key.pem`

**Dependencies**
- hostapd with EAP/TLS support.
- Secrets and cert material in `/tmp/secrets` and `/tmp/certs`.

**Integration role**
- Provides the authenticator side of EAP-TLS, aligned with client profile and MTU settings to force fragmented exchanges.

**Risks**
- `wpa=3` behavior depends on hostapd build/version interpretation.
- Hard-coded file paths require strict fixture setup.
- Channel/mode are fixed and may conflict with local RF constraints in non-isolated environments.

**Study notes**
- This file is the AP-side anchor of the test; its `fragment_size` mirrors `main.conf` MTU intent for deterministic fragmentation.

