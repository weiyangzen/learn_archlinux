# Research: sources/base-system/openssh-portable/kexsntrup761x25519.c

Source group: `group-004260-adec2eb37f25`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/openssh-portable/hostfile.c`
- Purpose: Implements known_hosts parsing, matching, loading, writing, replacement, and host hash handling.
- Important symbols/config: `host_hash()`, `extract_salt()`, `hostkeys_foreach[_file]()`, `hostfile_replace_entries()`, `HKF_*` option/match flags, markers `@cert-authority`/`@revoked`, hash format `|1|salt|hmac`.
- Dependencies: `sshkey`, `sshbuf`, `digest`/`hmac`, `match`, `misc`, `log`, file/errno APIs.
- Integration role: Core backend for host key trust decisions and `known_hosts` maintenance used by client verification/update flows.
- Risks/study notes: Hashed hostnames use HMAC-SHA1 (explicit in-file weakness comment); parsing accepts and preserves invalid lines in some paths; replacement logic uses temp+backup+rename and must be reviewed for edge cases (permissions, link/rename failures, concurrent edits).

### `sources/base-system/openssh-portable/hostfile.h`
- Purpose: Public interface/types for hostfile and known_hosts operations.
- Important symbols/config: `HostStatus`, `HostkeyMarker`, `struct hostkey_entry`, `struct hostkeys`, `HASH_MAGIC`, `HKF_WANT_*`, `HKF_STATUS_*`, `HKF_MATCH_*`.
- Dependencies: `sshkey` types and stdio (`FILE *`) through function signatures.
- Integration role: Contract layer used by host key checking, lookup, and file iteration callbacks.
- Risks/study notes: Comment says `key` in callback is parsed when match option set, but implementation behavior is controlled by `HKF_WANT_PARSE_KEY`; treat header comments as descriptive, code as authoritative.

### `sources/base-system/openssh-portable/includes.h`
- Purpose: Central portability include hub for system headers, feature guards, and project compatibility headers.
- Important symbols/config: `config.h`, `_GNU_SOURCE`, many `HAVE_*` gates, `WITH_OPENSSL`, platform shims (`openbsd-compat`), `entropy.h`.
- Dependencies: Autoconf-style feature macros and platform-specific libc/kernel header availability.
- Integration role: Included by most compilation units to normalize build environment across Unix variants.
- Risks/study notes: Header ordering and macro gates are security-critical for ABI/prototype correctness; changes can create subtle build/runtime regressions on less common targets.

### `sources/base-system/openssh-portable/install-sh`
- Purpose: Portable shell installer script used by autotools-style builds to copy/install files and create directories.
- Important symbols/config: Options `-d/-m/-o/-g/-C/-s/-S/-t/-T`, env-overridable tools (`CPPROG`, `CHMODPROG`, etc.), umask handling, fallback mkdir logic.
- Dependencies: POSIX shell utilities (`cp`, `mv`, `mkdir`, `chmod`, `chown`, `cmp`, etc.) with compatibility fallbacks.
- Integration role: Build/install-time utility, not runtime SSH protocol logic.
- Risks/study notes: Complex race-aware directory creation and temp-file rename paths are historically portability-sensitive; behavior depends on external tool semantics.

### `sources/base-system/openssh-portable/kex-names.c`
- Purpose: Registry and utility logic for KEX algorithm names, metadata, validation, and list assembly.
- Important symbols/config: `struct kexalg`, `kexalgs[]`, `kex_name_valid()`, `kex_type_from_name()`, `kex_hash_from_name()`, `kex_assemble_names()`, PQ marker `KEX_IS_PQ`.
- Dependencies: `kex.h` constants, pattern/list helpers from `match`/`misc`, compile flags (`WITH_OPENSSL`, `USE_SNTRUP761X25519`, `USE_MLKEM768X25519`).
- Integration role: Feeds negotiation and config parsing in `kex.c` and config paths.
- Risks/study notes: List mutation supports `+/-/^` prefixes and pattern expansion; invalid/empty outcomes are explicit errors, so caller-side error handling is important.

### `sources/base-system/openssh-portable/kex.c`
- Purpose: Main SSHv2 key exchange state machine: proposal exchange, algorithm negotiation, NEWKEYS transitions, EXT_INFO, key derivation, banner exchange.
- Important symbols/config: `kex_proposal_populate_entries()`, `kex_send_kexinit()`, `kex_input_kexinit()`, `kex_choose_conf()`, `kex_derive_keys()`, `kex_exchange_identification()`, flags like `KEX_INITIAL`, `KEX_INIT_SENT`, strict-kex/ext-info flags.
- Dependencies: Packet/dispatch layers, `sshbuf`, crypto primitives (`digest`, cipher/mac), hostkey verification callbacks, compatibility layer.
- Integration role: Central transport-security coordinator used by both client and server during initial handshake and rekey.
- Risks/study notes: Strict KEX enforcement can disconnect on ordering violations; extension parsing has bounded limits (`ninfo < 1024`) but parser correctness is high impact; memory wiping of key material is handled but should be preserved in edits.

### `sources/base-system/openssh-portable/kex.h`
- Purpose: Public KEX constants, enums, state structs, and function prototypes.
- Important symbols/config: Algorithm name macros, `enum kex_exchange`, `struct kex`, `struct newkeys`, KEX flags, PQ markers, function pointer hooks for hostkey/signing/KEX methods.
- Dependencies: `mac.h`, `crypto_api.h`, optional OpenSSL types, compile-time feature gates.
- Integration role: Shared contract across all KEX implementation units.
- Risks/study notes: `struct kex` is dense and lifecycle-sensitive; adding fields or changing ownership rules can break many code paths.

### `sources/base-system/openssh-portable/kexc25519.c`
- Purpose: Curve25519 keypair/shared-secret operations plus SSH buffer encoding helpers.
- Important symbols/config: `kexc25519_keygen()`, `kexc25519_shared_key_ext()`, `kex_c25519_keypair()/enc()/dec()`.
- Dependencies: external `crypto_scalarmult_curve25519`, `sshbuf`, `ssherr`, `kex` state.
- Integration role: Implements `curve25519-sha256*` and hybrid KEM+X25519 components.
- Risks/study notes: Rejects all-zero shared secret (critical small-subgroup defense); shared secret buffer encoding differs by `raw` flag and must match caller expectations.

### `sources/base-system/openssh-portable/kexdh.c`
- Purpose: Finite-field DH key generation and shared-secret derivation for fixed groups.
- Important symbols/config: `kex_dh_keygen()`, `kex_dh_compute_key()`, `kex_dh_keypair()/enc()/dec()`, group selectors (grp1/14/16/18).
- Dependencies: OpenSSL `DH`/`BIGNUM`, internal `dh.*` helpers, `sshbuf`.
- Integration role: Backend for classic DH KEX methods in generic/client/server KEX flows.
- Risks/study notes: Compiled only with OpenSSL; uses legacy groups including SHA1-based variants (policy/config decides exposure).

### `sources/base-system/openssh-portable/kexecdh.c`
- Purpose: ECDH (NIST curves) KEX primitives and buffer translation.
- Important symbols/config: `kex_ecdh_keypair()/enc()/dec()`, internal `kex_ecdh_dec_key_group()`.
- Dependencies: OpenSSL ECC APIs, `sshkey_ec_validate_public()`, `sshbuf`.
- Integration role: Backend for `ecdh-sha2-nistp*` negotiation path.
- Risks/study notes: Public key validation is explicit and security-critical; non-ECC builds return `SSH_ERR_SIGN_ALG_UNSUPPORTED` stubs.

### `sources/base-system/openssh-portable/kexgen.c`
- Purpose: Generic message-level KEX driver for non-GEX methods (DH fixed groups, ECDH, X25519, hybrid KEMs).
- Important symbols/config: `kex_gen_client()`, `kex_gen_server()`, `input_kex_gen_init/reply`, `kex_gen_hash()`.
- Dependencies: `packet`, `dispatch`, `kex_*` backend functions, hostkey load/verify/sign hooks.
- Integration role: Bridges negotiated KEX type to concrete exchange, hash/signature verification, then `kex_derive_keys()` and NEWKEYS.
- Risks/study notes: One handler serves multiple KEX families; cleanup/zeroization paths are important and already explicit for client secrets.

### `sources/base-system/openssh-portable/kexgex.c`
- Purpose: Hash constructor for DH group-exchange transcript (`kexgex_hash`).
- Important symbols/config: Includes min/want/max bits and DH parameters/publics in transcript.
- Dependencies: OpenSSL-enabled build, `sshbuf`, digest layer.
- Integration role: Shared by GEX client/server reply verification and signing.
- Risks/study notes: Transcript field ordering must remain exact for protocol compatibility.

### `sources/base-system/openssh-portable/kexgexc.c`
- Purpose: Client-side DH-GEX state machine.
- Important symbols/config: `kexgex_client()`, `input_kex_dh_gex_group()`, `input_kex_dh_gex_reply()`, compatibility handling (`SSH_BUG_DHGEX_LARGE`, `SSH_OLD_DHGEX`).
- Dependencies: OpenSSL DH, dispatch/packet, hostkey verification, `kexgex_hash`.
- Integration role: Negotiates variable-size DH group and finalizes keys on client.
- Risks/study notes: Enforces server group-size bounds; compatibility downgrades may affect security posture on legacy peers.

### `sources/base-system/openssh-portable/kexgexs.c`
- Purpose: Server-side DH-GEX state machine.
- Important symbols/config: `kexgex_server()`, `input_kex_dh_gex_request()`, `input_kex_dh_gex_init()`, `mm_choose_dh()` broker.
- Dependencies: OpenSSL DH, monitor/privsep interface, signing hooks, packet/dispatch.
- Integration role: Chooses DH group, computes shared secret, signs transcript, sends GEX reply.
- Risks/study notes: Group selection delegated to privileged side; request bounds checking is critical against malformed/hostile clients.

### `sources/base-system/openssh-portable/kexmlkem768x25519.c`
- Purpose: Hybrid ML-KEM-768 + X25519 KEX implementation.
- Important symbols/config: `kex_kem_mlkem768x25519_keypair()/enc()/dec()`, libcrux APIs, shared secret = hash(KEM secret || X25519 shared).
- Dependencies: `USE_MLKEM768X25519`, `libcrux_mlkem768_sha3.h`, `ssh_digest_buffer`, X25519 helper functions.
- Integration role: PQ/hybrid KEX backend mapped by `kex-names.c` and invoked via generic KEX flow.
- Risks/study notes: Public key validation is explicit for ML-KEM; decapsulation/key material zeroization present and should not be weakened.

### `sources/base-system/openssh-portable/kexsntrup761x25519.c`
- Purpose: Hybrid sntrup761 + X25519 KEX implementation.
- Important symbols/config: `kex_kem_sntrup761x25519_keypair()/enc()/dec()`, shared secret composition/hash, `crypto_kem_sntrup761_*`.
- Dependencies: `USE_SNTRUP761X25519`, sntrup KEM functions, X25519 helper, digest layer.
- Integration role: Alternate PQ/hybrid backend in negotiated KEX set.
- Risks/study notes: Decapsulation failure (`decoded != 0`) maps to signature-invalid error; ensure callers treat this as handshake failure.

### `sources/base-system/openssh-portable/krl.c`
- Purpose: Full KRL (Key Revocation List) engine: build, serialize, parse, query, and dump revocation data.
- Important symbols/config: `struct ssh_krl`, revocation RB trees, `ssh_krl_revoke_*`, `ssh_krl_to_blob()/from_blob()`, `ssh_krl_check_key()`, section/subsection constants from `krl.h`.
- Dependencies: `sshbuf`, `sshkey`, `digest`, `bitmap`, RB/TAILQ containers, time/log utilities.
- Integration role: Used for revocation enforcement against keys/certs and CA-scoped certificate serial/key-id blocks.
- Risks/study notes: Parser is strict on section formats and trailing data; serial bitmap/range coalescing logic is complex and correctness-critical for false revoke/non-revoke outcomes.

### `sources/base-system/openssh-portable/krl.h`
- Purpose: KRL format constants and public API declarations.
- Important symbols/config: `KRL_MAGIC`, `KRL_FORMAT_VERSION`, section IDs (`CERTIFICATES`, `EXPLICIT_KEY`, fingerprint sections, extensions), management/check functions.
- Dependencies: `sshkey`/`sshbuf` types via forward declarations.
- Integration role: Stable interface for KRL generation/parsing/checking.
- Risks/study notes: Section IDs are protocol-format values; compatibility depends on not changing them.

### `sources/base-system/openssh-portable/log.c`
- Purpose: Logging backend for OpenSSH with stderr/syslog output, per-file forced verbosity patterns, custom handlers, and rate limiting.
- Important symbols/config: `log_init()`, `log_change_level()`, `set_log_handler()`, `sshlog*()` family, `log_verbose_add/reset()`, `log_ratelimit_init()/log_ratelimit()`.
- Dependencies: syslog APIs, `match_pattern_list`, `strnvis` escaping, global program name state.
- Integration role: Shared diagnostics infrastructure across daemon/client/lib code.
- Risks/study notes: `sshlogv()` forced-logging paths can bypass normal level suppression for matched tags; rate limiter is linear-decay/hysteresis based and may suppress bursts longer than expected.

### `sources/base-system/openssh-portable/log.h`
- Purpose: Logging API/types/macros exposed to the codebase.
- Important symbols/config: `SyslogFacility`, `LogLevel`, `struct log_ratelimit_ctx`, macro wrappers (`debug*`, `error*`, `fatal*`, `_f`, `_r`, `_fr` variants).
- Dependencies: `ssherr.h` for `ssh_err()` suffix mapping.
- Integration role: Standardized callsite interface that injects file/function/line metadata.
- Risks/study notes: Macro families encode behavior differences (plain vs function-prefixed vs ssh_err-suffixed); misuse can leak too much detail or obscure context in logs.

