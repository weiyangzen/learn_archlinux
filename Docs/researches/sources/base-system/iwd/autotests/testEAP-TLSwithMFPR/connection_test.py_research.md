# Research: sources/base-system/iwd/autotests/testEAP-TLSwithMFPR/connection_test.py

Source group: `group-003402-51e3cf3d91ff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/iwd/autotests/testEAP-TLSwithMFPR/connection_test.py`

**Purpose**
- End-to-end autotest for iwd EAP-TLS association to `ssidEAP-TLS`, including connect and disconnect state transitions.

**Important symbols / flow**
- `IWD()` creates test controller/session.
- `wd.list_devices(1)` expects exactly one usable test STA device (uses first entry).
- `device.get_ordered_network('ssidEAP-TLS')` selects target SSID.
- Asserts `ordered_network.type == NetworkType.eap` to validate security classification before connect.
- Uses `wait_for_object_condition(...)` with string expressions:
  - precondition: network not connected
  - post-connect: `obj.state == DeviceState.connected`
  - post-disconnect: network not connected again
- `setUpClass`: `IWD.copy_to_storage('ssidEAP-TLS.8021x')` installs client profile.
- `tearDownClass`: `IWD.clear_storage()` cleans persisted test credentials/config.

**Dependencies**
- Internal test utility path `../util` and module `iwd`.
- iwd test DBus/object model (`network_object`, `DeviceState`, connect/disconnect semantics).
- Profile file `ssidEAP-TLS.8021x` must exist and reference valid cert/key files.

**Integration role**
- Validates interplay of iwd client config + AP config (hostapd with PMF required) for EAP-TLS handshake and lifecycle correctness.

**Risks / fragility**
- `devices[0]` assumes deterministic device ordering and presence.
- Condition string references `DeviceState` without explicit import in this file; relies on evaluator scope in helper.
- No explicit timeout handling shown here; failures may surface as generic wait timeouts.
- Test assumes external cert material paths are already provisioned.

**Study notes**
- This is a behavior test, not unit-isolated: success depends on surrounding harness (radios, hostapd, cert/secrets staging).
- Good file to trace for iwd test idioms: storage setup, ordered network lookup, DBus condition polling.

---

## `sources/base-system/iwd/autotests/testEAP-TLSwithMFPR/hw.conf`

**Purpose**
- Declares hardware/topology requirements for this autotest scenario.

**Important configuration**
- `[SETUP] num_radios=2`: testbed needs two radios.
- `[HOSTAPD] rad0=ssidEAP-TLS.conf`: binds AP config file to radio 0.

**Dependencies**
- Harness/parser that interprets `hw.conf`.
- `ssidEAP-TLS.conf` must be present and valid hostapd syntax.

**Integration role**
- Connects generic test runner to concrete AP instantiation for this case.

**Risks**
- Hard requirement on radio count can make test non-portable to smaller CI environments.
- Implicit assumptions about which radio acts as AP vs STA are external to this file.

**Study notes**
- Minimal but critical glue: without this mapping, Python test logic has no AP target.

---

## `sources/base-system/iwd/autotests/testEAP-TLSwithMFPR/ssidEAP-TLS.8021x`

**Purpose**
- iwd client network profile for EAP-TLS authentication.

**Important configuration**
- `[Security]`
  - `EAP-Method=TLS`
  - `EAP-TLS-CACert`, `EAP-TLS-ClientCert`, `EAP-TLS-ClientKey`: filesystem paths for trust anchor + client identity.
  - `EAP-Identity=tls@example.com`
- `[Settings] AutoConnect=False`: prevents background auto-join; test controls connect timing explicitly.

**Dependencies**
- Certificate/key files at `/tmp/certs/...` with readable permissions and matching PKI chain.
- iwd profile parser and TLS stack support.

**Integration role**
- Consumed by `IWD.copy_to_storage(...)` in test setup; drives client-side EAP-TLS credentials during association.

**Risks**
- Absolute `/tmp` paths are environment-sensitive and ephemeral.
- Key format expectation (`...-pkcs8.pem`) must match iwd requirements; mismatch causes auth failure.
- Identity/cert mismatch may fail against stricter RADIUS/eap_server checks.

**Study notes**
- This file intentionally disables autoconnect to make state assertions deterministic in `connection_test.py`.

---

## `sources/base-system/iwd/autotests/testEAP-TLSwithMFPR/ssidEAP-TLS.conf`

**Purpose**
- hostapd AP configuration for WPA2-Enterprise (802.1X/EAP) with Management Frame Protection required.

**Important configuration**
- Basic AP: `hw_mode=g`, `channel=1`, `ssid=ssidEAP-TLS`.
- Enterprise auth:
  - `wpa=2`, `ieee8021x=1`, `eap_server=1`
  - `eap_user_file=/tmp/secrets/eap-user.text`
  - `ca_cert`, `server_cert`, `private_key` paths
- PMF required:
  - `ieee80211w=2` (mandatory PMF/MFP)
  - `wpa_key_mgmt=WPA-EAP-SHA256` (PMF-capable AKM)
  - `wpa_pairwise=CCMP`

**Dependencies**
- hostapd build/features for WPA-EAP-SHA256 and 802.11w.
- Cert/key/user files under `/tmp` must be staged by harness.

**Integration role**
- Supplies AP-side constraints that this test specifically targets: EAP-TLS success under required PMF.

**Risks**
- If client or driver lacks PMF support, connection should fail (expected by policy, but may look like generic auth failure).
- Hardcoded channel/mode may conflict with regulatory or RF constraints in some labs.
- File path coupling to `/tmp` makes setup ordering critical.

**Study notes**
- `ieee80211w=2` + `WPA-EAP-SHA256` is the key differentiator of this testcase versus generic EAP-TLS tests.

