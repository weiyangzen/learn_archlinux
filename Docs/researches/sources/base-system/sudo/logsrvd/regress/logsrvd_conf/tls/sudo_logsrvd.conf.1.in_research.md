# Research: sources/base-system/sudo/logsrvd/regress/logsrvd_conf/tls/sudo_logsrvd.conf.1.in

Source group: `group-008311-631a646bfa54`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/sudo/logsrvd/regress/logsrvd_conf/tls/sudo_logsrvd.conf.1.in`
- **Purpose**: Regression test config template for `sudo_logsrvd` with dual listeners (plaintext + TLS), relay mode enabled, and local I/O/event logging enabled.
- **Important symbols/configuration**:
  - `[server]`: `listen_address = *:30343` and `*:30344(tls)`, `server_log = syslog`, `tls_verify = true`, `tls_checkpeer = false`.
  - TLS material: `tls_cacert`, `tls_cert`, `tls_key`, `tls_dhparams`, plus explicit TLS 1.2/1.3 cipher settings.
  - `[relay]`: `relay_host = 127.0.0.1(tls)`, `store_first = true`, retry/timeout/keepalive set.
  - `[iolog]`: `iolog_dir=/var/log/sudo-io`, `iolog_flush=true`, `iolog_compress=false`, `log_passwords=true`, `passprompt_regex` defined.
  - `[eventlog]`: `log_type=syslog`, `log_exit=true`, `log_format=sudo`.
  - `[syslog]`: `facility=auth`, `server_facility=daemon`, `maxlen=960`.
- **Dependencies**:
  - `sudo_logsrvd` config parser and relay subsystem.
  - OpenSSL/TLS runtime and PEM files under `regress/logsrvd_conf/`.
  - Syslog availability and writable runtime/log paths (`/var/run/sudo`, `/var/log/...`).
- **Integration role**:
  - Acts as a “secure-ish default” TLS relay fixture in regress tests, with store-and-forward behavior and syslog-based event logging.
- **Risks / edge cases**:
  - `tls_checkpeer=false` allows unauthenticated clients on TLS port.
  - `log_passwords=true` can capture plaintext secrets in I/O logs.
  - Hardcoded filesystem paths may fail in restricted test environments.
- **Study notes**:
  - Useful baseline to compare against stricter/looser TLS permutations in sibling fixtures.
  - Confirms behavior when both plaintext and TLS listeners coexist.

## `sources/base-system/sudo/logsrvd/regress/logsrvd_conf/tls/sudo_logsrvd.conf.2.in`
- **Purpose**: Alternate regression template that flips several security/logging switches to exercise different TLS and eventlog behavior.
- **Important symbols/configuration**:
  - `[server]`: binds explicitly to `172.0.0.1` on plaintext/TLS ports, `server_log=stderr`, `tls_verify=false`, `tls_checkpeer=true`.
  - `[relay]`: still relays via `127.0.0.1(tls)`, `store_first=true`, but relay-side `tls_verify=true`, `tls_checkpeer=false`.
  - `[eventlog]`: `log_type=none`, `log_exit=true`, `log_format=json`.
  - `[syslog]`: `facility=daemon` (event messages disabled, but server warnings may still use syslog facilities depending on code path).
  - Other iolog/TLS file/cipher settings mostly mirror `.1.in`.
- **Dependencies**:
  - Same core dependencies as `.1.in`: `sudo_logsrvd`, TLS PEM assets, relay path, and local log directories.
  - Stderr capture by test harness is important because `server_log=stderr`.
- **Integration role**:
  - Negative/variant fixture for regression matrix: stricter client cert requirement, disabled server cert self-verify, and event logging disabled.
- **Risks / edge cases**:
  - `tls_verify=false` weakens startup cert validation.
  - `tls_checkpeer=true` can break client connections unless client cert chain is provisioned correctly.
  - `log_type=none` suppresses audit events; test expectations must rely on other signals.
  - `172.0.0.1` is a non-default bind choice and may intentionally stress address handling.
- **Study notes**:
  - Key contrast vs `.1.in`: logging sink (`stderr` vs `syslog`), event emission (`none` vs `syslog`), and opposite TLS trust posture on inbound server connections.
  - Good candidate for pinpointing behavior differences in parser defaults vs explicit overrides.

