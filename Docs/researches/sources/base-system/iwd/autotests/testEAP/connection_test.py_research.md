# Research: sources/base-system/iwd/autotests/testEAP/connection_test.py

Source group: `group-003398-58c8ca231477`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/iwd/autotests/testEAP/connection_test.py`
- **Purpose**: End-to-end autotest suite for IWD EAP connectivity against a local hostapd EAP server, covering many EAP variants (AKA/AKA’/SIM/MSCHAPv2/PEAP/PWD/TLS/TTLS).
- **Important symbols**:
  - `Test(unittest.TestCase)`: main suite container.
  - `copy_network()` / `remove_network()`: manage `.8021x` profiles in IWD storage and assert known-network presence/absence.
  - `validate_connection(wd, *secrets)`: shared connect/reauth/disconnect flow; optionally registers `PSKAgent` for secret prompts.
  - `test_eap_*` methods: scenario matrix and variant-specific setup.
  - `setUpClass` / `tearDownClass`: initialize shared `IWD()` and `HostapdCLI()`, clear storage.
- **Key behavior/config coupling**:
  - Assumes SSID is always `ssidEAP` and network type is `NetworkType.eap`.
  - Uses string-based async conditions (`wait_for_object_condition`) for connected/disconnected checks.
  - Triggers server-side reauth via `self.hostapd.eapol_reauth(device.address)`.
  - `ofonod` gate controls SIM/AKA-related tests.
- **Dependencies**:
  - Local test utilities/modules: `iwd`, `testutil`, `hostapd`, `config.ctx`.
  - External telecom/auth stack: `ofono.Ofono`, `hlrauc.AuthCenter`.
  - Python stdlib: `unittest`, `traceback`, `typing.Iterable`.
- **Integration role**: Core behavioral verifier for EAP support in the iwd autotest harness, integrating client config profiles, AP config, SIM auth backend, and interface-state checks.
- **Risks / fragility**:
  - Heavy environment dependency (`ofonod`, SIM DB/socket paths, certs/secrets in `/tmp`).
  - Potential flakiness from async state waits and real reauth timing.
  - Cleanup depends on fixed SSID naming; stale profiles with other names are not removed here.
  - Broad `except Exception` wraps can hide original failure type (though traceback is printed).
- **Study notes**:
  - Start with `validate_connection()` as the canonical flow.
  - Map each `test_eap_*` to required profile files and external prerequisites.
  - Confirm where `DeviceState` is defined/imported in test harness (used in condition string).

### `sources/base-system/iwd/autotests/testEAP/hw.conf`
- **Purpose**: Testbed/harness setup descriptor for the EAP autotest group.
- **Important configuration**:
  - `[SETUP]`
  - `num_radios=2`: requires two radios in test environment.
  - `sim_keys=ofono`: SIM key/auth path expected through ofono integration.
  - `[HOSTAPD]`
  - `rad0=ssidEAP.conf`: binds AP config file for radio 0.
- **Dependencies**: Consumed by the autotest runner/infrastructure that provisions radios and hostapd.
- **Integration role**: Connects this test suite to physical/virtual radio topology and AP config selection.
- **Risks**:
  - Hard requirement on multi-radio setup may fail on minimal CI/lab hosts.
  - Implicit dependency on valid ofono-backed SIM key path.
- **Study notes**:
  - Verify harness semantics for `rad0` mapping and whether `rad1` is implicitly client-side.
  - Cross-check with runner docs for `sim_keys` accepted values.

### `sources/base-system/iwd/autotests/testEAP/ssidEAP-PWD.8021x`
- **Purpose**: IWD network profile for EAP-PWD test case.
- **Important configuration**:
  - `[Security]`
  - `EAP-Method=PWD`
  - `EAP-Identity=pwd@example.com`
  - `EAP-Password=Password`
  - `[Settings]`
  - `AutoConnect=false` (forces explicit connect path in tests).
- **Dependencies**: Parsed by IWD when copied into storage by `copy_network()`.
- **Integration role**: Input fixture used by `test_eap_pwd()` in `connection_test.py`.
- **Risks**:
  - Plaintext credentials in fixture (acceptable for test, not production).
  - Tight coupling to server-side user database entries.
- **Study notes**:
  - Compare with other `.8021x` fixtures to understand secret-source patterns (inline vs agent-provided).

### `sources/base-system/iwd/autotests/testEAP/ssidEAP.conf`
- **Purpose**: hostapd EAP AP/server config used for the `ssidEAP` test network.
- **Important configuration**:
  - Radio/SSID: `hw_mode=g`, `channel=1`, `ssid=ssidEAP`.
  - Security mode: `wpa=3`, `wpa_key_mgmt=WPA-EAP`, `ieee8021x=1`, `eap_server=1`.
  - EAP credentials/certs: `eap_user_file=/tmp/secrets/eap-user.text`, CA/server cert/key paths under `/tmp/certs`.
  - SIM/AKA backend: `eap_sim_db=unix:/tmp/hlrauc.sock`, `eap_sim_aka_result_ind=1`.
- **Dependencies**: hostapd with built-in EAP server features; filesystem assets under `/tmp`; hlrauc socket for SIM/AKA auth flows.
- **Integration role**: Server-side counterpart to all client `.8021x` profiles exercised in the Python suite.
- **Risks**:
  - Absolute `/tmp` paths are ephemeral and environment-sensitive.
  - Certificate/key mismatch or missing files will break many test variants.
  - Channel/mode assumptions may conflict with local RF constraints.
- **Study notes**:
  - Validate generated `/tmp/secrets` and `/tmp/certs` lifecycle in the surrounding test harness.
  - Confirm `wpa=3` intent in this harness (mixed WPA/WPA2 behavior) against expected iwd test matrix.

