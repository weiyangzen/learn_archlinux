# Research: sources/base-system/openssh-portable/ssh-ed25519-sk.c

Source group: `group-004268-371126a50969`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/openssh-portable/ssh-agent.1`
- **Purpose:** Manpage for `ssh-agent`; defines runtime modes (print env, run command under agent, kill agent, stale-socket cleanup) and security behavior.
- **Important options/config:** `-O allow-remote-pkcs11`, `-O no-restrict-websafe`, `-O websafe-allow=...`, `-P allowed_providers`, `-t life`, `-T` tmpdir socket mode, `-u/-U` stale socket handling, socket activation via `LISTEN_FDS`/`LISTEN_PID`.
- **Dependencies/interfaces:** Documents interaction with `ssh(1)`, `ssh-add(1)`, `ssh-keygen(1)`, `ssh_config(5)` pattern syntax.
- **Integration role:** Contract for user/admin behavior and expected environment variables (`SSH_AUTH_SOCK`, `SSH_AGENT_PID`) consumed by SSH clients and tooling.
- **Risks/caveats documented:** Agent socket abuse by same user/root, forwarding caveats, remote provider loading controls, FIDO “websafe” protections that can be bypassed by non-SSH forwarding tools.
- **Study notes:** Use this as behavioral baseline when reading `ssh-agent.c`; especially map `-O/-P/-u/-U/-T` and socket-activation semantics.

### `sources/base-system/openssh-portable/ssh-agent.c`
- **Purpose:** Full ssh-agent daemon implementation: socket lifecycle, client protocol parsing, key store management, signing, constraints, locking, and event loop.
- **Important symbols/config:** `Identity`, `SocketEntry`, destination constraints (`dest_constraint*`), `AGENT_MAX_*` limits, `allowed_providers`, `remote_add_provider`, `restrict_websafe`, `websafe_allowlist`, lock state (`locked`, `lock_pwhash`).
- **Dependencies:** Core OpenSSH libs (`sshbuf`, `sshkey`, `authfd`, `match`, `digest`, `log`), optional PKCS#11/FIDO (`ssh-pkcs11.h`, `sk-api.h`), OS primitives (`poll/ppoll`, AF_UNIX, signals, `getpeereid`, `rlimit`, `unveil/pledge`).
- **Integration role:** Central broker between `ssh`/`ssh-add`/`ssh-keygen` and private keys; enforces per-request policy (confirm, lifetime, destination binding, provider allowlist) and implements agent protocol extensions (`query`, `session-bind@openssh.com`).
- **Risks:** Large stateful parser/dispatcher surface; subtle forwarding/session-bind logic; provider loading policy depends on canonical path + pattern list; lock KDF rounds are minimal with throttling instead of strong-at-rest protection; many failure paths rely on strict format checks.
- **Study notes:** Trace hot paths `process_message()` → request handlers; focus on `process_sign_request2()`, `identity_permitted()`, constraint parsing, and main loop (`prepare_poll`/`after_poll`) for correctness/security review.

### `sources/base-system/openssh-portable/ssh-ecdsa-sk.c`
- **Purpose:** Security-key-backed ECDSA key implementation glue plus signature verification logic (including WebAuthn-formatted signatures).
- **Important symbols/config:** `webauthn_check_prepare_hash()`, `ssh_ecdsa_sk_verify()`, SK-aware serializers/deserializers, impl registrations for plain/cert and WebAuthn sig-only variants.
- **Dependencies:** OpenSSL ECC/EVP/ECDSA, `sshbuf`, digest helpers, and reused base ECDSA ops via `extern sshkey_ecdsa_funcs`.
- **Integration role:** Extends sshkey framework to verify FIDO ECDSA signatures in OpenSSH formats and bind them to SSH application semantics (`sk_application`, flags, counter, extensions).
- **Risks:** WebAuthn parsing is intentionally strict and format-dependent; extension/cross-origin handling is limited; malformed wrappers cause hard reject (good for safety, but brittle for compatibility changes).
- **Study notes:** Compare reconstructed signed payload fields with agent-side websafe checks to understand end-to-end FIDO signing policy.

### `sources/base-system/openssh-portable/ssh-ecdsa.c`
- **Purpose:** Base ECDSA sshkey implementation: keygen, serialization, sign/verify, public copy, and curve-group normalization.
- **Important symbols/config:** `sshkey_ecdsa_fixup_group()`, `ssh_ecdsa_generate()`, `ssh_ecdsa_sign()/verify()`, `ssh_ecdsa_encode_store_sig()`, impls for nistp256/384/(optional 521) and cert variants.
- **Dependencies:** OpenSSL EVP/EC/ECDSA and OpenSSH buffer/error APIs.
- **Integration role:** Canonical ECDSA backend for OpenSSH key handling; its function table is reused by `ssh-ecdsa-sk.c`.
- **Risks:** OpenSSL object/curve handling complexity; group fixup path exists for explicit-parameter keys and could be a compatibility edge case if unknown groups appear.
- **Study notes:** Review NID↔curve↔hash mapping and DER↔SSH signature conversions; these are frequent interop failure points.

### `sources/base-system/openssh-portable/ssh-ed25519-sk.c`
- **Purpose:** Security-key-backed Ed25519 implementation focused on verify path plus SK metadata serialization/deserialization.
- **Important symbols/config:** `ssh_ed25519_sk_verify()`, SK wrappers over `sshkey_ed25519_funcs`, impl registrations for SK and SK-cert.
- **Dependencies:** `crypto_api` Ed25519 routines, `sshbuf`, digest, base Ed25519 funcs via `extern sshkey_ed25519_funcs`.
- **Integration role:** Enables OpenSSH to validate FIDO Ed25519 signatures that include `sk_application` hash, flags, and signature counter.
- **Risks:** Verification relies on signed-message reconstruction + `crypto_sign_ed25519_open`; code notes `XXX compare` comments (message equality not explicitly compared after open).
- **Study notes:** Contrast this verify format with ECDSA-SK/WebAuthn path; Ed25519-SK here uses OpenSSH-specific framing without WebAuthn wrapper parsing.

### `sources/base-system/openssh-portable/ssh-ed25519.c`
- **Purpose:** Core Ed25519 sshkey implementation: generate, serialize/deserialize, sign, verify, cleanup.
- **Important symbols/config:** `ssh_ed25519_generate()`, `ssh_ed25519_sign()/verify()`, `ssh_ed25519_encode_store_sig()`, impls for key and cert.
- **Dependencies:** `crypto_api` Ed25519 primitives and OpenSSH buffer/log/error helpers.
- **Integration role:** Standard Ed25519 backend used directly and as reusable base by `ssh-ed25519-sk.c`.
- **Risks:** Memory/length edge cases are guarded, but verify path also carries `XXX compare` note (acceptance based on crypto open + length check).
- **Study notes:** Pay attention to zeroization (`freezero`) and bounds checks (`INT_MAX`, `SIZE_MAX`) for secure coding patterns reused elsewhere.

### `sources/base-system/openssh-portable/ssh-gss.h`
- **Purpose:** GSSAPI interface header for SSH auth/key-exchange integration.
- **Important symbols/config:** GSS userauth message constants (`60/61/63/64/65/66`), structs (`ssh_gssapi_client`, `ssh_gssapi_mech`, `Gssctxt`), `supported_mechs[]`, client/server function prototypes.
- **Dependencies:** Conditional include matrix across `gssapi.h`, Kerberos, Heimdal/MIT variations; compatibility macro for `GSS_C_NT_HOSTBASED_SERVICE`.
- **Integration role:** Shared contract between OpenSSH GSS client/server implementation files; defines mechanism abstraction hooks (`dochild`, `userok`, `localname`, `storecreds`).
- **Risks:** Portability sensitivity across GSS/KRB implementations and compile-time feature macros; mismatched headers can alter behavior/availability.
- **Study notes:** Map prototypes to implementation units and distinguish client-only vs server-only entry points during code tracing.

### `sources/base-system/openssh-portable/ssh-keygen.1`
- **Purpose:** Comprehensive manpage for `ssh-keygen` key lifecycle, certs, KRL, moduli generation, and `-Y` signing/verification workflows.
- **Important options/config:** Default key type (`ed25519`), `-a` KDF rounds (default 16), `-t` includes `*-sk` types, `-Y sign/verify` namespaces, FIDO `-O` options (`application`, `resident`, `verify-required`, `no-touch-required`), KRL controls (`-k/-u/-Q`).
- **Dependencies/interfaces:** Tight integration docs for `ssh-agent`, PKCS#11 (`-D`), allowed signers format, revocation files, and `ssh_config` pattern syntax.
- **Integration role:** User-facing specification for multiple toolchain subsystems (key format conversions, CA cert issuance, offline signing, DNS SSHFP, DH moduli workflows).
- **Risks/caveats documented:** Lost passphrases are unrecoverable; legacy PEM compatibility tradeoffs; resident/no-touch/verify-required FIDO choices alter threat model; certificate validity parsing can be error-prone.
- **Study notes:** Use as authoritative behavior map for CLI defaults and option semantics before auditing corresponding `ssh-keygen` code paths.

