# Research: sources/base-system/openssh-portable/regress/agent-pkcs11-restrict.sh

Source group: `group-004288-5666322dd9ac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/openssh-portable/regress/Makefile`
- **Purpose:** Top-level regression orchestrator: runs prep, file-based keygen tests (`t1..t12`), script-driven integration tests (`t-exec`), and unit tests.
- **Important symbols/config:** `LTESTS`, `INTEROP_TESTS`, `EXTRA_TESTS`, `TEST_ENV` (`MALLOC_OPTIONS=CFGJRSUX`), `SKIP_LTESTS`, `LTESTS_FROM`, `SKIP_UNIT`, `USE_VALGRIND`, `UNITTEST_*`.
- **Dependencies/integration:** Relies on binaries exported via `TEST_SSH_*`, `test-exec.sh`, per-test `.sh` scripts, and built unit test binaries under `${.OBJDIR}/unittests/*`.
- **Risks/study notes:** Behavior depends heavily on shell/env; skip/selection logic (`LTESTS_FROM`, `SKIP_LTESTS`) is easy to misread. `CLEANFILES` is extensive and critical to avoid stale artifacts affecting test outcomes.

## `sources/base-system/openssh-portable/regress/README.regress`
- **Purpose:** Human guide for running and debugging regress tests; explains file-tests vs script-driven network tests.
- **Important symbols/config:** Documents key env vars (`SUDO`, `LTESTS`, `SKIP_LTESTS`, `TEST_SSH_*`, `USE_VALGRIND`, etc.).
- **Dependencies/integration:** Describes dependency on `test-exec.sh` as runtime harness and top-level `make tests`.
- **Risks/study notes:** Script list is historical and may lag Makefile additions. Known issues include `scp` path assumptions and deprecated `head -[n]` behavior.

## `sources/base-system/openssh-portable/regress/addrmatch.sh`
- **Purpose:** Validates `sshd_config Match` predicates for `Address`, `LocalAddress`, `LocalPort`, including negation and CIDR.
- **Important symbols/config:** `run_trial`, forced `ForceCommand` markers (`match1..match4`), IPv6 gate via `TEST_SSH_IPV6`.
- **Dependencies/integration:** Uses `sshd -T -C ...` config-evaluation path, not full login path.
- **Risks/study notes:** Great reference for exact matching semantics and invalid-mask rejection behavior.

## `sources/base-system/openssh-portable/regress/agent-getpeereid.sh`
- **Purpose:** Ensures non-owner UID cannot attach/query ssh-agent socket.
- **Important symbols/config:** Capability checks (`HAVE_GETPEEREID`/`GETPEERUCRED`/`SO_PEERCRED`), `SUDO` mode handling (`sudo` vs `doas`), expected `ssh-add` exit codes.
- **Dependencies/integration:** Requires privilege switch to `nobody`; uses runtime helper funcs `config_defined`, `skip`, `fail`.
- **Risks/study notes:** Platform/runner-sensitive; skip paths are expected on many systems.

## `sources/base-system/openssh-portable/regress/agent-pkcs11-cert.sh`
- **Purpose:** Tests agent loading and use of PKCS#11 keys plus matching certs.
- **Important symbols/config:** `p11_setup`, `p11_ssh_add` flags (`-q`, `-s`, `-C`), CA signing of SoftHSM pubkeys, signature checks via `ssh-add -T`.
- **Dependencies/integration:** Needs PKCS#11 provider (`TEST_SSH_PKCS11`) and SoftHSM test material (`SSH_SOFTHSM_DIR`).
- **Risks/study notes:** Intentionally mixes irrelevant inputs to verify filtering logic; good map of cert-vs-plain-key lifecycle in agent.

## `sources/base-system/openssh-portable/regress/agent-pkcs11-restrict.sh`
- **Purpose:** Validates PKCS#11 keys under agent destination constraints (`-h`, multihop chains).
- **Important symbols/config:** `key_for`, generated host configs, forced command dumping `SSH_USER_AUTH` and visible forwarded agent keys.
- **Dependencies/integration:** Deep integration with `agent-forwarding`, `restrict` key options, known_hosts constraint matching.
- **Risks/study notes:** Complex and stateful (rewrites configs/authorized_keys); easiest place for false failures if cleanup/state is off.

## `sources/base-system/openssh-portable/regress/agent-pkcs11.sh`
- **Purpose:** Basic PKCS#11 add/list/use/remove smoke test.
- **Important symbols/config:** `p11_ssh_add -s/-e`, key presence check through `ssh-add -L`, signing check with `-T`.
- **Dependencies/integration:** Requires PKCS#11 setup and standard proxy ssh harness.
- **Risks/study notes:** Minimal but critical baseline for PKCS#11 path before restriction/cert tests.

## `sources/base-system/openssh-portable/regress/agent-ptrace.sh`
- **Purpose:** Verifies ptrace/debug attach hardening for ssh-agent.
- **Important symbols/config:** Skips unsupported OSes, requires `gdb`, setuid-capable filesystem check (`setuid-allowed` helper).
- **Dependencies/integration:** Temporarily modifies agent binary ownership/mode via `SUDO`, then probes attach errors.
- **Risks/study notes:** High privilege sensitivity; can be disruptive if trap cleanup fails.

## `sources/base-system/openssh-portable/regress/agent-restrict.sh`
- **Purpose:** Comprehensive test matrix for agent destination constraints, key visibility, explicit key selection, and multihop paths (including cycles).
- **Important symbols/config:** Helper suite (`expect_succeed/fail`, key hide/restore, multihop script/expect builders), `ssh-add -h ... -H known_hosts`.
- **Dependencies/integration:** Exercises client, server, agent, forwarding, authinfo exposure in one flow.
- **Risks/study notes:** One of the most complex regress scripts; useful as spec for constrained-agent semantics, but fragile to timing/state drift.

## `sources/base-system/openssh-portable/regress/agent-subprocess.sh`
- **Purpose:** Confirms `ssh-agent <command>` exits when subprocess command finishes.
- **Important symbols/config:** Poll loop after reading `$SSH_AGENT_PID`; waits > agent poll interval.
- **Dependencies/integration:** Depends on subprocess mode of `ssh-agent`.
- **Risks/study notes:** Timing-dependent; comments document expected polling behavior.

## `sources/base-system/openssh-portable/regress/agent-timeout.sh`
- **Purpose:** Verifies per-key lifetime expiration in agent (`ssh-add -t`).
- **Important symbols/config:** `SSHAGENT_TIMEOUT=10`, expected empty-agent message after `2*timeout`.
- **Dependencies/integration:** Uses `${SSH_KEYTYPES}` keys precreated by harness.
- **Risks/study notes:** Sleep-based timing can be flaky on overloaded CI.

## `sources/base-system/openssh-portable/regress/agent.sh`
- **Purpose:** Core agent functional suite: startup, key load/list, login using agent-only keys, forwarding, cert auth, key deletion semantics.
- **Important symbols/config:** Starts two agents (`SSH_AUTH_SOCK` and `FW_SSH_AUTH_SOCK`), tests `-D`, `SIGUSR1`, file/stdin deletions, cert-authority principals.
- **Dependencies/integration:** Strong integration across `ssh`, `ssh-add`, `ssh-agent`, `ssh-keygen`, server auth config.
- **Risks/study notes:** Canonical reference for expected agent exit codes and forwarding behavior; many moving parts.

## `sources/base-system/openssh-portable/regress/allow-deny-users.sh`
- **Purpose:** Checks `AllowUsers`/`DenyUsers` precedence and matching.
- **Important symbols/config:** `test_auth(deny, allow, should_succeed)`, `me` vs `nobody`.
- **Dependencies/integration:** Mutates `sshd_proxy` and performs real auth attempts.
- **Risks/study notes:** Simple but authoritative precedence regression guard.

## `sources/base-system/openssh-portable/regress/authinfo.sh`
- **Purpose:** Validates `ExposeAuthInfo` behavior and `SSH_USER_AUTH` env exposure.
- **Important symbols/config:** Baseline with `ExposeAuthInfo=no`; then append `ExposeAuthInfo=yes` and verify publickey line.
- **Dependencies/integration:** Uses remote command inspection and server-side temp auth file.
- **Risks/study notes:** Marked incomplete (`XXX`), only basic coverage.

## `sources/base-system/openssh-portable/regress/banner.sh`
- **Purpose:** Tests SSH banner emission for missing/empty/large banners and `-q` suppression.
- **Important symbols/config:** Iterative banner sizes (0 to 100000), special use of `REAL_SSH` since wrapper strips `-q`.
- **Dependencies/integration:** Server `Banner` directive + client stderr capture.
- **Risks/study notes:** Good for I/O correctness under large banner payloads.

## `sources/base-system/openssh-portable/regress/broken-pipe.sh`
- **Purpose:** Ensures client handles broken output pipes without error.
- **Important symbols/config:** Pipeline to `true`; expects zero status repeatedly.
- **Dependencies/integration:** Uses alternate ssh config target (`ssh_config_config`, `nexthost`).
- **Risks/study notes:** Tiny regression for SIGPIPE handling.

## `sources/base-system/openssh-portable/regress/brokenkeys.sh`
- **Purpose:** Ensures malformed/truncated key line in `authorized_keys` does not block valid keys.
- **Important symbols/config:** Prepends bad RSA line before valid entries, then authenticates.
- **Dependencies/integration:** Requires `start_sshd` and existing valid key material.
- **Risks/study notes:** Script references `$t` without local assignment; relies on harness context.

## `sources/base-system/openssh-portable/regress/cert-file.sh`
- **Purpose:** Tests certificate selection via `IdentityFile`/`CertificateFile`, trust, key-cert matching, and agent interplay.
- **Important symbols/config:** Dual CAs, trusted/untrusted cert files, missing `.pub` cases, explicit `IdentitiesOnly`.
- **Dependencies/integration:** Integrates `ssh-keygen` signing, auth config (`cert-authority`), and agent usage.
- **Risks/study notes:** Good study case for offer-order and mismatch failure modes.

## `sources/base-system/openssh-portable/regress/cert-hostkey.sh`
- **Purpose:** Exhaustive host certificate validation and revocation behavior.
- **Important symbols/config:** Dynamic `HostKeyAlgorithms` ordering, CA anchors (`@cert-authority`), plaintext/KRL revocation sets, validity/principal/constraint tests.
- **Dependencies/integration:** Heavy use of `ssh-keygen` for cert/KRL generation; repeated client connects under varied policy.
- **Risks/study notes:** Core specification-like test for host cert trust and downgrade behavior.

## `sources/base-system/openssh-portable/regress/cert-userkey.sh`
- **Purpose:** Exhaustive user certificate auth tests across principals, trust anchors, revocation, validity, and key options.
- **Important symbols/config:** `AuthorizedPrincipalsFile`, `TrustedUserCAKeys`, `principals=` and `command=` key options, `test_one` matrix.
- **Dependencies/integration:** Uses per-type cert generation and algorithm filters (`PubkeyAcceptedAlgorithms`).
- **Risks/study notes:** Large matrix with many policy combinations; excellent reference for cert auth semantics.

## `sources/base-system/openssh-portable/regress/cfginclude.sh`
- **Purpose:** Validates client `ssh_config Include` behavior (matching order, comments, missing includes, recursion bounds, env/token expansion).
- **Important symbols/config:** `trial()` parses `ssh -G` output hostname, include files `.0/.1/.2/.3`.
- **Dependencies/integration:** Uses `REAL_SSH -G` parse-only path.
- **Risks/study notes:** File contains duplicated script body (older/newer variants); later half adds recursion and expansion checks.

## `sources/base-system/openssh-portable/regress/cfgmatch.sh`
- **Purpose:** Validates `sshd_config Match` effects for `PermitOpen`, criteria parsing, and subsystem behavior in match blocks.
- **Important symbols/config:** Background client with local forward, `-T -C` evaluation matrix for separators (` ` and `=`), invalid subsystem rejection.
- **Dependencies/integration:** Integrates runtime forwarding checks plus static config-eval path.
- **Risks/study notes:** Touches many config files; race/cleanup around background client PID is key.

## `sources/base-system/openssh-portable/regress/cfgmatchlisten.sh`
- **Purpose:** Tests `PermitListen` and `Match` interaction for remote forwarding permissions.
- **Important symbols/config:** `expect_client_ok/fail`, tests address vs bare-port rules, key option `permitlisten=` interaction.
- **Dependencies/integration:** Depends on reverse forwarding success/failure semantics and active background sessions.
- **Risks/study notes:** Forwarding timing-sensitive; good counterpart to `cfgmatch.sh` for listener-side policy.

## `sources/base-system/openssh-portable/regress/cfgparse.sh`
- **Purpose:** Parses/normalizes `sshd_config` and checks idempotence/stable expansion (`-T` roundtrips).
- **Important symbols/config:** `SSHD_KEYS` minimal config extraction; `ListenAddress` order tests; `MaxStartups` idempotence.
- **Dependencies/integration:** Uses `sudo sshd -T` parse path only.
- **Risks/study notes:** Good parser regression smoke; doesn’t test runtime auth behavior.

## `sources/base-system/openssh-portable/regress/channel-timeout.sh`
- **Purpose:** Validates `ChannelTimeout` behavior for command/subsystem/multiplex/global idle cases.
- **Important symbols/config:** `session:command`, wildcard selectors, mux helpers, slow wrapper for SFTP subsystem.
- **Dependencies/integration:** Requires functional mux/control socket and sftp subsystem rewrites.
- **Risks/study notes:** Timing-heavy; expected exit `255` vs command status is central assertion.

## `sources/base-system/openssh-portable/regress/check-perm.c`
- **Purpose:** Helper utility to validate chroot path safety and AuthorizedKeysCommand path safety.
- **Important symbols/config:** `safely_chroot()`, `auth_secure_path()`, modes `-m chroot|keys-command`.
- **Dependencies/integration:** Reuses logic mirrored from OpenSSH code (`session.c`, `auth.c`, `platform.c`).
- **Risks/study notes:** Comment warns to keep logic in sync with production code; mismatch risks false pass/fail in tests.

## `sources/base-system/openssh-portable/regress/cipher-speed.sh`
- **Purpose:** Measures throughput across cipher/MAC combos.
- **Important symbols/config:** Enables all ciphers/MACs in server config; parses transfer rates from stderr.
- **Dependencies/integration:** Uses `dd` remote sink and large generated data file.
- **Risks/study notes:** Performance benchmark, not strict correctness; output parsing may vary across tool versions.

## `sources/base-system/openssh-portable/regress/conch-ciphers.sh`
- **Purpose:** Interop transfer tests using Twisted `conch` client.
- **Important symbols/config:** Gated by `REGRESS_INTEROP_CONCH=yes` and controlling TTY requirement.
- **Dependencies/integration:** Requires external `conch` binary and OpenSSH server.
- **Risks/study notes:** External-client quirks noted (extra `cat` due to FD bug).

## `sources/base-system/openssh-portable/regress/connect-bigconf.sh`
- **Purpose:** Smoke test for very large `sshd_config`.
- **Important symbols/config:** Appends 10,000 `Match`/`ChrootDirectory` lines before startup.
- **Dependencies/integration:** Uses normal direct connect path after config inflation.
- **Risks/study notes:** Good parser/perf regression guard; simplistic pass criterion (single connect).

## `sources/base-system/openssh-portable/regress/connect-privsep.sh`
- **Purpose:** Tests proxy connect under legacy `UsePrivilegeSeparation` modes and varied malloc options.
- **Important symbols/config:** `yes` and `sandbox`, `MALLOC_OPTIONS` sweep.
- **Dependencies/integration:** Uses proxied connect target `999.999.999.999` in harness-specific setup.
- **Risks/study notes:** Legacy directive; mainly backward-compat/sandbox-hardening regression.

## `sources/base-system/openssh-portable/regress/connect-uri.sh`
- **Purpose:** Tests `ssh://` URI parsing, including trailing slash and invalid path component behavior.
- **Important symbols/config:** Removes `Port`/`User` from config to force URI authority parsing.
- **Dependencies/integration:** Requires running test sshd and URI support in client.
- **Risks/study notes:** Good targeted parser/behavior check.

## `sources/base-system/openssh-portable/regress/connect.sh`
- **Purpose:** Basic direct and explicit `ProxyCommand` connectivity smoke test.
- **Important symbols/config:** `start_sshd`, direct `somehost`, and `proxycommand $NC %h %p`.
- **Dependencies/integration:** Core sanity gate before advanced tests.
- **Risks/study notes:** Minimal but foundational.

## `sources/base-system/openssh-portable/regress/connection-timeout.sh`
- **Purpose:** Validates `UnusedConnectionTimeout` for control-master sessions.
- **Important symbols/config:** Control socket checks (`-O check/exit`), session inhibition, listener cases (`-L/-R/-D`).
- **Dependencies/integration:** Requires FD passing (skips if disabled).
- **Risks/study notes:** Lifecycle and timeout timing are central; robust cleanup via trap.

## `sources/base-system/openssh-portable/regress/dhgex.sh`
- **Purpose:** Tests DH-GEX group-size negotiation against cipher-security expectations.
- **Important symbols/config:** `ssh_test_dhgex(bits,cipher,kex)`, log grep for `SSH2_MSG_KEX_DH_GEX_REQUEST(min<bits<max)`.
- **Dependencies/integration:** Requires DH-GEX kex availability and detailed client logs.
- **Risks/study notes:** Tight coupling to debug log text; good crypto-policy regression signal.

## `sources/base-system/openssh-portable/regress/dropbear-ciphers.sh`
- **Purpose:** Interop matrix for Dropbear client vs OpenSSH server across ciphers/MACs/key types.
- **Important symbols/config:** `REGRESS_INTEROP_DROPBEAR` gate, `dbclient -c/-m help` discovery.
- **Dependencies/integration:** External Dropbear tools and prepared Dropbear identities.
- **Risks/study notes:** External tool output format changes can break discovery parsing.

## `sources/base-system/openssh-portable/regress/dropbear-kex.sh`
- **Purpose:** Interop key-exchange tests with Dropbear client (server forced per-kex).
- **Important symbols/config:** KEX list built conditionally from OpenSSH and Dropbear capabilities.
- **Dependencies/integration:** Requires Dropbear client and harness proxy wrapper.
- **Risks/study notes:** Works around Dropbear lacking direct kex selection flag by server forcing.

## `sources/base-system/openssh-portable/regress/dropbear-server.sh`
- **Purpose:** Runs Dropbear server and verifies OpenSSH client interop across cipher/MAC matrix.
- **Important symbols/config:** Version gate for `-D`, hostkey conversion via `dropbearconvert`, auth key dir under `/var/run`.
- **Dependencies/integration:** Needs Dropbear server/client tools and likely `SUDO`.
- **Risks/study notes:** Touches `/var/run`; environment/permissions fragile.

## `sources/base-system/openssh-portable/regress/dynamic-forward.sh`
- **Purpose:** Tests SOCKS dynamic forwarding in both local (`-D`) and remote (`-R`) forms plus `PermitRemoteOpen`.
- **Important symbols/config:** Control master lifecycle helpers, SOCKS 4/4A/5 checks via netcat wrapper.
- **Dependencies/integration:** Requires netcat with proxy capabilities and multiplex support.
- **Risks/study notes:** Good end-to-end policy/forwarding test; timing and platform netcat behavior matter.

## `sources/base-system/openssh-portable/regress/ed25519_openssh.prv`
- **Purpose:** Static test fixture private key in OpenSSH format.
- **Important symbols/config:** Used by fingerprint/SSHFP/import-conversion tests.
- **Dependencies/integration:** Paired with `ed25519_openssh.pub`.
- **Risks/study notes:** Fixture integrity is critical; accidental edits break deterministic hash tests.

## `sources/base-system/openssh-portable/regress/ed25519_openssh.pub`
- **Purpose:** Static public key fixture matching `ed25519_openssh.prv`.
- **Important symbols/config:** Source of expected SSHFP values.
- **Dependencies/integration:** Consumed by `keygen-sshfp.sh` and other keygen checks.
- **Risks/study notes:** Must remain immutable for hardcoded digest assertions.

## `sources/base-system/openssh-portable/regress/envpass.sh`
- **Purpose:** Tests `SendEnv`/`SetEnv` behavior and precedence with server `SetEnv`.
- **Important symbols/config:** Uses `_XXX_TEST*` accepted patterns; first-match-wins assertions.
- **Dependencies/integration:** Modifies both client and server config; executes inline shell assertions remotely.
- **Risks/study notes:** Strong coverage of env precedence semantics; depends on harness allowlist policy.

## `sources/base-system/openssh-portable/regress/exit-status-signal.sh`
- **Purpose:** Ensures ssh client returns failure when terminated by signal.
- **Important symbols/config:** Background ssh, PID kill, wait status check (`!=0` expected).
- **Dependencies/integration:** Relies on remote command writing pidfile.
- **Risks/study notes:** Minimal but valuable behavioral guarantee.

## `sources/base-system/openssh-portable/regress/exit-status.sh`
- **Purpose:** Verifies propagation of remote exit status, including after stdout/stderr early close.
- **Important symbols/config:** Status set `{0,1,4,5,44}` and delayed-close shell.
- **Dependencies/integration:** Uses proxy host path.
- **Risks/study notes:** Good regression for channel-close/status ordering bugs.

## `sources/base-system/openssh-portable/regress/forcecommand.sh`
- **Purpose:** Tests `ForceCommand` in key options, global config, and `Match`; checks subsystem override behavior.
- **Important symbols/config:** Helper to rewrite `authorized_keys`, SFTP transfer used to detect subsystem viability.
- **Dependencies/integration:** Integrates `ssh`, `sftp`, `sshd` config mutation.
- **Risks/study notes:** Covers precedence subtleties between key option and server config.

## `sources/base-system/openssh-portable/regress/forward-control.sh`
- **Purpose:** Validates server/key control of forwarding (`AllowTcpForwarding`, `PermitOpen`, `PermitListen`, `restrict`/`no-port-forwarding` options).
- **Important symbols/config:** `check_lfwd/check_rfwd`, matrix helpers `lperm_tests` and `rperm_tests`.
- **Dependencies/integration:** Uses control master sockets and real local/remote forward probes.
- **Risks/study notes:** Comprehensive policy matrix; high value for authorization regressions.

## `sources/base-system/openssh-portable/regress/forwarding.sh`
- **Purpose:** End-to-end local/remote forward chaining, clear-forwarding behavior, stdio forwarding, and Unix socket forwarding.
- **Important symbols/config:** Multi-hop port chain generation, `ClearAllForwardings`, control socket lifecycle.
- **Dependencies/integration:** Requires netcat and forwarding-capable client/server setup.
- **Risks/study notes:** Broad functional coverage; multiple background masters increase cleanup sensitivity.

## `sources/base-system/openssh-portable/regress/gss-auth.sh`
- **Purpose:** End-to-end GSSAPI auth test with temporary MIT Kerberos KDC and hostname emulation.
- **Important symbols/config:** KDC setup (`krb5kdc`, `kadmin.local`, `kinit`), NSS wrapping (`libnss_wrapper.so`), strict acceptor check matrix.
- **Dependencies/integration:** Requires GSS build, Kerberos tooling, nss_wrapper library.
- **Risks/study notes:** Highly environment-dependent; most complex external dependency footprint in this set.

## `sources/base-system/openssh-portable/regress/host-expand.sh`
- **Purpose:** Verifies `%n` and `%h` token expansion in `LocalCommand`.
- **Important symbols/config:** `PermitLocalCommand yes`, expected output `somehost` + resolved host.
- **Dependencies/integration:** Client-side config expansion path.
- **Risks/study notes:** Small but precise token-expansion regression.

## `sources/base-system/openssh-portable/regress/hostbased.sh`
- **Purpose:** Hostbased authentication test, optionally with automated global setup.
- **Important symbols/config:** Requires `TEST_SSH_HOSTBASED_AUTH` and `SUDO`; optional `setupandrun` mutates system configs/known_hosts.
- **Dependencies/integration:** Uses real system host keys and `ssh-keysign` semantics.
- **Risks/study notes:** Potentially invasive to host system; explicitly warns this.

## `sources/base-system/openssh-portable/regress/hostkey-agent.sh`
- **Purpose:** Tests `HostKeyAgent` server mode, including cert hostkeys and multi-hostkey update behavior.
- **Important symbols/config:** Loads host private keys into agent, removes disk private keys, validates raw and cert hostkey auth.
- **Dependencies/integration:** Requires working ssh-agent and hostkey/cert negotiation support.
- **Risks/study notes:** Strong coverage of “keys only in agent” deployment model.

## `sources/base-system/openssh-portable/regress/hostkey-rotate.sh`
- **Purpose:** Tests hostkey learning/rotation with `UpdateHostkeys`.
- **Important symbols/config:** Handles buggy `grep` versions fallback, `expect_nkeys`, key replacement and add/remove flows.
- **Dependencies/integration:** Needs writable known_hosts and dynamic sshd hostkey reconfiguration.
- **Risks/study notes:** Subtle state transitions; useful for trust-on-first-use update semantics.

## `sources/base-system/openssh-portable/regress/integrity.sh`
- **Purpose:** Corruption-in-transit test ensuring MAC/AEAD integrity failures are detected.
- **Important symbols/config:** Injects bit flips via `modpipe` in proxied stream; classifies resulting error types.
- **Dependencies/integration:** Depends on debug logs and custom proxy pipeline.
- **Risks/study notes:** Offset-based corruption is brittle; still valuable crypto integrity regression.

## `sources/base-system/openssh-portable/regress/kbdint.sh`
- **Purpose:** Keyboard-interactive auth tests using scripted `SSH_ASKPASS` responses.
- **Important symbols/config:** Requires `${OBJ}/kbdintpw` and `SUDO`; checks good/bad/2nd-try/empty/huge/spam password paths.
- **Dependencies/integration:** Uses askpass forced mode (`SSH_ASKPASS_REQUIRE=force`).
- **Risks/study notes:** Security-sensitive (stores plaintext password file); intentionally opt-in only.

## `sources/base-system/openssh-portable/regress/kextype.sh`
- **Purpose:** Smoke test login across all supported key-exchange algorithms.
- **Important symbols/config:** Server opened to all KEX, client iterates each KEX multiple times.
- **Dependencies/integration:** Pure runtime connect tests per KEX.
- **Risks/study notes:** Broad but shallow; no per-KEX semantic assertions beyond successful auth.

## `sources/base-system/openssh-portable/regress/key-options.sh`
- **Purpose:** Tests `authorized_keys` options: `command=`, `no-pty`, `restrict`, `environment=`, `from=`, `expiry-time=`.
- **Important symbols/config:** Dynamic rewriting of authorized_keys; helper checks for PTY allocation/pass-fail.
- **Dependencies/integration:** Needs server config mutation (`PermitUserEnvironment yes`) and optional PTY capability.
- **Risks/study notes:** Good precedence/constraint coverage; PTY assertions are platform-dependent.

## `sources/base-system/openssh-portable/regress/keygen-change.sh`
- **Purpose:** Verifies `ssh-keygen -p` passphrase change across supported key types.
- **Important symbols/config:** Two passphrases (`secret1` -> `2secret`) looped over `${SSH_KEYTYPES}`.
- **Dependencies/integration:** Relies on keygen support for each type.
- **Risks/study notes:** Straightforward functional smoke.

## `sources/base-system/openssh-portable/regress/keygen-comment.sh`
- **Purpose:** Tests fingerprint output comment extraction from private/public keys across formats.
- **Important symbols/config:** Formats `''`, `RFC4716`, `PKCS8`, `PEM`; regex checks expected fingerprint line structure.
- **Dependencies/integration:** Uses `ssh-keygen -l` and format conversion behavior.
- **Risks/study notes:** Explicitly documents old-format limitation (`no comment` fallback).

## `sources/base-system/openssh-portable/regress/keygen-convert.sh`
- **Purpose:** Tests key import/export (RFC4716) and public key extraction from passphrase-protected private keys.
- **Important symbols/config:** Askpass helper script for non-interactive `-y`, optional `-e/-i` capability detection.
- **Dependencies/integration:** Uses `ssh-keygen` feature probing and per-type loops.
- **Risks/study notes:** Good compatibility check for legacy conversion paths.

## `sources/base-system/openssh-portable/regress/keygen-knownhosts.sh`
- **Purpose:** Extensive `ssh-keygen` known_hosts operations test: find, hash, remove, markers, wildcards, invalid lines.
- **Important symbols/config:** `expect_key`, `check_find`, hashed lookups (`-HF`), remove and hash mutation checks.
- **Dependencies/integration:** Pure keygen file-processing path.
- **Risks/study notes:** High-value parser/transform correctness suite for known_hosts tooling.

## `sources/base-system/openssh-portable/regress/keygen-moduli.sh`
- **Purpose:** Tests `ssh-keygen -M screen` checkpoint/start-line/line-count processing with sample `moduli.in`.
- **Important symbols/config:** Runs only if DH group KEX exists.
- **Dependencies/integration:** Depends on deterministic 3-line fixture.
- **Risks/study notes:** Focused option-behavior regression.

## `sources/base-system/openssh-portable/regress/keygen-sshfp.sh`
- **Purpose:** Verifies deterministic SSHFP generation (SHA1/SHA256) and algorithm selection output.
- **Important symbols/config:** Hardcoded expected fingerprints for ed25519 (and RSA if supported), `-Ohashalg=...`.
- **Dependencies/integration:** Uses static fixtures (`ed25519_openssh.pub`, `rsa_openssh.pub`).
- **Risks/study notes:** Fixture drift immediately breaks test, by design.

## `sources/base-system/openssh-portable/regress/keys-command.sh`
- **Purpose:** Tests `AuthorizedKeysCommand` execution, argument substitution tokens, and environment sanitization.
- **Important symbols/config:** Script placed under `/var/run`, validates `%u %k %t %f` argument values and `$PATH` hardening.
- **Dependencies/integration:** Requires suitable permissions and `check-perm` validation.
- **Risks/study notes:** Privilege/path constraints can cause expected skips on restricted systems.

## `sources/base-system/openssh-portable/regress/keyscan.sh`
- **Purpose:** Smoke test `ssh-keyscan` per key type against local test sshd.
- **Important symbols/config:** Server configured with all supported hostkey algos.
- **Dependencies/integration:** Requires running sshd and working `ssh-keyscan`.
- **Risks/study notes:** Basic availability/compatibility check, not output-content verification.

## `sources/base-system/openssh-portable/regress/keytype.sh`
- **Purpose:** Tests login across user/host key-type combinations derived from supported algorithms and bit sizes.
- **Important symbols/config:** `kname_to_ktype`, per-type key generation, server/client algorithm pinning.
- **Dependencies/integration:** Relies on generated key files and known_hosts rewrite per iteration.
- **Risks/study notes:** Broad matrix; includes FIDO key placeholders if supported.

## `sources/base-system/openssh-portable/regress/knownhosts-command.sh`
- **Purpose:** Tests client `KnownHostsCommand` behavior: success path, empty output, non-zero exit, and argument values.
- **Important symbols/config:** Disables static known_hosts files; command receives `%t %K %u`.
- **Dependencies/integration:** Uses hostkey algorithm pinning and script assertions.
- **Risks/study notes:** Validates strictness of command exit/output requirements.

## `sources/base-system/openssh-portable/regress/knownhosts.sh`
- **Purpose:** Tests known_hosts hashing/learning and newline-edge handling.
- **Important symbols/config:** `HashKnownHosts=yes`, strict/non-strict hostkey checking transitions.
- **Dependencies/integration:** Requires writable known_hosts in test object dir.
- **Risks/study notes:** Good edge-case coverage for malformed trailing line handling.

## `sources/base-system/openssh-portable/regress/krl.sh`
- **Purpose:** Comprehensive KRL generation and verification test (keys, certs, serials, key IDs, hashes, wildcard CAs, updates).
- **Important symbols/config:** `genkrls`, `check_krl`, `test_rev/test_all`, multi-CA revocation patterns.
- **Dependencies/integration:** Heavy `ssh-keygen` KRL feature coverage and many generated artifacts.
- **Risks/study notes:** Core reference for KRL semantics; complexity makes it high-value and high-maintenance.

## `sources/base-system/openssh-portable/regress/limit-keytype.sh`
- **Purpose:** Tests `PubkeyAcceptedAlgorithms` restrictions with plain keys, certs, and `Match` overrides.
- **Important symbols/config:** `keytype()` mapper, controlled cert/private key offerings, principals file setup.
- **Dependencies/integration:** Integrates keygen cert signing and per-config authentication attempts.
- **Risks/study notes:** Captures subtle policy interactions; useful for algorithm deprecation/refinement work.

## `sources/base-system/openssh-portable/regress/localcommand.sh`
- **Purpose:** Simple check that `LocalCommand` executes when allowed.
- **Important symbols/config:** `PermitLocalCommand yes`, `LocalCommand echo foo`.
- **Dependencies/integration:** Client-only config behavior.
- **Risks/study notes:** Tiny regression guard.

## `sources/base-system/openssh-portable/regress/login-timeout.sh`
- **Purpose:** Ensures hung pre-auth connection is dropped after `LoginGraceTime`, allowing subsequent real login.
- **Important symbols/config:** Uses fake `telnet` client to consume startup slot with `MaxStartups 1`.
- **Dependencies/integration:** Requires `telnet` availability.
- **Risks/study notes:** Timing-based; network tool behavior may vary.

## `sources/base-system/openssh-portable/regress/match-subsystem.sh`
- **Purpose:** Tests `Subsystem` directive resolution/override inside and outside `Match` blocks.
- **Important symbols/config:** `try_subsystem(id,subsystem,expected_exit)` with config validation `sshd -tf`.
- **Dependencies/integration:** Uses `ssh -s` subsystem invocation path.
- **Risks/study notes:** Good regression for precedence/no-clobber semantics.

## `sources/base-system/openssh-portable/regress/mkdtemp.c`
- **Purpose:** Portable helper to create temporary directory (`mktemp -d -t` equivalent).
- **Important symbols/config:** Uses `$TMPDIR` fallback `/tmp`, `mkdtemp()` and prints path.
- **Dependencies/integration:** Utility invoked by harness scripts needing portable temp dir creation.
- **Risks/study notes:** Small utility; path length handling via `PATH_MAX` check.

## `sources/base-system/openssh-portable/regress/modpipe.c`
- **Purpose:** Stream mutator utility for fault injection in protocol tests.
- **Important symbols/config:** `-m xor:offset:value`, `-m andor:offset:val1:val2`, optional `-w` warnings for unreached mods.
- **Dependencies/integration:** Used notably by integrity tests through proxycommand pipelines.
- **Risks/study notes:** Offset semantics are absolute stream offsets; incorrect offsets lead to misleading results.

## `sources/base-system/openssh-portable/regress/moduli.in`
- **Purpose:** Fixture input for `ssh-keygen -M screen` tests.
- **Important symbols/config:** Three sample DH candidate lines with varied test fields.
- **Dependencies/integration:** Consumed by `keygen-moduli.sh`.
- **Risks/study notes:** Line-count expectations depend on this file staying exactly structured.

## `sources/base-system/openssh-portable/regress/multiplex.sh`
- **Purpose:** Very broad control-master/multiplexing test suite: command execution, env passing, transfers, forwards, control commands (`check/forward/cancel/conninfo/exit/stop`).
- **Important symbols/config:** `CTL` socket, readiness wait loop, mode tests (`-Oproxy`), conninfo algorithm checks.
- **Dependencies/integration:** Requires FD passing and stable control socket semantics.
- **Risks/study notes:** Large and timing-sensitive; key reference for multiplex feature behavior and admin commands.

## `sources/base-system/openssh-portable/regress/multipubkey.sh`
- **Purpose:** Tests `AuthenticationMethods publickey,publickey` with combinations of plain keys and certs.
- **Important symbols/config:** Uses one certified key plus another plain key; tests match/no-match config blocks.
- **Dependencies/integration:** Requires CA/trusted principals setup and explicit identity ordering.
- **Risks/study notes:** Validates that same underlying key+cert cannot satisfy two distinct pubkey steps.

