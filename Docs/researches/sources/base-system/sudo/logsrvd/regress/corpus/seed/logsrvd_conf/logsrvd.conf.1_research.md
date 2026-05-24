# Research: sources/base-system/sudo/logsrvd/regress/corpus/seed/logsrvd_conf/logsrvd.conf.1

Source group: `group-008308-36770bd1bbd4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/sudo/logsrvd/regress/corpus/seed/logsrvd_conf/logsrvd.conf.1`
- **Purpose:** Near-default reference template for `sudo_logsrvd` config parsing; almost everything is commented.
- **Important symbols/config:** Sections present: `[server]`, `[relay]`, `[iolog]`, `[eventlog]`, `[syslog]`, `[logfile]`; documents full option surface and defaults.
- **Dependencies:** Implied TLS/OpenSSL files (`tls_cert`, `tls_key`, `tls_cacert`, `tls_dhparams`), syslog backend, filesystem paths for PID and logs.
- **Integration role:** Baseline “documentation-like” seed for regression corpus; useful for testing default-value behavior when keys are absent.
- **Risks:** Minimal runtime risk as-is (mostly comments), but it encodes many optional paths/features that can fail if enabled without files/permissions.
- **Study notes:** Good canonical map of accepted value formats (especially `listen_address`, TLS ciphers, and syslog priority/facility enums).

### `sources/base-system/sudo/logsrvd/regress/corpus/seed/logsrvd_conf/logsrvd.conf.2`
- **Purpose:** Fully populated, mostly valid TLS + relay configuration.
- **Important symbols/config:** `listen_address = *:30344(tls)`, `relay_host = localhost(tls)`, explicit TLS cert/key/CA/cipher settings, `eventlog` to syslog, `passprompt_regex` set.
- **Dependencies:** Requires valid cert/key/CA/DH files, reachable local relay endpoint, writable `/var/log/sudo-io` and `/var/log/sudo_logsrvd`, syslog facility support.
- **Integration role:** Positive/nominal seed for parser and runtime config loading with explicit non-default values.
- **Risks:** `tls_checkpeer = false` weakens peer-auth assurance; relay loops are possible if relay topology is misconfigured.
- **Study notes:** Useful contrast against failing seeds (.4-.7) to isolate enum/regex validation behavior.

### `sources/base-system/sudo/logsrvd/regress/corpus/seed/logsrvd_conf/logsrvd.conf.3`
- **Purpose:** Valid-but-nondefault profile emphasizing plaintext listener and alternate logging/storage behavior.
- **Important symbols/config:** `listen_address = *:30343` (no TLS), `timeout = 0`, `iolog_dir` with `%{hostname}/%{user}` expansion, `iolog_compress = true`, `iolog_flush = false`, `eventlog` uses `logfile` + `json`.
- **Dependencies:** Filesystem ownership targets `iolog_user/group = sudo` and logfile path `/var/log/sudo.log`; token expansion support in iolog path.
- **Integration role:** Edge-behavior seed for timeout-disable, token expansion, compression/flush tradeoff, and JSON event log formatting.
- **Risks:** Plaintext transport; `timeout = 0` can permit indefinitely hung connections; account/group `sudo` must exist.
- **Study notes:** Good case for testing interaction between `log_type=logfile` and `[syslog]` section being effectively irrelevant.

### `sources/base-system/sudo/logsrvd/regress/corpus/seed/logsrvd_conf/logsrvd.conf.4`
- **Purpose:** Negative test seed with an invalid syslog facility.
- **Important symbols/config:** Same as valid TLS+relay setup, but `[syslog] facility = unknown`.
- **Dependencies:** Same TLS/relay/log path dependencies as `.2`.
- **Integration role:** Parser/validator rejection path for syslog facility enum handling.
- **Risks:** Should fail config validation; if not, indicates weak enum checking.
- **Study notes:** Isolates one invalid token while keeping most of config realistic.

### `sources/base-system/sudo/logsrvd/regress/corpus/seed/logsrvd_conf/logsrvd.conf.5`
- **Purpose:** Negative test seed with invalid syslog priority value.
- **Important symbols/config:** `[syslog] accept_priority = low` (not in documented allowed priorities).
- **Dependencies:** Same runtime deps as `.2`.
- **Integration role:** Tests priority enum validation and error reporting.
- **Risks:** Misclassification/acceptance of invalid priorities could mask logging policy errors.
- **Study notes:** Companion to `.4` and `.6` for coverage of distinct enum fields.

### `sources/base-system/sudo/logsrvd/regress/corpus/seed/logsrvd_conf/logsrvd.conf.6`
- **Purpose:** Negative test seed with invalid alert priority value.
- **Important symbols/config:** `[syslog] alert_priority = high` (invalid per documented set).
- **Dependencies:** Same TLS/relay/log deps as `.2`.
- **Integration role:** Validates strict checking of alert-priority enum.
- **Risks:** If accepted, alert severity mapping may be undefined or inconsistent.
- **Study notes:** Together with `.5`, helps confirm per-key validation (not just generic “priority-like string” acceptance).

### `sources/base-system/sudo/logsrvd/regress/corpus/seed/logsrvd_conf/logsrvd.conf.7`
- **Purpose:** Negative/fuzz-like seed targeting regex parsing in password-prompt filtering.
- **Important symbols/config:** `log_passwords = false` activates prompt filtering path; `passprompt_regex = [Pp]assword[: ]\+++++++++++` appears deliberately malformed/suspicious for POSIX ERE.
- **Dependencies:** Regex engine for POSIX extended expressions, plus standard TLS/relay/syslog stack from `.2`.
- **Integration role:** Exercises regex compile/validation error handling when password redaction is enabled.
- **Risks:** Bad regex could fail startup, disable redaction, or trigger unexpected matching behavior depending on parser handling.
- **Study notes:** High-value seed for robustness/security testing because it touches sensitive password-logging controls.

