# Research: sources/security/gnutls/lib/cert-cred-rawpk.c

Source group: `group-026622-09d2d350c47d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/gnutls/lib/Makefile.am`
- **Purpose**: Build definition for `libgnutls.la` (and optional `libgnutlsxx.la`) via Automake; central place wiring source sets, optional features, generated files, and link dependencies.
- **Important symbols/config**: `SUBDIRS`, `COBJECTS`, `HFILES`, `thirdparty_libadd`, `AM_CPPFLAGS`, feature gates (`ENABLE_PKCS11`, `ENABLE_MINITASN1`, `ENABLE_NETTLE`, `ENABLE_TPM2`, `ENABLE_FIPS140`, etc.), generated targets (`pkix_asn1_tab.c`, `gnutls_asn1_tab.c`, `priority_options.h`).
- **Dependencies**: Internal sub-libs (`x509`, `auth`, `ext`, `algorithms`, `extras`, `hpke`, optional `pkcs11`, `nettle`, `minitasn1`, `unistring`), external libs (`libtasn1`, `p11-kit`, `zlib/zstd/brotli`, `TSS2`, pthread/rt/dl, platform frameworks).
- **Integration role**: Determines feature surface and binary behavior at compile/link time (e.g., dlopen wrappers vs direct linking, symbol export policy, FIPS HMAC generation).
- **Risks**: Mis-set configure flags can silently change crypto/provider behavior; symbol export differences (`version-script` vs regex) can alter ABI exposure; feature-combo complexity is high.
- **Study notes**: This is the quickest map of what code paths exist in a given build and what external runtime deps are hard vs lazy-loaded.

### FILE: `sources/security/gnutls/lib/README`
- **Purpose**: High-level module map for `lib/` layout.
- **Important symbols/config**: Directory-role mapping (`ext`, `auth`, `accelerated`, `x509`, `openpgp`, `minitasn1`, backend dirs like `nettle`, `gcrypt`).
- **Dependencies**: Conceptual coupling between TLS protocol logic and backend/provider directories.
- **Integration role**: Orientation doc for where authentication, extensions, cert processing, and crypto backend implementations live.
- **Risks**: Likely stale vs current tree (e.g., newer modules like TLS 1.3/HPKE not listed).
- **Study notes**: Treat as historical index; verify against `Makefile.am` for actual active modules.

### FILE: `sources/security/gnutls/lib/abstract_int.h`
- **Purpose**: Internal abstraction layer for private/public key objects and signing/verification helpers.
- **Important symbols/config**: `struct gnutls_privkey_st`, `struct gnutls_pubkey_st`, extensible callback-based key backend (`ext.*_func`), PKCS#11 field under `#ifdef ENABLE_PKCS11`.
- **Dependencies**: `gnutls/abstract.h`, internal `gnutls_pk_params_st`, SPKI/sign entry types, PIN info.
- **Integration role**: Normalizes key operations across X.509, PKCS#11, and external callback keys for handshake/cert code.
- **Risks**: Backend callback contract mismatches can break signing/decrypt semantics; key-usage/algorithm compatibility checks are security-critical.
- **Study notes**: Follow `_gnutls_privkey_*`/`_gnutls_pubkey_*` functions into `privkey.c`, `pubkey.c`, and signature negotiation paths.

### FILE: `sources/security/gnutls/lib/alert.c`
- **Purpose**: TLS alert name mapping, alert send path, and error->alert translation.
- **Important symbols/config**: `sup_alerts[]`, `gnutls_alert_send`, `gnutls_error_to_alert`, `gnutls_alert_send_appropriate`, `session->internals.last_alert`.
- **Dependencies**: Record layer send (`_gnutls_send_int`), epoch lookup, optional callback path (`alert_read_func`), fatality helper (`gnutls_error_is_fatal`).
- **Integration role**: Converts internal failures into protocol-compliant peer-visible alert behavior.
- **Risks**: Incorrect mappings can leak semantics or violate interoperability; non-fatal/fatal handling influences connection teardown behavior.
- **Study notes**: Mapping table is a good audit point when adding new `GNUTLS_E_*` codes.

### FILE: `sources/security/gnutls/lib/algorithms.h`
- **Purpose**: Core algorithm taxonomy and lookup API declarations (versions, ciphers, MAC/digests, KX, signatures, groups/curves).
- **Important symbols/config**: Capability macros (`IS_EC`, `IS_KEM`, `IS_ML_DSA`), many inline safety helpers, `gnutls_sign_entry_st`, curve/group entry APIs, disable/mark-insecure knobs.
- **Dependencies**: `auth.h` types plus global enum families (`gnutls_*_algorithm_t`, protocol/group/sign structures).
- **Integration role**: Shared contract for negotiation, policy, and crypto dispatch across handshake/cert/record layers.
- **Risks**: Macro/inlined classification errors can alter negotiation security; mutable enable/disable state can create hard-to-debug policy interactions.
- **Study notes**: This header is the “control plane” for algorithm policy; pair with implementation tables in `algorithms/` sources.

### FILE: `sources/security/gnutls/lib/anon_cred.c`
- **Purpose**: Credential allocation/config for anonymous auth mode (compiled under `ENABLE_ANON`).
- **Important symbols/config**: `gnutls_anon_allocate_*_credentials`, `gnutls_anon_set_server_dh_params`, `gnutls_anon_set_*_params_function`.
- **Dependencies**: DH param helpers, anon auth structs, memory alloc/free wrappers.
- **Integration role**: Provides API plumbing for legacy anonymous DH suites.
- **Risks**: Deprecated DH-param APIs; anonymous auth has no peer identity guarantees and is easy to misuse.
- **Study notes**: Most functions are compatibility surface; modern setups should avoid anon cipher suites.

### FILE: `sources/security/gnutls/lib/asn1_tab.c`
- **Purpose**: Static libtasn1 node table for ASN.1 definitions used by GnuTLS.
- **Important symbols/config**: `const asn1_static_node gnutls_asn1_tab[]`.
- **Dependencies**: `libtasn1.h`; generated/maintained ASN.1 schema encoding.
- **Integration role**: Runtime ASN.1 parser schema backing key/cert related structures.
- **Risks**: Manual edits are error-prone; schema/table mismatch breaks parsing/encoding.
- **Study notes**: Usually generated artifact; preferred source of truth is `.asn` + generator.

### FILE: `sources/security/gnutls/lib/atfork.c`
- **Purpose**: Fork detection/handling support for process-safe state tracking.
- **Important symbols/config**: global `_gnutls_forkid`, `_gnutls_register_fork_handler`, fallback `getpid()`-based detection when no `__register_atfork`.
- **Dependencies**: platform feature macros (`HAVE___REGISTER_ATFORK`, `_WIN32`), libc/process APIs.
- **Integration role**: Helps detect child process context changes for internals needing fork awareness.
- **Risks**: Platform divergence; manual fallback semantics differ from true atfork hooks.
- **Study notes**: Check where `_gnutls_get_forkid` snapshots are consumed to understand impact.

### FILE: `sources/security/gnutls/lib/atfork.h`
- **Purpose**: Public internal header for fork ID API/macro behavior.
- **Important symbols/config**: `HAVE_ATFORK` aliasing, inline vs external `_gnutls_detect_fork`, `_gnutls_get_forkid`.
- **Dependencies**: `config.h`, `gnutls_int.h`.
- **Integration role**: Unifies fork detection callsite behavior across platforms.
- **Risks**: Build-time macro selection changes runtime semantics significantly.
- **Study notes**: Header documents the split between atfork-capable and pid-comparison fallback modes.

### FILE: `sources/security/gnutls/lib/atomic.h`
- **Purpose**: Atomic counter abstraction with C11 atomics or mutex-backed fallback.
- **Important symbols/config**: `gnutls_atomic_uint_t`, `DEF_ATOMIC_INT`, increment/decrement/init/deinit macros/inlines.
- **Dependencies**: `stdatomic.h` when available; otherwise `locks.h` mutex API.
- **Integration role**: Supplies thread-safe counters independent of compiler/platform atomic support.
- **Risks**: C11 path uses simple `(*x)++` style macro (default memory model) while fallback locks are heavier; behavioral/perf differences.
- **Study notes**: Useful to audit for memory-order assumptions in callsites.

### FILE: `sources/security/gnutls/lib/audit.c`
- **Purpose**: Crypto-auditing context stack implementation using CRAU with thread-local storage.
- **Important symbols/config**: `_Thread_local stack`, `gnutls_audit_push_context/pop/current`, `_gnutls_audit_*` vararg wrappers, `CRAU_CONTEXT_STACK_DEPTH 8`.
- **Dependencies**: `audit.h`, CRAU implementation via `#define CRAU_IMPLEMENTATION`.
- **Integration role**: Provides per-thread contextual audit metadata propagation across internal operations.
- **Risks**: Fixed stack depth may truncate/nest-fail under deep instrumentation; varargs APIs require strict caller discipline.
- **Study notes**: New in modern versions (`Since: 3.8.11` for public APIs); good entry point for observability features.

### FILE: `sources/security/gnutls/lib/audit.h`
- **Purpose**: Internal audit helper declarations/macros wrapping CRAU.
- **Important symbols/config**: `_gnutls_audit_push_context_with_data`, `_gnutls_audit_data`, convenience macros with `CRAU_AUTO_CONTEXT`.
- **Dependencies**: `crau/crau.h`.
- **Integration role**: Lightweight callsite API for attaching audit context/data without exposing CRAU details everywhere.
- **Risks**: Macro/function same-name pattern can confuse debugging; relies on varargs correctness.
- **Study notes**: Read with `audit.c` together; this header is minimal glue.

### FILE: `sources/security/gnutls/lib/auth.c`
- **Purpose**: Credential registration/query and auth-info lifecycle management per session.
- **Important symbols/config**: `gnutls_credentials_set/get/clear`, `_gnutls_get_cred`, `_gnutls_get_kx_cred`, `_gnutls_auth_info_init`, `_gnutls_free_auth_info`.
- **Dependencies**: Auth modules (`cert`, `psk`, `srp`, `anon`), algorithm mapping (`_gnutls_map_kx_get_cred`), session internals.
- **Integration role**: Central broker connecting negotiated auth/KX type to actual credential objects and per-handshake auth metadata.
- **Risks**: Linked-list ownership is pointer-based (no deep copy), so caller lifetime rules are strict; wrong auth-info type transitions can cause invalid-request failures.
- **Study notes**: TLS 1.3 enabling logic piggybacks on cert key-usage sanity in `gnutls_credentials_set`.

### FILE: `sources/security/gnutls/lib/auth.h`
- **Purpose**: Internal auth module interface and credential/auth-info access helpers.
- **Important symbols/config**: `mod_auth_st` function-pointer table for generate/process handshake auth messages; inline `_gnutls_get_auth_info`.
- **Dependencies**: `str.h` and core session types.
- **Integration role**: Contract used by KX/auth implementations to plug into handshake flow.
- **Risks**: Large callback surface; partial/incorrect module implementations can fail handshake state machine.
- **Study notes**: Use this to map where each auth method contributes handshake messages.

### FILE: `sources/security/gnutls/lib/auto-verify.c`
- **Purpose**: Session-level automatic certificate verification callback plumbing for clients.
- **Important symbols/config**: `auto_verify_cb`, `gnutls_session_set_verify_cert`, `gnutls_session_set_verify_cert2`, `gnutls_session_get_verify_cert_status`.
- **Dependencies**: Cert verification APIs (`gnutls_certificate_verify_peers*`), session internals fields (`vc_data`, `vc_elements`, `vc_status`).
- **Integration role**: Turns certificate verification into handshake-time fail-fast behavior with stored status retrieval.
- **Risks**: Caller-provided hostname/typed-data must outlive session; wrong flag ordering vs priority setup can misapply profile flags.
- **Study notes**: This is policy convenience over the lower-level verify callback mechanism.

### FILE: `sources/security/gnutls/lib/buffers.c`
- **Purpose**: Core record/handshake buffering, transport I/O adaptation, DTLS reassembly, and write-flush logic.
- **Important symbols/config**: `_gnutls_io_read_buffered`, `_gnutls_io_write_buffered`, `_gnutls_io_write_flush`, `_gnutls_handshake_io_recv_int`, `_gnutls_parse_record_buffered_msgs`, `MAX_QUEUE`, DTLS fragment merge paths.
- **Dependencies**: `mbuffers`, `record`, `dtls`, epoch/state/handshake helpers, transport callbacks (`pull/push/vec_push/timeout`), errno translation.
- **Integration role**: Critical middle layer between TLS state machine and nonblocking/partial OS I/O semantics.
- **Risks**: Very high complexity around DTLS fragmentation/replay ordering, timeout math, partial writes, and unexpected packet handling; subtle bugs here impact correctness and security.
- **Study notes**: Key file for handshake deadlocks/timeouts and packet reassembly issues; read with `buffers.h` + `mbuffers.c`.

### FILE: `sources/security/gnutls/lib/buffers.h`
- **Purpose**: Buffering subsystem API and inline helpers.
- **Important symbols/config**: `MBUFFER_FLUSH`, `NO_TIMEOUT_FUNC_SET`, record/handshake buffer init/clear helpers, recv/write function declarations.
- **Dependencies**: `mbuffers.h`, session internals layout.
- **Integration role**: Defines contract used by record and handshake layers for queued I/O and message assembly.
- **Risks**: Macro-based checks can hide assumptions (e.g., custom pull function must pair with timeout function).
- **Study notes**: Useful quick index for buffer lifecycle APIs used throughout `lib/`.

### FILE: `sources/security/gnutls/lib/cert-cred-rawpk.c`
- **Purpose**: Load/configure raw public key (RFC7250-style) + private key pairs into certificate credentials.
- **Important symbols/config**: `gnutls_certificate_set_rawpk_key_mem`, `gnutls_certificate_set_rawpk_key_file`, key/cert match check, IDNA name processing.
- **Dependencies**: key readers (`_gnutls_read_key_mem/file`), `gnutls_pcert_import_rawpk*`, URL support, file IO and zeroization helpers.
- **Integration role**: Extends cert credential API to non-X.509 raw key deployments (TOFU/pinned-key models).
- **Risks**: No built-in authenticity chain for raw keys; error paths intentionally leave credentials in undefined state after append+match stage.
- **Study notes**: Security model differs fundamentally from PKIX; callers must provide external trust mechanism.

### FILE: `sources/security/gnutls/lib/cert-cred-x509.c`
- **Purpose**: X.509 credential/trust/CRL loading APIs from memory, files, URLs, PKCS#11, and PKCS#12.
- **Important symbols/config**: `_gnutls_read_key_mem/file`, `_gnutls_get_x509_name`, `gnutls_certificate_set_x509_key_*`, trust setters (`*_trust_*`), CRL setters, PIN callback wiring.
- **Dependencies**: X.509 and trust-list subsystems, PKCS#11 URL import, `read_file`, string/IDNA utilities.
- **Integration role**: Main ingestion pipeline that converts external cert/key material into internal `pcert` + `privkey` structures for handshake selection/verification.
- **Risks**: Many ownership/error branches; several paths document undefined credential state on failure; URL/token flows depend on proper PIN callback behavior.
- **Study notes**: Primary API surface used by applications; great place to trace credential loading bugs.

### FILE: `sources/security/gnutls/lib/cert-cred.c`
- **Purpose**: Core certificate credential container management, keypair append/free, retrieval callbacks, and key-cert consistency checks.
- **Important symbols/config**: `_gnutls_certificate_credential_append_keypair`, `gnutls_certificate_set_key`, `gnutls_certificate_free_*`, callback setters (`retrieve_function{,2,3}`, verify callbacks), `_gnutls_check_key_cert_match`.
- **Dependencies**: auth/session/x509 subsystems, trust-list objects, privkey/pubkey sign/verify ops.
- **Integration role**: Internal backbone for credential storage and callback-based dynamic certificate provisioning during handshake.
- **Risks**: Ownership semantics differ by API path; mismatch between callback-returned object lifetimes and flags can leak/double-free; key-cert check behavior influences safety and compatibility.
- **Study notes**: Understand `CRED_RET_SUCCESS`/API v2 index behavior and undefined-state-on-failure caveat.

### FILE: `sources/security/gnutls/lib/cert-cred.h`
- **Purpose**: Internal declarations for cert credential helper functions/macros.
- **Important symbols/config**: append/read-key/get-name prototypes; `CRED_RET_SUCCESS` macro for API-v1/v2 return convention.
- **Dependencies**: `gnutls/abstract.h`, `str_array.h`.
- **Integration role**: Shared glue between `cert-cred*.c` files.
- **Risks**: Return-style macro centralizes API behavior; misuse can produce inconsistent indices/status.
- **Study notes**: Tiny but important for understanding why some setter APIs return index vs zero.

### FILE: `sources/security/gnutls/lib/cert-session.c`
- **Purpose**: Session-time certificate APIs: access local/peer certs, verification entrypoints, OCSP stapling checks, and certificate-related session options.
- **Important symbols/config**: `gnutls_certificate_get_peers/ours`, `gnutls_certificate_verify_peers{,2,3}`, `_gnutls_x509_cert_verify_peers`, OCSP helpers (`check_ocsp_response`, mandatory stapling check), verify flags/limits setters.
- **Dependencies**: auth info, trust list verification, OCSP APIs, typed verification data (`GNUTLS_DT_*`), session handshake flags.
- **Integration role**: Runtime validation and status reporting path tying credentials/trust material to active TLS sessions.
- **Risks**: Verification result is split between function return code and `status` bitmask; OCSP logic has nuanced soft-fail/hard-fail behavior and flag-dependent paths.
- **Study notes**: Critical for understanding how hostname/purpose checks and OCSP stapling influence final trust decisions.

### FILE: `sources/security/gnutls/lib/cipher-cbc.c`
- **Purpose**: CBC-mode MAC verification path hardened against timing side channels.
- **Important symbols/config**: `cbc_mac_verify`, `dummy_wait`, constant-time-ish padding checks, extra hash work to reduce oracle signal.
- **Dependencies**: record params/auth cipher context, MAC metadata (`_gnutls_mac_block_size`, tag length), protocol version handling (TLS/SSL3 distinctions).
- **Integration role**: Legacy TLS record decryption/authentication safety path when CBC suites are in use.
- **Risks**: Side-channel resistance is delicate; any change in padding/MAC timing behavior can reintroduce oracle vulnerabilities.
- **Study notes**: Security-sensitive legacy code; review alongside record decryption flow and EtM negotiation behavior.

