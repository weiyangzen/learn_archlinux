# Research: sources/base-system/iwd/autotests/testEAD/connection_test.py

Source group: `group-003397-8932e8027a56`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/iwd/autotests/testEAD/connection_test.py`
- **Purpose**
  - End-to-end autotest validating that `ead` (Ethernet authentication daemon) can bring a wired adapter to `connected` and `authenticated` state using test credentials/config.
- **Important symbols / flow**
  - `ctx.start_process(['ead', '-i', 'eth1', '-d'], env=env)`: launches `ead` on `eth1` with debug mode.
  - `env['STATE_DIRECTORY'] = '/tmp/ead'`: isolates runtime state to a temp test directory.
  - `EAD().list_adapters(1)[0]`: fetches first adapter object from daemon-facing API.
  - `IWD._wait_for_object_condition(adapter, 'obj.connected == True')` and then `authenticated`: async polling for state transitions.
  - `setUpClass` / `tearDownClass`: create/remove `/tmp/ead`, copy/clear `default.8021x` profile.
- **Dependencies**
  - Python stdlib: `unittest`, `os`, `sys`, `shutil`.
  - Test infra modules from `../util`: `iwd.IWD`, `config.ctx`, `ead.EAD`.
  - External binary/process: `ead`.
  - Relies on the test network setup (`eth1` side) defined by harness config files.
- **Integration role**
  - Acts as the active assertion layer for the `testEAD` scenario; other files provide auth and host/radius config inputs consumed by harness and daemon.
- **Risks / fragility**
  - Hard-coded paths (`/tmp/ead`) and interface (`eth1`) can collide with environment differences.
  - Uses private-looking helper `IWD._wait_for_object_condition`; API changes may silently break tests.
  - No explicit timeout/error detail here; failures may be opaque if underlying wait helper is minimal.
- **Study notes**
  - Check `EAD.list_adapters()` object model to confirm what `connected/authenticated` map to on D-Bus/internal state.
  - Inspect `ctx.start_process/stop_process` behavior for cleanup guarantees on failure paths.

---

### `sources/base-system/iwd/autotests/testEAD/default.8021x`
- **Purpose**
  - 802.1X client profile used by test-side daemon state storage.
- **Important configuration**
  - `[Security]`
  - `EAP-Method=MSCHAPV2`
  - `EAP-Identity=mschapv2@example.com`
  - `EAP-Password=Password`
  - `[Settings] AutoConnect=false`
- **Dependencies**
  - Consumed via `IWD.copy_to_storage(..., storage_dir='/tmp/ead')` in test setup.
  - Must align with RADIUS/EAP server user data (`wired.conf` points to `/tmp/secrets/eap-user.text`).
- **Integration role**
  - Supplies client credentials/policy so `ead` can perform wired 802.1X authentication attempt.
- **Risks**
  - Plaintext password in test artifact (acceptable in test fixtures but sensitive pattern).
  - Credential mismatch with server-side test secrets causes auth failure with little context from this file alone.
- **Study notes**
  - Verify expected identity/password pair in referenced `eap-user.text` fixture when troubleshooting failures.

---

### `sources/base-system/iwd/autotests/testEAD/hw.conf`
- **Purpose**
  - Test harness hardware/runtime setup override for wired EAD test.
- **Important configuration**
  - `[SETUP] num_radios=0`: indicates no Wi-Fi radios required.
  - `[SETUP] start_iwd=0`: do not auto-start iwd daemon for this test.
  - `[HOSTAPD] radius_server=wired.conf`: hostapd/radius side should use wired-specific config file.
- **Dependencies**
  - Parsed by broader autotest harness (not shown here).
  - Couples to local `wired.conf`.
- **Integration role**
  - Ensures environment is wired-auth focused, minimizing unrelated wireless daemon interactions.
- **Risks**
  - Assumes harness honors these keys exactly; schema drift can invalidate setup silently.
  - `start_iwd=0` may surprise tests that implicitly expect iwd-side services.
- **Study notes**
  - Confirm parser semantics for `radius_server=` in harness code to see whether path is relative to test dir.

---

### `sources/base-system/iwd/autotests/testEAD/wired.conf`
- **Purpose**
  - Hostapd wired-mode + embedded EAP/RADIUS server configuration backing the client auth test.
- **Important configuration**
  - `interface=eth0`, `driver=wired`: wired authenticator side on `eth0`.
  - `ieee8021x=1`, `eap_server=1`: enable 802.1X and internal EAP server.
  - `eap_reauth_period=3600`, `use_pae_group_addr=1`: reauth and PAE behavior.
  - `radius_server_clients=/tmp/certs/radius-clients.text`
  - `eap_user_file=/tmp/secrets/eap-user.text`
  - `radius_server_auth_port=1812`
  - Logging knobs: `logger_stdout=-1`, `logger_stdout_level=1`.
- **Dependencies**
  - Requires fixture files under `/tmp/certs` and `/tmp/secrets`.
  - Network topology must map peer interface (`eth1` in test) to this `eth0` authenticator context.
- **Integration role**
  - Provides server-side auth behavior that must match `default.8021x` client settings.
- **Risks**
  - Absolute `/tmp/...` fixture paths are environment-sensitive.
  - Port `1812` conflicts possible if parallel RADIUS services run.
  - Interface naming assumptions (`eth0`) can break on systems using predictable names.
- **Study notes**
  - For failures, first validate fixture file presence and interface mapping before protocol-level debugging.

