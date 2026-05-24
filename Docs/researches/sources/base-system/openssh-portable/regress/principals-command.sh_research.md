# Research: sources/base-system/openssh-portable/regress/principals-command.sh

Source group: `group-004289-57999cc8c40f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/openssh-portable/regress/netcat.c`
- **Purpose:** Portable `nc` implementation used in regress tooling; supports TCP/UDP/Unix sockets, listen/connect/scan, proxying, fd passing, and telnet option responses.
- **Important symbols/config:** Global option flags (`lflag`, `uflag`, `zflag`, `xflag`, `Tflag`, etc.), `readwrite()` poll loop, `remote_connect()/local_listen()/timeout_connect()`, Unix socket helpers, `set_common_sockopts()`, `build_ports()`, and `report_connect()`.
- **Dependencies:** libc socket APIs, `poll`, `getaddrinfo/getnameinfo`, OpenBSD helpers (`strtonum`, `arc4random_uniform`, `atomicio`), and optional platform macros (`SO_RTABLE`, `TCP_MD5SIG`, etc.). The embedded `socks.c` logic depends on `b64_ntop`, `readpassphrase`, and proxy protocol framing.
- **Integration role:** Provides test transport utility (`$OBJ/netcat`) and exercises behavior relevant to sshd reconfigure/reexec/connection-path tests.
- **Risks & study notes:** Uses `mktemp` for Unix datagram temp path (unsafe pattern), has many global side effects, and proxy/option paths are complex; port randomization swap loop looks non-uniform/off-by-one sensitive. Study `readwrite()` state transitions and SOCKS/HTTP CONNECT parsing first.

### `sources/base-system/openssh-portable/regress/password.sh`
- **Purpose:** Validates interactive password auth flow (including multi-prompt behavior) for ssh client/server.
- **Important symbols/config:** Requires `SUDO` and `${OBJ}/password`; enables `PasswordAuthentication yes`; generates `replypass.sh` askpass helper with counter file `replypass.N`.
- **Dependencies:** `ssh`, askpass env (`SSH_ASKPASS`, `SSH_ASKPASS_REQUIRE=force`), and harness helpers (`trace`, `fail`, `skip`).
- **Integration role:** Optional security-sensitive test (disabled unless password file exists) to cover non-publickey auth path.
- **Risks & study notes:** Stores plaintext password in test artifacts; should run only in disposable env as comment warns.

### `sources/base-system/openssh-portable/regress/penalty-expire.sh`
- **Purpose:** Tests expiration behavior of `PerSourcePenalties`.
- **Important symbols/config:** `conf()` rewrites `sshd_config` with `PerSourcePenalties noauth:10s authfail:10s max:20s min:1s`; manipulates authorized_keys to force authfail.
- **Dependencies:** `start_sshd/stop_sshd`, `ssh`, timing via `sleep`.
- **Integration role:** Regression coverage for temporary source penalties being lifted after timeout.
- **Risks & study notes:** Timing-sensitive; slow/loaded CI can cause flakes around 2s/11s sleeps.

### `sources/base-system/openssh-portable/regress/penalty.sh`
- **Purpose:** Tests penalty activation thresholds and refusal behavior for repeated auth failures and no-auth probes.
- **Important symbols/config:** Two configs (`authfail:300s min:350s max:900s` and later `noauth:100s`), repeated forced failures, and `ssh-keyscan` to trigger noauth penalty.
- **Dependencies:** same harness + `ssh-keyscan`.
- **Integration role:** Covers both authfail accumulation and noauth denial paths in per-source penalty engine.
- **Risks & study notes:** Timing and state-reset dependent; relies on key restoration between attempts.

### `sources/base-system/openssh-portable/regress/percent.sh`
- **Purpose:** Exhaustive percent/dollar/tilde expansion tests across many ssh config options.
- **Important symbols/config:** `trial()` function drives option-specific validation; checks `%C,%d,%h,%i,%k,%L,%l,%n,%p,%r,%u,%%`; validates `setenv`, `localcommand`, forwarding paths, and rejection of shell/control chars.
- **Dependencies:** `ssh -G` introspection, `awk/sed`, optional OpenSSL for `%C` hash parity.
- **Integration role:** Ensures parser and token expander semantics stay stable across options and CLI forms (`-l`, `user@host`, `-J`-like option patterns).
- **Risks & study notes:** Very broad and brittle to output-format changes; good anchor for config parser refactors.

### `sources/base-system/openssh-portable/regress/portnum.sh`
- **Purpose:** Verifies strict port number parsing.
- **Important symbols/config:** `badport()` and `goodport()` helpers; tests bounds and junk suffix/prefix cases.
- **Dependencies:** `ssh -p`.
- **Integration role:** Guards CLI parsing and integer validation boundaries.
- **Risks & study notes:** Minimal risk; good quick smoke for argument parser regressions.

### `sources/base-system/openssh-portable/regress/principals-command.sh`
- **Purpose:** Tests certificate principal authorization via `AuthorizedPrincipalsCommand` and principals key options.
- **Important symbols/config:** Generates CA/user cert keys; creates `/var/run/principals_command_*` script validating `%u %t %T %i %s %F %f %k %K` argument expansion; toggles `AuthorizedKeysFile none`, `TrustedUserCAKeys`, command user, and principal files.
- **Dependencies:** `ssh-keygen`, `sudo`, filesystem perms check (`check-perm`), ssh cert auth.
- **Integration role:** High-value coverage for cert principal matching and command-based principal lookup contract.
- **Risks & study notes:** Requires writable/executable `/var/run`; highly permission/environment sensitive.

### `sources/base-system/openssh-portable/regress/proto-mismatch.sh`
- **Purpose:** Confirms sshd rejects incompatible protocol banners.
- **Important symbols/config:** `mismatch()` pipes fake client banner (`SSH-1.5-HALLO`) to `sshd -i`.
- **Dependencies:** `sshd -i`.
- **Integration role:** Preserves protocol version gate behavior.
- **Risks & study notes:** Simple but depends on exact exit code (`255`) convention.

### `sources/base-system/openssh-portable/regress/proto-version.sh`
- **Purpose:** Verifies advertised server protocol banner mapping.
- **Important symbols/config:** `check_version()` parses `SSH-1.99-*`, `SSH-2.0-*`, `SSH-1.5-*`; currently expects `20`.
- **Dependencies:** `sshd -i`.
- **Integration role:** Guards protocol negotiation presentation.
- **Risks & study notes:** Banner parsing is string-fragile if format changes.

### `sources/base-system/openssh-portable/regress/proxy-connect.sh`
- **Purpose:** Tests ProxyCommand/ProxyConnect path and resulting `SSH_CONNECTION`.
- **Important symbols/config:** Iterates compression modes; expects `UNKNOWN 65535 UNKNOWN 65535`; tests username style suffix (`${USER}:style@...`).
- **Dependencies:** client proxy setup in `ssh_proxy`.
- **Integration role:** Ensures proxy transport does not leak normal TCP endpoint metadata.
- **Risks & study notes:** Sensitive to env formatting of `SSH_CONNECTION`.

### `sources/base-system/openssh-portable/regress/proxyjump.sh`
- **Purpose:** Tests `ProxyJump` parsing, precedence, invalid-character rejection on CLI, and functional jump behavior.
- **Important symbols/config:** checks `-oProxyJump` vs `-J`, `ProxyJump=none` precedence, `ProxyCommand` conflict rules, and functional `real_ssh -J jump-host target-host`.
- **Dependencies:** `ssh -G`, config rewrite, known_hosts rewrites, running sshd.
- **Integration role:** Parser + runtime coverage for multi-hop jump feature.
- **Risks & study notes:** Uses grep/string matching; can break with output shape changes.

### `sources/base-system/openssh-portable/regress/putty-ciphers.sh`
- **Purpose:** Interop test with PuTTY (`plink`) across cipher/MAC combos.
- **Important symbols/config:** `puttysetup`; detects supported algorithms by `strings` on binary; forces server MACs and optional session cipher setting.
- **Dependencies:** PuTTY binaries and session files under `${OBJ}/.putty`.
- **Integration role:** Validates practical compatibility matrix with PuTTY client limitations.
- **Risks & study notes:** `strings`-based capability detection is heuristic and brittle.

### `sources/base-system/openssh-portable/regress/putty-kex.sh`
- **Purpose:** PuTTY key-exchange interoperability coverage.
- **Important symbols/config:** Enables `dh-group1-sha1` in PuTTY session; iterates KEX set filtered via `strings`; logs negotiated exchange text.
- **Dependencies:** `plink`, `ssh -Q kex`, server config rewrite.
- **Integration role:** Detects KEX negotiation regressions against PuTTY.
- **Risks & study notes:** Same `strings` heuristic risk; legacy algorithm enablement has security caveat but is test-only.

### `sources/base-system/openssh-portable/regress/putty-transfer.sh`
- **Purpose:** Data-integrity transfer tests with PuTTY, including compression and various block sizes.
- **Important symbols/config:** Loops compression `0/1`, file compare, stream via `dd`.
- **Dependencies:** `plink`, session config files.
- **Integration role:** Ensures transport correctness under PuTTY for both bulk and streamed writes.
- **Risks & study notes:** Contains suspicious line writing compression into `kex_$k` file (likely typo), worth auditing if failures are odd.

### `sources/base-system/openssh-portable/regress/reconfigure.sh`
- **Purpose:** Verifies sshd `SIGHUP` reconfigure/restart behavior, including active authenticated/unauthenticated clients.
- **Important symbols/config:** Reads `PIDFILE`, sends HUP, waits for PID file reappearance, reconnection checks.
- **Dependencies:** `start_sshd`, `ssh`, `nc`.
- **Integration role:** Covers daemon lifecycle safety during config reload.
- **Risks & study notes:** Race-prone (PID file timing); good target for flake diagnostics.

### `sources/base-system/openssh-portable/regress/reexec.sh`
- **Purpose:** Tests sshd re-exec behavior and fallback when executable copy is removed.
- **Important symbols/config:** `start_sshd_copy()` prefers hardlink; `copy_tests()` validates transfer; skips fallback on cygwin.
- **Dependencies:** filesystem semantics, `sudo`, `ssh`.
- **Integration role:** Ensures long-lived daemon survives binary replacement/removal scenarios.
- **Risks & study notes:** Platform-specific behavior (fork/exec handling) is explicitly variable.

### `sources/base-system/openssh-portable/regress/rekey.sh`
- **Purpose:** Comprehensive rekey behavior tests for client/server limits by bytes/time across kex/cipher/mac sets.
- **Important symbols/config:** `ssh_data_rekeying()` helper, `RekeyLimit`, parsing checks for size/time units, log-based `NEWKEYS sent` counting, algorithm verification from debug logs.
- **Dependencies:** `ssh -Q`, `awk/grep`, sizeable test data, log wrappers.
- **Integration role:** Core crypto-session lifecycle regression coverage.
- **Risks & study notes:** Heavy and timing/log-format sensitive; one of the highest-value but flakiest suites.

### `sources/base-system/openssh-portable/regress/rsa_openssh.prv`
- **Purpose:** Static RSA private key fixture for interop/tests.
- **Important symbols/config:** PEM `BEGIN RSA PRIVATE KEY`, 1024-bit legacy-format key.
- **Dependencies:** Used by tests that need deterministic fingerprint/key material.
- **Integration role:** Supports sshfp/interop conversion scenarios.
- **Risks & study notes:** Intentionally insecure test key; must never be reused outside test fixtures.

### `sources/base-system/openssh-portable/regress/rsa_openssh.pub`
- **Purpose:** Public counterpart to `rsa_openssh.prv`.
- **Important symbols/config:** `ssh-rsa` line used for fingerprint and known_hosts expectations.
- **Dependencies:** `ssh-keygen`/sshfp tests.
- **Integration role:** Anchor for deterministic host-key fingerprint tests.
- **Risks & study notes:** Legacy RSA algorithm may be disabled in hardened builds; tests gate on support.

### `sources/base-system/openssh-portable/regress/rsa_ssh2.prv`
- **Purpose:** SSH.com-format encrypted private key fixture.
- **Important symbols/config:** `BEGIN SSH2 ENCRYPTED PRIVATE KEY` blob for conversion/interoperability tests.
- **Dependencies:** `ssh-keygen -i/-e` and ssh.com tooling tests.
- **Integration role:** Covers legacy key format import path.
- **Risks & study notes:** Legacy format parsing surface; fixture integrity is critical.

### `sources/base-system/openssh-portable/regress/scp-ssh-wrapper.sh`
- **Purpose:** Wrapper that emulates malformed/scary SCP server responses for negative tests.
- **Important symbols/config:** `SCPTESTMODE=badserver_*` branches emit crafted protocol records (`D`, `C`, `X`), including traversal and root-path attempts.
- **Dependencies:** `scp` protocol text framing.
- **Integration role:** Security regression harness for path traversal/object injection protections.
- **Risks & study notes:** Deliberately adversarial; useful for auditing SCP parser hardening.

### `sources/base-system/openssh-portable/regress/scp-uri.sh`
- **Purpose:** Tests `scp://` URI handling in both legacy `scp` and `sftp` transfer modes.
- **Important symbols/config:** Removes `Port/User` from config to force URI authority parsing; uses wrapper for scp mode.
- **Dependencies:** `scp`, `sftp-server`, helper `maybe_add_scp_path_to_sshd`.
- **Integration role:** URI parser and data transfer correctness coverage.
- **Risks & study notes:** Path/authority parsing bugs are security-relevant; this is a good first-line regression set.

### `sources/base-system/openssh-portable/regress/scp.sh`
- **Purpose:** Main SCP behavior suite for local/remote copies, recursive trees, globs, metacharacter handling, and bad-server defense.
- **Important symbols/config:** `scpclean()`, `forest()`, dual mode (`-O` scp protocol vs `-s -D` sftp), `SCPTESTMODE` negative cases, `diff` compatibility fallback.
- **Dependencies:** `scp`, wrapper script, `sftp-server`, optional `sudo`.
- **Integration role:** Broad transport and security coverage for scp front-end semantics.
- **Risks & study notes:** Large matrix can hide flaky cases; security-sensitive assertions around traversal/metacharacters are high priority.

### `sources/base-system/openssh-portable/regress/scp3.sh`
- **Purpose:** Tests third-party copy (`scp -3`) behavior for remote-to-remote operations.
- **Important symbols/config:** modes scp/sftp; remote host aliases `hostA/hostB`; recursive and non-directory target checks.
- **Dependencies:** ssh proxy config, scp wrapper.
- **Integration role:** Ensures brokered copy path stays correct and safe.
- **Risks & study notes:** Multi-remote semantics are easy to regress when parser/transport logic changes.

### `sources/base-system/openssh-portable/regress/servcfginclude.sh`
- **Purpose:** Validates `sshd_config` `Include` behavior across match blocks, missing includes, errors, and historical bugs.
- **Important symbols/config:** generates layered include files; `trial()` runs `sshd -T -C host=...`; checks banner/port outcomes.
- **Dependencies:** `sshd -T/-C`, `sudo`.
- **Integration role:** Protects config parser state-machine correctness.
- **Risks & study notes:** String/parse heavy; catches subtle scope-leak bugs (included `Match` not polluting parent).

### `sources/base-system/openssh-portable/regress/setuid-allowed.c`
- **Purpose:** Utility to check whether a filesystem mount allows setuid (`ST_NOSUID` absent).
- **Important symbols/config:** `statvfs`, returns `1` if `ST_NOSUID`, `0` otherwise; nonfatal for `ENOSYS`.
- **Dependencies:** `statvfs` and platform flags.
- **Integration role:** Environment capability probe for privilege-related tests.
- **Risks & study notes:** Platform variance (`ENOSYS`) intentionally tolerated.

### `sources/base-system/openssh-portable/regress/sftp-badcmds.sh`
- **Purpose:** Verifies SFTP client/server behavior on invalid/nonexistent targets and failure cases.
- **Important symbols/config:** tests `get/put/rename` with nonexistent files/dirs and glob-to-invalid targets.
- **Dependencies:** `sftp -D`.
- **Integration role:** Negative-path coverage for command handling and error containment.
- **Risks & study notes:** Ensures failures do not create unexpected local artifacts.

### `sources/base-system/openssh-portable/regress/sftp-batch.sh`
- **Purpose:** Tests batch-mode command execution semantics, including comments/blanks and failure stop behavior.
- **Important symbols/config:** batch files `pass.*` and `fail.*`; uses `-put` optional-failure command too.
- **Dependencies:** `sftp -b`.
- **Integration role:** Parser/execution behavior coverage for scripted SFTP usage.
- **Risks & study notes:** Behavior depends on exact batch error semantics; useful when changing batch parser.

### `sources/base-system/openssh-portable/regress/sftp-chroot.sh`
- **Purpose:** Confirms SFTP works inside `ChrootDirectory`, including `ForceCommand internal-sftp` and `Match All` path.
- **Important symbols/config:** checks `/var/run` suitability (`check-perm -m chroot`), writes test file in chroot, fetches via SFTP.
- **Dependencies:** `sudo`, writable `/var/run`, sshd config mutation.
- **Integration role:** Chroot enforcement + usability regression coverage.
- **Risks & study notes:** Environment/perms dependent; often skipped in constrained CI.

### `sources/base-system/openssh-portable/regress/sftp-cmds.sh`
- **Purpose:** Extensive functional suite for interactive SFTP commands, quoting/escaping, globs, recursive copy, links, and path semantics.
- **Important symbols/config:** helper `sftpserver*`, `forest()`, quote/space/metachar filename fixtures, many command variations (`get/put/rename/ln/cp/mkdir/chdir`).
- **Dependencies:** `sftp -D`, shell tools (`diff`, `cmp`).
- **Integration role:** Primary behavioral regression suite for SFTP command interpreter.
- **Risks & study notes:** Very broad and output-sensitive; strong source for catching parser regressions.

### `sources/base-system/openssh-portable/regress/sftp-glob.sh`
- **Purpose:** Tests SFTP glob parsing/escaping for quotes, spaces, wildcards, and backslashes.
- **Important symbols/config:** `sftp_ls()` helper and generated filenames containing tricky characters.
- **Dependencies:** `sftp -b -`, platform backslash behavior flag (`FILESYSTEM_NO_BACKSLASH`).
- **Integration role:** Focused glob/escape correctness coverage.
- **Risks & study notes:** Filesystem/platform escaping differences are expected; test already handles optional skips.

### `sources/base-system/openssh-portable/regress/sftp-perm.sh`
- **Purpose:** Verifies SFTP server permission gating: read-only mode (`-R`), whitelist (`-p`), blacklist (`-P`) operation controls.
- **Important symbols/config:** harness functions `prepare_server`, `run_client`, `ro_test`, `perm_test`; validates postconditions after operations.
- **Dependencies:** `sftp-server` flags and client batch commands.
- **Integration role:** Security policy enforcement regression suite.
- **Risks & study notes:** Strongly coupled to operation-name mapping; key when extending SFTP opcode handling.

### `sources/base-system/openssh-portable/regress/sftp-resume.sh`
- **Purpose:** Tests resumable transfer (`-a`) correctness for `put` and `get` across partial/same/edge sizes.
- **Important symbols/config:** builds destination sizes (`0`, `1`, `1k`, `1024k`, `size-1`, `same`), checks logs for no request reordering.
- **Dependencies:** `sftp -vvv`, `dd`, `cmp`.
- **Integration role:** Covers resume logic and request ordering constraints.
- **Risks & study notes:** Good for detecting subtle resume offset bugs.

### `sources/base-system/openssh-portable/regress/sftp-uri.sh`
- **Purpose:** Tests `sftp://` URI non-interactive fetches and batch-mode upload to URI targets.
- **Important symbols/config:** starts sshd with `ForceCommand internal-sftp -d /`; removes user/port from config to force URI parsing.
- **Dependencies:** `sftp`, `ssh`, sshd.
- **Integration role:** URI authority/path parsing plus file transfer correctness.
- **Risks & study notes:** URI trailing-slash behavior is explicitly checked (common bug source).

### `sources/base-system/openssh-portable/regress/sftp.sh`
- **Purpose:** Basic SFTP put/get smoke across buffer size and request count combinations.
- **Important symbols/config:** batch file with `version/get/put`; loops `-B` and `-R`.
- **Dependencies:** `sftp -D`.
- **Integration role:** Fast matrix sanity test for throughput knobs.
- **Risks & study notes:** Lightweight but useful early failure detector.

### `sources/base-system/openssh-portable/regress/ssh-com-client.sh`
- **Purpose:** Interop test: connect from various ssh.com `ssh2` client versions to OpenSSH server.
- **Important symbols/config:** imports ssh.com private key fixture, builds ssh2 config, creates RSA host key, per-version behavior adjustments.
- **Dependencies:** external `${TEST_COMBASE}` binaries, `ssh-keygen`, server lifecycle.
- **Integration role:** Legacy client interoperability validation.
- **Risks & study notes:** Highly environment-dependent and likely skipped unless toolchain is installed.

### `sources/base-system/openssh-portable/regress/ssh-com-keygen.sh`
- **Purpose:** Tests importing ssh.com-generated keys into OpenSSH format.
- **Important symbols/config:** loops ssh.com versions and key types; `ssh-keygen -if` import for pub/priv; compares derived pubkeys.
- **Dependencies:** `${TEST_COMBASE}/ssh-keygen2`, OpenSSH keygen.
- **Integration role:** Legacy key format conversion regression coverage.
- **Risks & study notes:** External dependency heavy; legacy formats may fail in hardened builds.

### `sources/base-system/openssh-portable/regress/ssh-com-sftp.sh`
- **Purpose:** Interop test running OpenSSH `sftp` client against ssh.com `sftp-server2`.
- **Important symbols/config:** batch transfer loop across buffer/request matrix and ssh.com versions.
- **Dependencies:** external ssh.com server binaries.
- **Integration role:** Compatibility check for SFTP protocol handling against older implementation.
- **Risks & study notes:** External tool availability and protocol quirks drive flakiness.

### `sources/base-system/openssh-portable/regress/ssh-com.sh`
- **Purpose:** Interop test connecting OpenSSH client to ssh.com `sshd2` server versions.
- **Important symbols/config:** generates `sshd2_config`, converts keys/known_hosts, uses `proxycommand` to run sshd2, iterates cipher/MAC combos by version.
- **Dependencies:** `${TEST_COMBASE}`, OpenSSH tools, key conversion support.
- **Integration role:** Legacy server compatibility coverage.
- **Risks & study notes:** Very legacy crypto (e.g., `3des-cbc`, `hmac-md5`) for testing only; external-dependency heavy.

### `sources/base-system/openssh-portable/regress/ssh-pkcs11.sh`
- **Purpose:** End-to-end SSH authentication test using PKCS#11-backed keys with correct/wrong/no PIN.
- **Important symbols/config:** `p11_setup` prerequisite, `PKCS11Provider` injection, `check_all()` over ED25519/RSA/EC keys and askpass PIN scripts.
- **Dependencies:** SoftHSM/pkcs11 library setup from harness, askpass env, ssh.
- **Integration role:** Validates token-backed auth user experience and failure modes.
- **Risks & study notes:** Crypto token environment is fragile; expected skips without PKCS#11 stack.

### `sources/base-system/openssh-portable/regress/ssh-tty.sh`
- **Purpose:** Interactive TTY behavior smoke/regression test using tmux-driven pseudo-terminal automation.
- **Important symbols/config:** magic sentinel strings, mux control socket (`-S`), checks `^C` interrupt, escape sequences (`~?`, `~.`), EOF behavior, ControlMaster/ControlPersist variants.
- **Dependencies:** `tmux`, ssh mux support, clean env shell.
- **Integration role:** High-value PTY/control-channel behavior coverage that unit tests cannot replace.
- **Risks & study notes:** Timing and terminal-state sensitive; likely flaky on constrained CI.

### `sources/base-system/openssh-portable/regress/ssh2putty.sh`
- **Purpose:** Converts OpenSSH RSA private key parameters into PuTTY hostkey cache line format.
- **Important symbols/config:** extracts `publicExponent` and `Modulus` via `openssl rsa -text/-modulus`; outputs `rsa2@port:host exp,mod`.
- **Dependencies:** OpenSSL CLI and RSA PEM key input.
- **Integration role:** Helper for PuTTY interop setup in regress harness.
- **Risks & study notes:** Supports only RSA PEM; parsing depends on OpenSSL output formatting.

### `sources/base-system/openssh-portable/regress/sshcfgparse.sh`
- **Purpose:** Tests ssh client config parsing/reparse stability and option precedence behaviors.
- **Important symbols/config:** helpers `expect_result_present/absent`; checks `-W` side effects, user precedence (`-o/-l/user@host`), algorithm list edits, `ForwardAgent`, and CLI overrides.
- **Dependencies:** `ssh -G/-F`, `awk/grep`.
- **Integration role:** Parser contract/regression suite for core config logic.
- **Risks & study notes:** Sensitive to output-token changes; very useful for parser refactors.

### `sources/base-system/openssh-portable/regress/sshfp-connect.sh`
- **Purpose:** Optional integration test for SSHFP DNSSEC host key verification success/failure cases.
- **Important symbols/config:** requires `TEST_SSH_SSHFP_DOMAIN`; primes resolver; swaps in fixture RSA host key; empties known_hosts to force DNS lookup; tests good/bad SSHFP records.
- **Dependencies:** external DNSSEC-capable resolver and prepared DNS zone records.
- **Integration role:** End-to-end trust-on-DNS verification path.
- **Risks & study notes:** External infra-dependent; heavily skip-prone and environment sensitive.

### `sources/base-system/openssh-portable/regress/sshsig.sh`
- **Purpose:** Comprehensive tests for `ssh-keygen -Y` signing/verification ecosystem (keys, certs, namespaces, validity windows, revoked keys, agent signing, find/match principals).
- **Important symbols/config:** generates wrong key and CA, builds `allowed_signers` variants, exhaustive negative/positive checks, uses deterministic principal/namespace tags.
- **Dependencies:** `ssh-keygen`, `ssh-agent`, multiple key types/certs.
- **Integration role:** Primary regression suite for OpenSSH signature format and policy semantics.
- **Risks & study notes:** Very large/stateful; excellent spec proxy but log/time/key-lifecycle coupling can complicate debugging.

### `sources/base-system/openssh-portable/regress/stderr-after-eof.sh`
- **Purpose:** Ensures receiving stderr after channel EOF does not trigger disconnect/corruption.
- **Important symbols/config:** remote shell writes only stderr after delay; checks absence of specific disconnect message and exact data match.
- **Dependencies:** `ssh`, generated data.
- **Integration role:** Regression for channel EOF/extended-data handling.
- **Risks & study notes:** Timing-dependent due to sleeps, but focused and valuable.

### `sources/base-system/openssh-portable/regress/stderr-data.sh`
- **Purpose:** Validates stderr data transfer integrity with/without `-n` and with prior stdout activity.
- **Important symbols/config:** two command forms; compares stderr output to source data.
- **Dependencies:** `ssh`, remote shell.
- **Integration role:** Covers multiplexing of stdout/stderr streams.
- **Risks & study notes:** Sleep-based sequencing can occasionally expose timing variance.

### `sources/base-system/openssh-portable/regress/t11.ok`
- **Purpose:** Golden output fixture (SHA256 fingerprint text).
- **Important symbols/config:** `SHA256:...` expected token.
- **Dependencies:** likely consumed by fingerprint-format tests elsewhere.
- **Integration role:** Stable expected-result baseline.
- **Risks & study notes:** Any algorithm/output formatting change will require fixture updates.

### `sources/base-system/openssh-portable/regress/t4.ok`
- **Purpose:** Golden output fixture (MD5 fingerprint format).
- **Important symbols/config:** `MD5:xx:...` expected representation.
- **Dependencies:** fingerprint rendering tests.
- **Integration role:** Ensures legacy MD5 display compatibility where applicable.
- **Risks & study notes:** Legacy display mode may be disabled in some contexts.

### `sources/base-system/openssh-portable/regress/t5.ok`
- **Purpose:** Golden output fixture for bubblebabble-style fingerprint string.
- **Important symbols/config:** fixed mnemonic-like token sequence.
- **Dependencies:** fingerprint formatting tests.
- **Integration role:** Verifies deterministic alternate fingerprint encoding.
- **Risks & study notes:** Encoding algorithm/output tweaks will break fixture match.

### `sources/base-system/openssh-portable/regress/test-exec.sh`
- **Purpose:** Central regress harness: environment setup, key/config generation, wrappers/logging, helper functions, daemon lifecycle, optional interop/valgrind/pkcs11 scaffolding, and test dispatch.
- **Important symbols/config:** core vars (`OBJ`, `PORT`, tool paths), wrappers (`ssh-log-wrapper.sh`, `sshd-log-wrapper.sh`), helpers (`start_sshd`, `stop_sshd`, `fail/fatal/skip`, `puttysetup`, `p11_setup`), config templates (`sshd_config`, `ssh_config`, `ssh_proxy`), and cleanup trap.
- **Dependencies:** shell utilities, OpenSSH binaries, optional external tools (PuTTY/Dropbear/ssh.com/Valgrind/SoftHSM), sudo permissions.
- **Integration role:** Orchestrator for almost every `regress/*.sh` script; defines the execution contract and shared utilities.
- **Risks & study notes:** Largest coupling point; small changes can impact many tests. Study in layers: env/tool resolution, config generation, wrappers/logging, daemon control, optional subsystems.

### `sources/base-system/openssh-portable/regress/timestamp.c`
- **Purpose:** Emits sortable microsecond timestamp strings for log filenames.
- **Important symbols/config:** `gettimeofday`, `localtime`, `strftime("%Y%m%dT%H%M%S")`, prints `.<usec>`.
- **Dependencies:** libc time APIs.
- **Integration role:** Used by harness log wrappers to preserve chronological ordering.
- **Risks & study notes:** Localtime dependency means timezone-local ordering (still monotonic enough per host clock).

### `sources/base-system/openssh-portable/regress/transfer.sh`
- **Purpose:** Basic SSH data transfer integrity test with direct and `dd`-chunked streaming.
- **Important symbols/config:** copies `${DATA}` via remote `cat`; loops output block sizes.
- **Dependencies:** `ssh`, `dd`, `cmp`.
- **Integration role:** Fast smoke test for channel data path.
- **Risks & study notes:** Simple baseline useful for triaging broader transfer failures.

### `sources/base-system/openssh-portable/regress/try-ciphers.sh`
- **Purpose:** Iterates cipher/MAC combinations to verify successful connections.
- **Important symbols/config:** rewrites `sshd_proxy` per combo; skips redundant MAC permutations for AEAD ciphers via `ssh -Q cipher-auth`.
- **Dependencies:** `ssh -Q`, config rewrite, live server.
- **Integration role:** Negotiation compatibility matrix test.
- **Risks & study notes:** Can be expensive on large algorithm sets; high diagnostic value for crypto policy changes.

### `sources/base-system/openssh-portable/regress/valgrind-unit.sh`
- **Purpose:** Wrapper to run unit binaries under Valgrind with full leak checking.
- **Important symbols/config:** constructs `VG_OPTS` (`--leak-check=full`, `--track-origins`, `--trace-children`, per-pid logs).
- **Dependencies:** Valgrind executable and writable `$OBJ/valgrind-out`.
- **Integration role:** Shared helper for memory diagnostics outside shell regress scripts.
- **Risks & study notes:** Runtime overhead is high; best for targeted reproductions.

### `sources/base-system/openssh-portable/regress/yes-head.sh`
- **Purpose:** Regression test for pipeline termination behavior (`yes | head`) over SSH remote shell.
- **Important symbols/config:** expects exactly 2000 lines from bounded `head -2000`.
- **Dependencies:** remote shell, `head`, `wc`.
- **Integration role:** Detects hang/EOF/pipe-close regressions in remote command execution.
- **Risks & study notes:** Timeouts and platform `head` semantics can affect stability; uses `_POSIX2_VERSION` to normalize behavior.

