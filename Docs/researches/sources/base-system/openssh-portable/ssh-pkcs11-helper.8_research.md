# Research: sources/base-system/openssh-portable/ssh-pkcs11-helper.8

Source group: `group-004269-b4ed74d80499`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/openssh-portable/ssh-keygen.c`
- **Purpose:** Main `ssh-keygen` implementation; multiplexes many modes: key generation, conversion/import/export, fingerprinting, cert signing/showing, known_hosts editing, KRL generate/check, moduli workflows, `-Y` detached signature workflows, PKCS#11 and FIDO flows.
- **Important symbols/config:** Large global option state (`identity_file`, passphrases, `cert_*`, `certflags_*`, `convert_format`, `private_key_format`, `rounds`, `sk_provider`, `pkcs11provider`); compile-time gates `WITH_OPENSSL`, `ENABLE_PKCS11`, `ENABLE_SK_INTERNAL`.
- **Dependencies:** Heavy use of `sshkey`, `sshbuf`, `authfile`, `hostfile`, `krl`, `sshsig`, `ssh-sk`, `authfd`; OpenSSL for RSA/ECDSA/PEM/PKCS8/moduli; PKCS#11 and FIDO helper APIs.
- **Integration role:** User-facing control plane for key lifecycle and metadata policy; bridges CLI options to low-level key/cert/KRL/signature subsystems and helper-backed hardware flows.
- **Risks:** High-complexity single translation unit with shared mutable globals; many `fatal()/exit()` paths (hard fail semantics); legacy format parsing/conversion code is attack surface; file overwrite/rename flows are careful but still TOCTTOU-sensitive around `stat()`/interactive prompts.
- **Study notes:** Best entry is `main()` option parse/dispatch, then follow `do_*` handlers by feature (`do_ca_sign`, `do_gen_krl`, `sig_*`, `do_known_hosts`, `do_download_sk`).

## FILE: `sources/base-system/openssh-portable/ssh-keyscan.1`
- **Purpose:** Manual for `ssh-keyscan` bulk host-key collection.
- **Important symbols/config:** Documents `-4/-6`, `-c`, `-D`, `-H`, `-O hashalg=`, `-p`, `-T`, `-t`, `-f`, `-q`, `-v`; default key types include `ecdsa`, `ed25519`, `ecdsa-sk`, `ed25519-sk`, `rsa`.
- **Dependencies:** References `sshd(8)` host keys and SSHFP/RFC4255 output model.
- **Integration role:** Operational guidance for generating/maintaining `known_hosts` and DNS SSHFP records at scale.
- **Risks:** Explicitly warns unverified scan output is MITM-prone; should be treated as discovery/bootstrap, not trust proof.
- **Study notes:** Compare options here against `ssh-keyscan.c` parser to validate behavioral parity.

## FILE: `sources/base-system/openssh-portable/ssh-keyscan.c`
- **Purpose:** Nonblocking parallel scanner that connects to many hosts and extracts host keys/certs without login.
- **Important symbols/config:** `KT_*` bitmask key-type selection; global knobs `IPv4or6`, `ssh_port`, `timeout`, `hash_hosts`, `print_sshfp`, `get_cert`; connection state machine via `con` and timeout `TAILQ`.
- **Dependencies:** `kex`/`packet`/`dispatch` for minimal SSH2 handshake, `host_hash`, `export_dns_rr`, `addr_pton_cidr` for CIDR expansion, `poll/ppoll`.
- **Integration role:** Fast collection backend for fleet host-key inventory and SSHFP publication.
- **Risks:** `MAXMAXFD` hard-caps concurrency; linear fd scan each loop; transient network errors trigger recycle/retry semantics that can hide root causes in huge scans.
- **Study notes:** Track flow `do_host` → `conalloc` → `conloop` → `congreet` → `keygrab_ssh2` → callback `key_print_wrapper`.

## FILE: `sources/base-system/openssh-portable/ssh-keysign.8`
- **Purpose:** Manual for `ssh-keysign`, the helper used by `ssh` for host-based authentication signatures.
- **Important symbols/config:** Disabled by default; enabled via `EnableSSHKeysign yes` in `/etc/ssh/ssh_config`; relies on host private key files.
- **Dependencies:** Tied to `ssh(1)` hostbased auth flow and host key permissions/setuid requirements.
- **Integration role:** Documents trust and privilege model for host-key-based user auth.
- **Risks:** Security-sensitive: requires strict root ownership and limited readability of host private keys.
- **Study notes:** Use with `ssh-keysign.c` to understand protocol framing/validation details.

## FILE: `sources/base-system/openssh-portable/ssh-keysign.c`
- **Purpose:** Privileged signer helper validating hostbased auth requests from `ssh` and signing only valid messages with local host keys.
- **Important symbols/config:** `valid_request()` strictly parses expected SSH2 userauth packet fields; checks session-id length, method `hostbased`, hostname with trailing dot, local username match.
- **Dependencies:** `readconf` to enforce `EnableSSHKeysign`; `authfile`/`sshkey` for host keys; `msg` framing over stdio; `uidswap` and `pledge`.
- **Integration role:** Security boundary between unprivileged client process and root-readable host private keys.
- **Risks:** Strict validation may reject edge-case-but-legit requests; hardcoded host key paths (comment notes this); any parser bug is high impact due privilege.
- **Study notes:** Follow privilege lifecycle: early key open, drop UID, config check, request validation, key match, sign, framed reply.

## FILE: `sources/base-system/openssh-portable/ssh-pkcs11-client.c`
- **Purpose:** Client-side broker for PKCS#11 operations via `ssh-pkcs11-helper` subprocesses.
- **Important symbols/config:** `struct helper` table keyed by provider path and tracked key blobs; message framing helpers `send_msg/recv_msg`; API impls `pkcs11_add_provider`, `pkcs11_sign`, `pkcs11_make_cert`, `pkcs11_key_free`.
- **Dependencies:** Agent protocol constants (`authfd.h`), `sshbuf` serialization, fork/exec/socketpair process IPC.
- **Integration role:** Isolates direct token/provider interaction out-of-process while exposing a simple in-process API to `ssh`, `ssh-agent`, `ssh-keygen`.
- **Risks:** Linear key/provider lookups; `helper_terminate` has `/* XXX waitpid() */` (potential zombie handling gap); many fatal paths on internal inconsistency.
- **Study notes:** Inspect lifecycle symmetry: add provider → helper_add_key bookkeeping → sign/free → helper teardown when key count hits zero.

## FILE: `sources/base-system/openssh-portable/ssh-pkcs11-helper.8`
- **Purpose:** Manual for PKCS#11 helper subprocess.
- **Important symbols/config:** Only option is verbosity `-v` (up to 3).
- **Dependencies:** Invoked automatically by `ssh`, `ssh-agent`, `ssh-keygen`.
- **Integration role:** Documents externalized PKCS#11 execution model and debug controls.
- **Risks:** Not a direct-user tool; misuse assumptions can lead to confusion during troubleshooting.
- **Study notes:** Pair with `ssh-pkcs11-client.c`/`ssh-pkcs11-helper.c` for protocol-level behavior.

## FILE: `sources/base-system/openssh-portable/ssh-pkcs11-helper.c`
- **Purpose:** Helper daemon speaking agent-like protocol over stdin/stdout to add smartcard keys and perform signing.
- **Important symbols/config:** Bounded packet parser (`MAX_MSG_LENGTH`), buffered queues `iqueue/oqueue`, handlers `process_add` and `process_sign`; compile-time split on `ENABLE_PKCS11`.
- **Dependencies:** `poll`, `sshbuf`, `authfd` message types, backend `pkcs11_*` APIs.
- **Integration role:** Sandboxes PKCS#11 interactions in a short-lived dedicated process with simple framed IPC.
- **Risks:** Single-provider assumption (`providername` global); strict packet parser exits on anomalies; no multi-client/session abstraction.
- **Study notes:** Main loop shows backpressure design: reserve checks gate reads and processing based on output buffer capacity.

## FILE: `sources/base-system/openssh-portable/ssh-pkcs11.c`
- **Purpose:** Core PKCS#11 backend: dynamic provider loading, slot/session/login management, key/cert discovery, and token-backed signing.
- **Important symbols/config:** Provider/key registries via `TAILQ`; `pkcs11_register_provider`, `pkcs11_fetch_keys/certs`, `pkcs11_sign_*` (RSA/ECDSA/ED25519); optional keygen/destroy under `WITH_PKCS11_KEYGEN`.
- **Dependencies:** `dlopen`/`dlsym` (`C_GetFunctionList`), PKCS#11 API (`pkcs11.h`), OpenSSL for RSA/ECDSA/X509 parsing, OpenSSH key/signature encoders.
- **Integration role:** Authoritative implementation behind both direct and helper-mediated PKCS#11 usage across OpenSSH tools.
- **Risks:** Complex token interoperability code; many vendor-dependent attribute assumptions; global mutable registries are not thread-safe; dynamic library loading is security-sensitive.
- **Study notes:** For signing correctness, trace `pkcs11_lookup_key` → `pkcs11_get_key` → per-algorithm sign/encode path.

## FILE: `sources/base-system/openssh-portable/ssh-pkcs11.h`
- **Purpose:** Public PKCS#11 API contract for OpenSSH components.
- **Important symbols/config:** Error codes (`SSH_PKCS11_ERR_*`), lifecycle/signing function prototypes, optional keygen/destroy APIs, `pkcs11_make_cert` declaration.
- **Dependencies:** Forward-declares `struct sshkey`; used by client/helper/backend callers.
- **Integration role:** Stable interface seam between consumers (`ssh`, `ssh-agent`, `ssh-keygen`) and PKCS#11 implementations.
- **Risks:** Small surface but ABI/semantic mismatches would cascade widely.
- **Study notes:** Map each prototype to impl location (`ssh-pkcs11.c` vs `ssh-pkcs11-client.c`) when tracing behavior.

## FILE: `sources/base-system/openssh-portable/ssh-rsa.c`
- **Purpose:** RSA `sshkey_impl` backend: key allocation/generation, serialize/deserialize, copy/equality, sign/verify, and RSA hash-alg mapping.
- **Important symbols/config:** `ssh_rsa_hash_id_from_keyname`, `ssh_rsa_encode_store_sig`, CRT completion helper `ssh_rsa_complete_crt_parameters`; key impl tables for plain/cert/sha2 sig-only variants.
- **Dependencies:** OpenSSL EVP/RSA/BN, OpenSSH digest and sshbuf layers.
- **Integration role:** Canonical RSA behavior used by generic sshkey subsystem and PKCS#11 adapter encode/verify compatibility.
- **Risks:** Supports legacy SHA1 (`ssh-rsa`) for compatibility; sensitive bignum parsing and CRT reconstruction paths must remain constant-time-safe and validated.
- **Study notes:** Signature pipeline is clean: choose hash alg from keyname → digest+EVP sign/verify → OpenSSH wire-format encode/decode.

## FILE: `sources/base-system/openssh-portable/ssh-sandbox.h`
- **Purpose:** Minimal interface for ssh sandbox lifecycle hooks.
- **Important symbols/config:** `ssh_sandbox_init(struct monitor *)`, `ssh_sandbox_child(struct ssh_sandbox *)`.
- **Dependencies:** Opaque `monitor` and `ssh_sandbox` types; implementation elsewhere.
- **Integration role:** Compile-time abstraction point for privilege separation sandboxing.
- **Risks:** Header-only view; behavior depends entirely on platform-specific implementation.
- **Study notes:** Useful as entry marker when tracing pre-auth sandbox setup in server-side code.

## FILE: `sources/base-system/openssh-portable/ssh-sk-client.c`
- **Purpose:** Client wrapper for FIDO/U2F security-key operations via external `ssh-sk-helper`.
- **Important symbols/config:** Helper spawn/reap (`start_helper`, `reap_helper`), framed request/response (`client_converse`), ops: `sshsk_sign`, `sshsk_enroll`, `sshsk_load_resident`, resident-key free helpers; env override `SSH_SK_HELPER`.
- **Dependencies:** `sshbuf` + `ssh_msg_send/recv` protocol, `sshkey` serialization, fork/exec/socketpair/waitpid.
- **Integration role:** Keeps authenticator/provider interaction out of long-lived main process while exposing synchronous APIs to callers.
- **Risks:** Per-call helper process cost; strict version/type checks can hard-fail on protocol skew; env helper override is operationally useful but security-sensitive.
- **Study notes:** Focus on wire protocol contract (`SSH_SK_HELPER_VERSION`, message types) and cleanup paths preserving errno + zeroing sensitive buffers.

## FILE: `sources/base-system/openssh-portable/ssh-sk-helper.8`
- **Purpose:** Manual for `ssh-sk-helper`, the FIDO authenticator helper subprocess.
- **Important symbols/config:** Only `-v` verbosity option (stackable).
- **Dependencies:** Used indirectly by `ssh`, `ssh-agent`, `ssh-keygen`.
- **Integration role:** Documents debug and invocation expectations for externalized security-key operations.
- **Risks:** Not user-facing; direct invocation expectations are unsupported.
- **Study notes:** Cross-read with `ssh-sk-client.c` for operational troubleshooting of enroll/sign/resident-key flows.

