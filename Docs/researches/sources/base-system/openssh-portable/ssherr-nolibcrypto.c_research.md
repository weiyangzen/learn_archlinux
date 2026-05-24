# Research: sources/base-system/openssh-portable/ssherr-nolibcrypto.c

Source group: `group-004272-8c48dd18d2b9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/openssh-portable/sshd.8`
- **Purpose:** Manual page for `sshd(8)` runtime behavior, CLI flags, auth/session flow, key/known_hosts formats, and operational files.
- **Important symbols/config:** Documents `-G/-T/-t` validation modes, `-C` match test spec, `-u` DNS/utmp behavior, `-o` inline config override, host key/cert options (`-h`, `-c`), and logging controls (`-E`, `-e`, `-q`).
- **Dependencies documented:** `sshd_config(5)`, user key files (`authorized_keys`), host trust files (`ssh_known_hosts`), runtime files (`/var/empty`, pid file), and helpers like `xauth`, `ssh-keygen`, `ssh-keyscan`.
- **Integration role:** Serves as operator-facing contract for daemon behavior and for formats consumed by parser/auth logic in code.
- **Risks:** Misuse of key options (`command=`, forwarding flags, `environment=`), weak file permissions (esp. under `StrictModes`), DNS-dependent restrictions (`from=`, `AllowUsers user@host`) can create unintended auth outcomes.
- **Study notes:** Cross-check option semantics against `sshd_config.5` and `sshd.c` startup/validation paths; pay attention to `restrict` and certificate+key-option union behavior.

## FILE: `sources/base-system/openssh-portable/sshd.c`
- **Purpose:** Main OpenSSH daemon implementation: config parse, host key load, listener setup, connection admission control, fork/reexec handoff to `sshd-session`.
- **Important symbols/config:**
  - `ServerOptions options`, `sensitive_data` (host keys/certs), `listen_socks`.
  - `early_child` tracking array for preauth lifecycle and MaxStartups accounting.
  - Reexec FDs (`REEXEC_*`) and packed state (`pack_config`, `pack_hostkeys`).
  - Signal flags (`received_sig*`) with restart/termination handling.
- **Dependencies:** `servconf`, `sshbuf`, `sshkey`, `auth*`, `srclimit` (PerSource limits/penalties), `monitor_wrap`, platform hooks (`platform_pre/post_*`), and `sshd-session`/`sshd-auth` executables.
- **Integration role:** Control-plane entrypoint for daemon mode and inetd mode; enforces admission (`MaxStartups`, `PerSourcePenalties`) before auth subprocesses.
- **Risks:**
  - High complexity around preauth child state transitions (`early`, config/key send, auth-done signaling) can hide race/liveness bugs.
  - Reexec boundary is sensitive: config/key packing size/FD discipline must remain exact.
  - Signal-driven flow requires careful invariants (especially SIGHUP lameduck restart and SIGCHLD reap ordering).
- **Study notes:** Trace `main()` → config/keys → `server_listen()` → `server_accept_loop()`; then follow child pipe protocol (`\0` prelim done, `\1` auth done) and `child_reap()` penalty mapping.

## FILE: `sources/base-system/openssh-portable/sshd_config`
- **Purpose:** Default shipped server config template.
- **Important symbols/config:** Most directives are commented defaults; active lines are:
  - `AuthorizedKeysFile .ssh/authorized_keys` (overrides historical dual-file default).
  - `Subsystem sftp /usr/libexec/sftp-server`.
- **Dependencies:** `sshd_config(5)` for semantics; runtime paths for host keys and subsystem binary.
- **Integration role:** Baseline distro/admin starting point; parser in `sshd.c` merges this with CLI overrides and `Match`.
- **Risks:** Operators may assume commented lines are active; `UsePAM`, root login policy, forwarding, and auth method defaults must be intentionally reviewed.
- **Study notes:** Compare active defaults here vs documented defaults in `sshd_config.5`; identify where template intentionally pins behavior different from compiled defaults.

## FILE: `sources/base-system/openssh-portable/sshd_config.5`
- **Purpose:** Canonical reference for `sshd_config` directives, defaults, token expansion, and match semantics.
- **Important symbols/config:**
  - Core auth/access controls (`Allow*/Deny*`, `AuthenticationMethods`, `PermitRootLogin`, `UsePAM`).
  - Crypto policy knobs (`Ciphers`, `MACs`, `KexAlgorithms`, key/cert alg allowlists).
  - Newer operational controls: `PerSourceMaxStartups`, `PerSourcePenalties`, `ChannelTimeout`, `UnusedConnectionTimeout`.
  - `Match` grammar and allowed-in-Match keyword subset.
- **Dependencies:** References behavior in `sshd(8)`, `ssh_config(5)` pattern rules, key/cert semantics from `ssh-keygen(1)`.
- **Integration role:** Specification that implementation (`servconf` + `sshd.c`) must follow; critical for safe hardening and compatibility tuning.
- **Risks:** Many options interact non-obviously (e.g., forwarding restrictions vs shell access, `UseDNS` effects on host-based patterns, short timeout side effects).
- **Study notes:** For code research, map directives to `ServerOptions` fields and parse validation paths; prioritize `PerSourcePenalties`, `Match`, and tokenized command directives.

## FILE: `sources/base-system/openssh-portable/ssherr-libcrypto.c`
- **Purpose:** OpenSSL-backed extraction/formatting of libcrypto error queue into OpenSSH error text.
- **Important symbols/config:** `ssherr_libcrypto()` loops `ERR_get_error_line_data`, debug-logs detailed tuples, returns static `"error in libcrypto: <reason>"` string based on last reason.
- **Dependencies:** OpenSSL `ERR_*` API and OpenSSH logging.
- **Integration role:** Called by `ssh_err(SSH_ERR_LIBCRYPTO_ERROR)` to improve operator-visible diagnostics.
- **Risks:** Uses static buffer (not thread-safe/reentrant); last-error-wins behavior can hide earlier relevant queue entries.
- **Study notes:** Pair with `ssherr.c` and `sshkey.c` error translation paths to understand what users actually see.

## FILE: `sources/base-system/openssh-portable/ssherr-nolibcrypto.c`
- **Purpose:** Stub implementation when OpenSSL/libcrypto support is absent.
- **Important symbols/config:** `ssherr_libcrypto()` always returns `NULL`.
- **Dependencies:** Only `ssherr.h`.
- **Integration role:** Keeps error API link-compatible across crypto/no-crypto builds.
- **Risks:** Less diagnostic detail for crypto-related failures in non-libcrypto builds.
- **Study notes:** Confirms build-time feature split handled at source-file granularity.

## FILE: `sources/base-system/openssh-portable/ssherr.c`
- **Purpose:** Central numeric error-code to human-readable string mapper.
- **Important symbols/config:** `ssh_err(int)` switch over `SSH_ERR_*`; special cases:
  - `SSH_ERR_SYSTEM_ERROR` -> `strerror(errno)`.
  - `SSH_ERR_LIBCRYPTO_ERROR` -> `ssherr_libcrypto()` fallback text.
- **Dependencies:** `ssherr.h`, libc `errno`.
- **Integration role:** Uniform error text surface used across key/auth/packet subsystems.
- **Risks:** Message quality depends on upstream errno/error-queue state at call site.
- **Study notes:** When debugging, capture numeric code and immediate caller context; `SSH_ERR_SYSTEM_ERROR` can be misleading if errno was clobbered.

## FILE: `sources/base-system/openssh-portable/ssherr.h`
- **Purpose:** Shared error namespace for OpenSSH internals.
- **Important symbols/config:** Defines `SSH_ERR_SUCCESS` and negative codes down to `SSH_ERR_DEVICE_NOT_FOUND (-60)` plus function prototypes `ssh_err()` and `ssherr_libcrypto()`.
- **Dependencies:** Included by many subsystems (`sshkey`, auth, protocol parsers).
- **Integration role:** Stable contract enabling subsystem-specific returns with consistent top-level reporting.
- **Risks:** Adding/reusing codes incorrectly can blur semantics; callers must preserve errno for `SSH_ERR_SYSTEM_ERROR`.
- **Study notes:** Treat as ABI-like internal contract; audit new call sites for precise code selection.

## FILE: `sources/base-system/openssh-portable/sshkey.c`
- **Purpose:** Core SSH key subsystem: type registry, parsing/serialization, fingerprinting, signing/verification, cert handling, shielding private keys in memory, and private key file formats.
- **Important symbols/config:**
  - `keyimpls[]` dispatch table (Ed25519, ECDSA, RSA, SK/webauthn variants, cert variants).
  - OpenSSH private key format markers (`openssh-key-v1`, bcrypt KDF, cipher defaults).
  - Shielding constants (`SSHKEY_SHIELD_*`) for in-memory private-key protection.
  - Cert parsing/validation helpers (`cert_parse`, `sshkey_cert_check_*`).
- **Dependencies:** `sshbuf`, `cipher`, `digest`, pattern matching, FIDO (`ssh-sk`), PKCS#11, and extensive OpenSSL APIs under `WITH_OPENSSL`.
- **Integration role:** Shared cryptographic/key-material engine consumed by daemon, client, key tools, and certificate workflows.
- **Risks:**
  - Sensitive-memory lifecycle is complex (shield/unshield, zeroization, mmap flags); mistakes are high impact.
  - Multi-format private-key parsing fallback (OpenSSH → PEM/PKCS8) can create edge-case ambiguity.
  - Certificate validity and signature-type checks must stay aligned with policy knobs.
- **Study notes:** Read in passes:
  1. Type/impl resolution and name mapping.
  2. Blob/public/private serialization paths.
  3. Cert creation/parsing/authority checks.
  4. Shielding and file-format encryption/decryption paths.
  5. OpenSSL error translation interactions (`SSH_ERR_LIBCRYPTO_ERROR`).

