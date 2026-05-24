# Research: sources/security/gnutls/lib/system_override.c

Source group: `group-026631-6db153b11eb7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/gnutls/lib/sslv2_compat.h`
- **Purpose**: Declares `_gnutls_read_client_hello_v2()`, an internal parser entrypoint for SSLv2-compatible ClientHello handling.
- **Important symbols/config**: Single prototype; guarded by `GNUTLS_LIB_SSLV2_COMPAT_H`.
- **Dependencies/integration**: Consumed by handshake path that still accepts SSLv2-format hello for interoperability.
- **Risks**: Legacy format parsing is historically attack-prone; strict bounds and version gating are critical.
- **Study notes**: Follow call sites of `_gnutls_read_client_hello_v2` to confirm modern TLS-only paths do not accidentally depend on legacy fallback.

## FILE: `sources/security/gnutls/lib/state.c`
- **Purpose**: Core session-state implementation: init/deinit, negotiated-parameter getters, handshake state resets, transport/session callbacks, cert-type support checks, channel binding export, record state export/import, and many utility setters.
- **Important symbols/config**:
  - Global `_gnutls_disable_tls13` (set by supplemental-data registration) toggles TLS 1.3 off for new sessions.
  - Session lifecycle: `gnutls_init()`, `gnutls_deinit()`, `_gnutls_handshake_internal_state_clear()`.
  - Negotiation introspection APIs: `gnutls_cipher_get`, `gnutls_kx_get`, `gnutls_prf_hash_get`, `gnutls_session_get_flags`, etc.
  - Cert-type capability checks: `_gnutls_session_is_cert_type_supported()` + `_gnutls_has_cert_credentials()`.
  - Security-sensitive exports: `gnutls_record_get_state`, `gnutls_record_set_state`, `gnutls_session_channel_binding`.
- **Dependencies**: Deeply coupled to epochs/record layer, auth modules (`cert/anon/psk`), key exchange/group selection, priority config, DTLS, TLS 1.3 ticket handling, buffer/memory helpers, mutexes/locks.
- **Integration role**: Central glue between public API and internal handshake/record/auth state machines.
- **Risks**:
  - Very high blast radius; regressions can break handshake correctness, cleanup safety, or protocol security invariants.
  - Multiple conditional behaviors across TLS1.2/1.3/DTLS/PSK increase edge-case complexity.
  - Key material zeroization and memory mark-defined/undefined logic must stay correct.
- **Study notes**: Map lifecycle transitions (`init -> handshake -> post-handshake -> clear/deinit`) and audit every path that mutates `session->internals.flags` / `hsk_flags`.

## FILE: `sources/security/gnutls/lib/state.h`
- **Purpose**: Internal state API declarations and key inline helpers around group/cert-type/version/default-record behavior.
- **Important symbols/config**:
  - `get_group()`, `_gnutls_session_group_set()`, `set_default_version()`.
  - `DEFAULT_CERT_TYPE` fixed to `GNUTLS_CRT_X509`.
  - `_gnutls_PRF()` inline wrapper over `_gnutls_prf_raw`.
- **Dependencies**: `gnutls_int.h`, `auth.h`, priorities/security params.
- **Integration role**: Contract surface for many state.c consumers.
- **Risks**: Inline helpers bypass central validation; callers must ensure session fields are initialized.
- **Study notes**: Verify all callers of `_gnutls_dh_get_min_prime_bits()` handle priority-level assumptions.

## FILE: `sources/security/gnutls/lib/stek.c`
- **Purpose**: Implements session ticket encryption key (STEK) rotation and lookup logic.
- **Important symbols/config**:
  - Key partition offsets: `NAME_POS`, `KEY_POS`, `MAC_SECRET_POS`.
  - TOTP-like rotation using `SHA3-512` over `(time-step || initial_stek)`.
  - Public internal APIs: `_gnutls_get_session_ticket_encryption_key`, `_gnutls_get_session_ticket_decryption_key`, `_gnutls_initialize_session_ticket_key_rotation`.
- **Dependencies**: Session time function (`gnutls_time`), hash primitives, memory marking APIs, ticket constants/sizes.
- **Integration role**: Used by server-side ticket issuance/resumption validation.
- **Risks**:
  - Rotation-window assumptions (current + previous only) affect ticket acceptance during skew/restart.
  - Memory handling around previous/current key buffers must avoid exposing stale key bytes.
- **Study notes**: Check how `expire_time * STEK_ROTATION_PERIOD_PRODUCT` aligns with ticket lifetime policy.

## FILE: `sources/security/gnutls/lib/stek.h`
- **Purpose**: Header for STEK rotation/getter APIs.
- **Important symbols/config**: Function declarations for encryption/decryption key extraction, callback registration, initialization.
- **Dependencies/integration**: Included by ticket/session modules.
- **Risks**: API returns pointers into internal key buffers; consumers must treat as read-only and short-lived.
- **Study notes**: Trace all callers for assumptions about key mutability/ownership.

## FILE: `sources/security/gnutls/lib/str-iconv.c`
- **Purpose**: UCS-2 <-> UTF-8 conversion helpers with endian handling and normalization.
- **Important symbols/config**:
  - `change_u16_endianness()` controls BE/LE conversion by platform endianness.
  - `_gnutls_ucs2_to_utf8()`, `_gnutls_utf8_to_ucs2()`.
- **Dependencies**: GNU libunistring (`u16_to_u8`, `u8_to_u16`, `u16_normalize`), GnuTLS allocators.
- **Integration role**: Platform/string interop path (notably Windows/certificate/system APIs).
- **Risks**:
  - Subtle bug risk around normalized buffer use (code normalizes into `nrm_dst` but endianness conversion references `tmp_dst`).
  - Encoding conversion failures map mostly to memory errors; may hide semantic conversion issues.
- **Study notes**: Add focused tests for surrogate pairs, normalization effects, and BE/LE round-trips.

## FILE: `sources/security/gnutls/lib/str-idna.c`
- **Purpose**: IDNA domain/email mapping and reverse-mapping helpers.
- **Important symbols/config**:
  - `gnutls_idna_map()` / `gnutls_idna_reverse_map()` with libidn2 flags (`NONTRANSITIONAL`, fallback transitional unless `GNUTLS_IDNA_FORCE_2008`).
  - Email helpers `_gnutls_idna_email_map` and reverse variant split at `'@'`.
  - Fallback build path (`!HAVE_LIBIDN2`) returns unimplemented for non-ASCII.
- **Dependencies**: libidn2 (optional), `str.h` helpers, allocator compatibility handling (`idn2_free` vs `gnutls_free`).
- **Integration role**: Used where hostnames/email identities must be canonicalized.
- **Risks**:
  - Different compile-time IDNA capabilities change behavior across builds.
  - Non-printable local-part validation is minimal; domain conversion failures can downgrade compatibility.
- **Study notes**: Validate behavior matrix for ASCII, Unicode labels, and forced IDNA2008 flag.

## FILE: `sources/security/gnutls/lib/str-unicode.c`
- **Purpose**: UTF-8 password normalization per RFC7613 / RFC7564-style constraints.
- **Important symbols/config**:
  - `check_for_valid_freeformclass()` enforces allowed categories, rejects ignorable/not-a-character/join controls/disallowed exceptions, normalizes spaces.
  - `gnutls_utf8_password_normalize()` with `GNUTLS_UTF8_IGNORE_ERRS` fallback.
- **Dependencies**: libunistring (`u8_to_u32`, `u32_normalize`, Unicode property APIs), GnuTLS error mapping.
- **Integration role**: Password processing path for TPM/PKCS#11 and similar secret inputs.
- **Risks**:
  - Policy strictness can reject user-entered legacy passwords unexpectedly.
  - `IGNORE_ERRS` mode may reduce safety by accepting problematic strings as raw bytes.
- **Study notes**: Review exact RFC conformance gaps (contextual rules intentionally not implemented, characters rejected instead).

## FILE: `sources/security/gnutls/lib/str.c`
- **Purpose**: Core string/buffer utility implementation: dynamic buffers, prefixed encoding/decoding, hex/base64 helpers, hostname matching.
- **Important symbols/config**:
  - Buffer model: `allocd` vs `data` pointer, reclaim/no-reclaim resize strategies switchable via `_gnutls_buffer_set_reclaiming`.
  - Prefix helpers for 8/16/24/32-bit lengths.
  - `_gnutls_hostname_compare()` wildcard + ASCII logic.
- **Dependencies**: `intprops` overflow checks, Nettle base64, hex helpers, ctype wrappers.
- **Integration role**: Widely reused by handshake parsing/serialization and diagnostics.
- **Risks**:
  - Pointer-offset buffer design is efficient but easy to misuse (aliasing, stale pointers after resize/pop).
  - Hostname wildcard behavior is intentionally limited; correctness/security depends on exact RFC alignment.
- **Study notes**: Prioritize fuzzing around prefix pops/appends and mixed escape/unescape operations.

## FILE: `sources/security/gnutls/lib/str.h`
- **Purpose**: Public-internal declarations/macros for string/buffer and normalization utilities.
- **Important symbols/config**:
  - `gnutls_buffer_st` layout and helper macros (`BUFFER_APPEND_*`, `BUFFER_POP_*`).
  - Inline validators `_gnutls_str_is_print`, `_gnutls_dnsname_is_valid`.
  - Localization macros `_()`/`N_()` based on `HAVE_DCGETTEXT`.
- **Dependencies**: `config.h`, `datum.h`, `num.h`, attribute macros.
- **Integration role**: Shared utility contract for many lib modules.
- **Risks**: Macro-based error-flow patterns can hide control flow and complicate static analysis.
- **Study notes**: Track where BUFFER macros are used inside `goto error` paths to ensure cleanup consistency.

## FILE: `sources/security/gnutls/lib/str_array.h`
- **Purpose**: Lightweight linked-list string set with append/match and IDNA-aware append helper.
- **Important symbols/config**:
  - `gnutls_str_array_t` nodes inline-store string payload after struct.
  - `_gnutls_str_array_append_idna()` normalizes hostnames via `gnutls_idna_map`.
- **Dependencies**: `str.h`/IDNA and allocators.
- **Integration role**: Internal collections for name lists (e.g., hostnames/SAN matching contexts).
- **Risks**: O(n) append and lookup; potential performance issue for large sets.
- **Study notes**: Ensure callers cap list size or pre-deduplicate for large hostname collections.

## FILE: `sources/security/gnutls/lib/supplemental.c`
- **Purpose**: RFC4680 supplemental handshake data registration, generation, and parsing.
- **Important symbols/config**:
  - Global registry `suppfunc[]` + session-local `rsup[]`.
  - `_gnutls_gen_supplemental()` and `_gnutls_parse_supplemental()` implement wire framing.
  - `gnutls_supplemental_register()` globally disables TLS 1.3 (`_gnutls_disable_tls13=1`); session variant sets `INT_FLAG_NO_TLS13`.
- **Dependencies**: Buffer utils, length/decrement macros, session internals.
- **Integration role**: Optional extension mechanism attached to handshake engine.
- **Risks**:
  - Not thread-safe global registration.
  - Any malformed parser behavior can affect handshake safety.
  - TLS 1.3 disablement side-effect is global and easy to miss.
- **Study notes**: Audit all supplemental handlers for strict length checks and negative-return semantics.

## FILE: `sources/security/gnutls/lib/supplemental.h`
- **Purpose**: Declarations for supplemental parse/gen/deinit functions.
- **Dependencies/integration**: Included by handshake components.
- **Risks**: Minimal; risk is mostly in implementation/caller ordering.
- **Study notes**: Confirm deinit ordering during global teardown.

## FILE: `sources/security/gnutls/lib/system-keys.h`
- **Purpose**: Declares system key/cert URL import hooks and init/deinit API.
- **Important symbols/config**: `_gnutls_system_url_is_supported(x)` is platform macro (`1` on Windows, else `0`).
- **Dependencies**: Platform-specific system key backends.
- **Integration role**: Connected to URL dispatch (`system:` scheme).
- **Risks**: Platform divergence may surprise users expecting `system:` everywhere.
- **Study notes**: Review actual implementations for URL parsing and trust semantics.

## FILE: `sources/security/gnutls/lib/system.c`
- **Purpose**: Initializes system-level wrappers (time/gettime, Windows crypto DLL symbol hookup).
- **Important symbols/config**:
  - Globals `gnutls_time`, `gnutls_gettime`.
  - `gnutls_system_global_init/deinit`.
  - Fallback `_gnutls_gettime` uses `clock_gettime` or `gettimeofday`.
- **Dependencies**: OS timing APIs; conditional Windows `Crypt32.dll` loading when needed.
- **Integration role**: Foundation for time-based features (timeouts, key rotation, session handling).
- **Risks**: Global function pointer overrides are process-wide and can impact determinism/thread expectations.
- **Study notes**: Check where applications override gettime and whether monotonic-clock assumptions exist elsewhere.

## FILE: `sources/security/gnutls/lib/system.h`
- **Purpose**: System abstraction declarations for transport I/O wrappers, locks, sleep, timing, and encoding helpers.
- **Important symbols/config**:
  - Transport wrappers: `system_write[v]`, `system_read`, timeout helpers.
  - Lock model macros (`HAVE_WIN32_LOCKS` / `HAVE_PTHREAD_LOCKS` / none).
  - `millisleep()` cross-platform implementation.
- **Dependencies**: OS headers, `pathbuf.h`, Windows special handling for old MinGW CRL enum.
- **Integration role**: Shared backend abstraction used by session defaults and transport override logic.
- **Risks**: Cross-platform behavioral differences (sleep granularity, writev availability).
- **Study notes**: Verify build-time lock macro combinations against actual threading model.

## FILE: `sources/security/gnutls/lib/system_override.c`
- **Purpose**: Per-session transport callback override API (push/pull/timeout/errno, vector write).
- **Important symbols/config**:
  - Setters: `gnutls_transport_set_pull_function`, `..._push_function`, `..._vec_push_function`, `..._errno_function`, `..._pull_timeout_function`, `gnutls_transport_set_errno`.
- **Dependencies**: Session internals; default system transport functions configured in `state.c`.
- **Integration role**: Main customization seam for non-socket or special I/O environments.
- **Risks**:
  - Misconfigured callback sets can break timeout semantics (notably TLS1.3/DTLS).
  - Session-specific errno usage is not thread-safe for concurrent read/write.
- **Study notes**: Verify all user docs align with requirement to set timeout callback with custom pull callback.

## FILE: `sources/security/gnutls/lib/tls-sig.c`
- **Purpose**: TLS<=1.2 (plus SSL3 legacy path) handshake signature generation/verification and cert-verify handling.
- **Important symbols/config**:
  - Key-usage gate: `_gnutls_check_key_usage_for_sig`.
  - Sign/verify helpers split by protocol epoch: TLS1.2 (`*_12`), TLS1.0/1.1 (`*_10`), optional SSL3.
  - Entry points: `_gnutls_handshake_sign_data`, `_gnutls_handshake_verify_data`, `_gnutls_handshake_sign_crt_vrfy`, `_gnutls_handshake_verify_crt_vrfy`.
  - Audit context integration logs signature algorithm IDs.
- **Dependencies**: Algorithm tables, pubkey/privkey APIs, handshake transcript buffers, version/capability checks.
- **Integration role**: Critical crypto correctness path in non-TLS1.3 handshakes.
- **Risks**:
  - Legacy compatibility branches (MD5+SHA1, SSL3) are sensitive and security-critical.
  - Signature algorithm and cert-key compatibility enforcement must stay strict.
- **Study notes**: Focus review on transitions between unknown/explicit sign algo and any path permitting SHA1 with compatibility flags.

## FILE: `sources/security/gnutls/lib/tls-sig.h`
- **Purpose**: Header for TLS signature helpers and `MAX_SIG_SIZE`.
- **Important symbols/config**: `MAX_SIG_SIZE (19 + MAX_HASH_SIZE)` assumption comments.
- **Dependencies/integration**: Used by handshake/auth modules.
- **Risks**: Fixed-size stack buffers depend on correctness of max-size assumptions.
- **Study notes**: Revisit if new algorithms/signature encodings are introduced.

## FILE: `sources/security/gnutls/lib/tls13-sig.c`
- **Purpose**: TLS 1.3-specific CertificateVerify signing/verification.
- **Important symbols/config**:
  - Prefix construction: 64 spaces + context + `0x00` + transcript hash.
  - Enforces `GNUTLS_SIGN_FLAG_TLS13_OK` and RSA-PSS fixed salt flags.
  - APIs: `_gnutls13_handshake_sign_data`, `_gnutls13_handshake_verify_data`.
- **Dependencies**: session PRF/hash selection, sign-entry metadata, pubkey/privkey APIs, audit.
- **Integration role**: TLS 1.3 authentication core path.
- **Risks**:
  - Any mismatch in transcript-hash length or context format breaks interop/security.
  - Strong dependency on correct `handshake_hash_buffer` lifecycle (`length` vs `prev_len`).
- **Study notes**: Compare against RFC 8446 CertificateVerify exact byte layout and state timing.

## FILE: `sources/security/gnutls/lib/tls13-sig.h`
- **Purpose**: Declarations for TLS1.3 sign/verify helpers.
- **Dependencies/integration**: Included by TLS1.3 handshake code.
- **Risks**: Minimal; API misuse risk in caller context selection.
- **Study notes**: Verify caller passes correct context string for client/server roles.

## FILE: `sources/security/gnutls/lib/tpm.c`
- **Purpose**: TPM (Trousers/TSS) integration for key import/export/generation/signing and key URL handling.
- **Important symbols/config**:
  - Dynamic loading of TSS symbols (`dlopen` + `_DLSYM`); global `tpm_dl`.
  - TPM URL scheme parser/encoder (`tpmkey:` with `file=` or `uuid=...;storage=`).
  - Key ops: `gnutls_privkey_import_tpm_*`, `gnutls_pubkey_import_tpm_*`, `gnutls_tpm_privkey_generate`, list/delete APIs.
  - Password handling passes through UTF-8 normalization.
- **Dependencies**: Optional `HAVE_TROUSERS`; extensive TSS APIs; PIN callbacks; random source; base64/ASN.1 helpers.
- **Integration role**: Optional hardware-backed key path for legacy TPM 1.2 stacks.
- **Risks**:
  - Large, complex, and legacy code path with many error branches and external ABI dependencies.
  - Runtime symbol loading failures degrade feature availability at runtime.
  - Password/callback flows are intricate; authentication retry logic could be brittle.
- **Study notes**: If maintained, prioritize targeted integration tests for URL decode/encode, password failure retries, and key generation/import round-trips.

## FILE: `sources/security/gnutls/lib/urls.c`
- **Purpose**: URL-scheme capability checks and custom URL registration/dispatch.
- **Important symbols/config**:
  - Built-in schemes: `pkcs11:`, `tpmkey:`, `system:`.
  - Custom registry: `_gnutls_custom_urls[MAX_CUSTOM_URLS]` (max 8).
  - APIs: `gnutls_url_is_supported`, `gnutls_register_custom_url`, `_gnutls_get_raw_issuer`.
- **Dependencies**: PKCS#11, TPM, system-key backends, case-insensitive compare utilities.
- **Integration role**: Front door for `*_import_url` workflows and issuer retrieval from URL-backed stores.
- **Risks**:
  - Registration not thread-safe and bounded-capacity.
  - Overriding builtins (allowed since 3.5.0) can unexpectedly alter system behavior.
- **Study notes**: Validate conflict-handling and ordering when custom URL names overlap builtins.

## FILE: `sources/security/gnutls/lib/urls.h`
- **Purpose**: URL scheme constants and internal URL helper declarations.
- **Important symbols/config**: `PKCS11_URL`, `SYSTEM_URL`, `TPMKEY_URL` and corresponding `_SIZE` macros.
- **Dependencies/integration**: Shared by URL dispatch/import code.
- **Risks**: Low; mainly consistency risk if constants diverge from parser expectations.
- **Study notes**: Keep scheme constants synchronized with user-facing docs and parser logic.

