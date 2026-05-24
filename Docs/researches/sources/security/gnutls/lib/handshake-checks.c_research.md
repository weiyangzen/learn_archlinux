# Research: sources/security/gnutls/lib/handshake-checks.c

Source group: `group-026625-f1da76dd332c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/lib/dh.c`
- **Purpose:** DH parameter lifecycle and selection for TLS (import/export/generate/copy/deinit + session parameter selection).
- **Important symbols/config:** `set_dh_pk_params()`, `_gnutls_figure_dh_params()`, `gnutls_dh_params_import_raw{,2,3}()`, `gnutls_dh_params_import/export_pkcs3()`, `gnutls_dh_params_generate2()`, `session->key.proto.tls12.dh.params`, `HSK_USED_FFDHE`.
- **Dependencies:** MPI helpers (`_gnutls_mpi_*`), ASN.1/libtasn1, base64 PEM decoding, group priorities in `session->internals.priorities->groups`, FIPS mode check.
- **Integration role:** Bridges negotiated group/security level/callback-provided DH params into the active TLS1.2 key-exchange state; supports interoperability formats (PKCS#3/OpenSSL dhparam).
- **Risks:** Limited parameter validation here (mostly non-zero checks); ownership-sensitive code paths (copies/releases); FIPS path rejects missing `q` in `import_raw3`.
- **Study notes:** Parameter source priority is: negotiated FFDHE group -> sec_param-matched built-in group -> explicit `dh_params` -> callback.

### `sources/security/gnutls/lib/dh.h`
- **Purpose:** Internal DH API and fixed MODP group declarations.
- **Important symbols/config:** `_gnutls_figure_dh_params()`, `_gnutls_set_cred_dh_params()`, `_gnutls_dh_prime_match_fips_approved()`, `gnutls_modp_{2048..8192}_*`.
- **Dependencies:** Internal types (`bigint_t`, `gnutls_datum_t`, session/priority types).
- **Integration role:** Header contract for DH selection and FIPS-approved prime matching across lib.
- **Risks:** Static group constants must stay consistent with FIPS checks and group tables.
- **Study notes:** Exposes `q` and `key_bits` for each predefined MODP group, not just `p/g`.

### `sources/security/gnutls/lib/dtls-sw.c`
- **Purpose:** DTLS anti-replay sliding-window tracking per epoch.
- **Important symbols/config:** `_dtls_reset_window()`, `_dtls_record_check()`, `DTLS_EPOCH_SHIFT`, `DTLS_SEQ_NUM_MASK`, `dtls_sw_next`, `dtls_sw_bits`.
- **Dependencies:** `record_parameters_st` fields from core session state.
- **Integration role:** Called by record receive path to accept/reject reordered/replayed DTLS records.
- **Risks:** Returns generic negative sentinels (`-1/-2/-3`) rather than rich error codes; correctness depends on bit-window invariants.
- **Study notes:** Bitmap semantics are inverted (0=received, 1=missing), optimized around `N-1` always-known-received.

### `sources/security/gnutls/lib/dtls.c`
- **Purpose:** DTLS handshake retransmission, fragmentation, MTU/overhead calculation, cookie stateless anti-DoS helpers.
- **Important symbols/config:** `_dtls_transmit()`, `transmit_message()`, `_dtls_wait_and_retransmit()`, `gnutls_dtls_set/get_{mtu,data_mtu,timeout}()`, `gnutls_dtls_cookie_send/verify()`.
- **Dependencies:** IO/record buffering, handshake parsing, epoch refcounting, cipher/mac/version tables.
- **Integration role:** Core DTLS handshake transport behavior between handshake and record layers.
- **Risks:** Timer backoff macro uses modulo (`UPDATE_TIMER`) and can behave unexpectedly at boundary values; cookie verification uses direct `memcmp`; many paths depend on precise nonblocking state transitions.
- **Study notes:** Cookie path computes HMAC-SHA1 and sends 16-byte cookie MAC; last-flight logic avoids waiting for ACK and relies on later retransmit triggers.

### `sources/security/gnutls/lib/dtls.h`
- **Purpose:** DTLS internal API + retransmission/timeout helper macros and async-timer inlines.
- **Important symbols/config:** `MAX_DTLS_TIMEOUT`, `RETURN_DTLS_EAGAIN_OR_TIMEOUT`, `_dtls_is_async()`, `_dtls_async_timer_{init,check,delete}`.
- **Dependencies:** `gnutls_session_t`, time helpers, handshake/epoch cleanup functions.
- **Integration role:** Shared DTLS control surface used by record/handshake paths.
- **Risks:** Macro-heavy control flow can hide side effects and return paths.
- **Study notes:** Async mode criterion differs for server/client and resumed/non-resumed sessions.

### `sources/security/gnutls/lib/ecc.c`
- **Purpose:** Encode/decode ECC points in ANSI X9.62 uncompressed format.
- **Important symbols/config:** `_gnutls_ecc_ansi_x962_export()`, `_gnutls_ecc_ansi_x962_import()`, leading `0x04` point tag.
- **Dependencies:** Curve size lookup, MPI print/scan functions.
- **Integration role:** Utility used by ECC key-exchange/public-key serialization paths.
- **Risks:** Import only validates odd length + uncompressed marker; deeper on-curve validation is elsewhere.
- **Study notes:** Export zero-pads coordinates to fixed curve byte length.

### `sources/security/gnutls/lib/ecc.h`
- **Purpose:** Prototypes for ECC point import/export helpers.
- **Important symbols/config:** `_gnutls_ecc_ansi_x962_import/export`.
- **Dependencies:** Internal bigint and datum types.
- **Integration role:** Narrow utility header for ECC encoding helpers.
- **Risks:** None beyond caller misuse.
- **Study notes:** Minimal, stable helper interface.

### `sources/security/gnutls/lib/errors.c`
- **Purpose:** Error-code metadata, fatality checks, strerror/name mapping, logging backends, MPI debug logging.
- **Important symbols/config:** `error_entries[]`, `non_fatal_error_entries[]`, `gnutls_error_is_fatal()`, `gnutls_strerror()`, `gnutls_strerror_name()`, `_gnutls_log()`, `_gnutls_audit_log()`, `_gnutls_mpi_log()`.
- **Dependencies:** Global logging function pointers and log level.
- **Integration role:** Centralized error text/semantics and shared logging for the whole library.
- **Risks:** Table maintenance burden (must keep codes/messages synchronized); high log levels may expose sensitive material.
- **Study notes:** Unknown errors return localized `"(unknown error code)"`, not `NULL`.

### `sources/security/gnutls/lib/errors.h`
- **Purpose:** Assertion/logging macros, ASN.1-to-GnuTLS error translation, log API declarations.
- **Important symbols/config:** `gnutls_assert()`, `gnutls_assert_val()`, `_gnutls_asn2err()`, level macros (`_gnutls_debug_log`, `_gnutls_dtls_log`, etc.).
- **Dependencies:** libtasn1 error constants, global log state.
- **Integration role:** Ubiquitous diagnostics and error-path helpers across source tree.
- **Risks:** Macro expansion complexity; behavior differs with `C99_MACROS`/`DEBUG` build flags.
- **Study notes:** `gnutls_assert_val_fatal()` preserves `AGAIN/INTERRUPTED` without converting them to fatal-assert paths.

### `sources/security/gnutls/lib/extv.c`
- **Purpose:** Parse and build TLS extension vectors (generic and ClientHello-specific raw parse).
- **Important symbols/config:** `_gnutls_extv_parse()`, `gnutls_ext_raw_parse()`, `_gnutls_extv_append()`, `HANDSHAKE_SESSION_ID_POS`.
- **Dependencies:** Buffer utilities, length-check macros, callback-driven extension processing.
- **Integration role:** Shared extension framing logic used by handshake generation/parsing and hooks.
- **Risks:** Strict length accounting rejects any leftover bytes; combined flags are not treated as mutually exclusive (first matching branch wins).
- **Study notes:** Callback can request sending an explicitly empty extension via `GNUTLS_E_INT_RET_0`.

### `sources/security/gnutls/lib/extv.h`
- **Purpose:** Extension vector helper API + inline init/final append wrappers.
- **Important symbols/config:** `_gnutls_extv_append_init()`, `_gnutls_extv_append_final()`, `extv_append_func`.
- **Dependencies:** `gnutls_buffer_st` and error macros.
- **Integration role:** Common envelope management for extension blocks in hello messages.
- **Risks:** `is_hello` path strips zero-length extension blocks for compatibility; must match caller expectations.
- **Study notes:** Finalizer enforces 16-bit extension block size cap.

### `sources/security/gnutls/lib/file.c`
- **Purpose:** File existence check and file-to-datum loader.
- **Important symbols/config:** `_gnutls_file_exists()`, `gnutls_load_file()`.
- **Dependencies:** gnulib `read_file`, allocator compatibility (`malloc` vs `gnutls_malloc`).
- **Integration role:** Utility used by config/FIPS/integrity and other file-consuming subsystems.
- **Risks:** Explicitly not safe for sensitive files on partial-read failure scenarios.
- **Study notes:** If system `malloc` differs from GnuTLS allocator, data is copied into GnuTLS-managed memory.

### `sources/security/gnutls/lib/file.h`
- **Purpose:** Declaration for `_gnutls_file_exists()`.
- **Important symbols/config:** `_gnutls_file_exists`.
- **Dependencies:** None beyond libc FILE handling in implementation.
- **Integration role:** Tiny utility header.
- **Risks:** None substantial.
- **Study notes:** Returns `0` exists, `-1` missing/unopenable.

### `sources/security/gnutls/lib/fingerprint.c`
- **Purpose:** Public hash/fingerprint helper for arbitrary data blobs.
- **Important symbols/config:** `gnutls_fingerprint()`.
- **Dependencies:** Hash algorithm registry (`hash_to_entry`, `_gnutls_hash_get_algo_len`) and fast hash API.
- **Integration role:** Common API for certificate/raw data fingerprinting.
- **Risks:** Caller must provide buffer; returns `GNUTLS_E_SHORT_MEMORY_BUFFER` with needed size.
- **Study notes:** OpenPGP fingerprint semantics are explicitly out of scope.

### `sources/security/gnutls/lib/fips.c`
- **Purpose:** FIPS mode detection/control, self-tests, binary integrity checks, per-thread operation context handling.
- **Important symbols/config:** `_gnutls_fips_mode_enabled()`, `gnutls_fips140_mode_enabled/set_mode()`, `_gnutls_fips_perform_self_checks{1,2}()`, `check_binary_integrity()`, `gnutls_fips140_{context_init,push,pop,...}()`, `gnutls_fips140_run_self_tests()`.
- **Dependencies:** Env vars (`GNUTLS_FORCE_FIPS_MODE`, `GNUTLS_SKIP_FIPS_INTEGRITY_CHECKS`), `/proc/sys/crypto/fips_enabled`, `/etc/system-fips`, `dl_iterate_phdr`, INI parser, HMAC/hash APIs, global lib state.
- **Integration role:** Governs whether algorithms/operations are allowed, and whether library enters/keeps operational state.
- **Risks:** Global mode change without thread flag is documented non-thread-safe; integrity checks depend on SONAME/path discovery; context push/pop behavior is lightweight here and relies on broader operation tracking discipline.
- **Study notes:** Has distinct modes (`STRICT`, `SELFTESTS`, `LAX`, `LOG`, `DISABLED`) and “zombie/selftests” transition handling.

### `sources/security/gnutls/lib/fips.h`
- **Purpose:** FIPS internal state model, helpers, and algorithm-approval predicates/macros.
- **Important symbols/config:** `gnutls_lib_state_t`, `_gnutls_lib_state`, `HAVE_LIB_ERROR()`, `FAIL_IF_LIB_ERROR`, `FIPS_RULE(...)`, `is_{mac,cipher}_algo_{approved,allowed}_in_fips`.
- **Dependencies:** Mode query `_gnutls_fips_mode_enabled()`, audit/debug logging.
- **Integration role:** Inline policy gates used by crypto operations and initialization.
- **Risks:** Macro policy paths can be subtle (LOG/LAX behavior differs from STRICT).
- **Study notes:** GCM is treated as allowed but only in TLS-context policy commentary.

### `sources/security/gnutls/lib/fipshmac.c`
- **Purpose:** Helper executable to generate HMAC manifest entries for library integrity files.
- **Important symbols/config:** `FORMAT_VERSION`, `HMAC_ALGO` SHA-256, `get_hmac()`, `print_lib()`, `dl_iterate_phdr` callback.
- **Dependencies:** Runtime-loaded library path discovery + `gnutls_load_file`/`gnutls_hmac_fast`/hex encode.
- **Integration role:** Tooling companion for FIPS integrity workflow (`.hmac` files read by `fips.c`).
- **Risks:** Platform dependence on `dl_iterate_phdr`; path canonicalization failures.
- **Study notes:** Emits INI-like output with `[global] format-version` and per-library sections.

### `sources/security/gnutls/lib/global.c`
- **Purpose:** Library-wide init/deinit lifecycle, constructor/destructor hooks, global logging/time config, feature/system/FIPS bring-up.
- **Important symbols/config:** `gnutls_global_init/deinit()`, `_gnutls_global_init()`, global mutex/refcount/cache, `lib_init/lib_deinit` constructors, `_gnutls_library_config[]`.
- **Dependencies:** Crypto backend init, ASN.1 trees, RNG, extension registry, system priorities, accel backends, optional PKCS#11/FIPS paths.
- **Integration role:** Entry point that establishes all shared state and transitions lib state to `OPERATIONAL`.
- **Risks:** First init failure is cached for subsequent calls; environment flags alter implicit init behavior; deinit paths depend on init success.
- **Study notes:** Implicit init/deinit can be disabled with `GNUTLS_NO_IMPLICIT_INIT=1`.

### `sources/security/gnutls/lib/global.h`
- **Purpose:** Global symbols/accessors for ASN.1 roots, logging globals, and selected init helpers.
- **Important symbols/config:** `_gnutls_get_gnutls_asn()`, `_gnutls_get_pkix()`, `_gnutls_log_func`, `_gnutls_log_level`.
- **Dependencies:** libtasn1 node types, public gnutls base types.
- **Integration role:** Shared declarations consumed across many compilation units.
- **Risks:** Exposed mutable globals require disciplined use.
- **Study notes:** ASN.1 getters intentionally cast away const due to libtasn1 API signatures.

### `sources/security/gnutls/lib/gnutls.asn`
- **Purpose:** ASN.1 schema definitions used to generate parser trees for key/cert-related structures.
- **Important symbols/config:** `DHParameter`, `RSA*`, `DSA*`, `ECPrivateKey/ECParameters`, `RSAPSSParameters`, `RSAOAEPParameters`, GOST, TPMKey, MLDSA structures.
- **Dependencies:** Consumed by asn1c-generated tables loaded in `global.c`.
- **Integration role:** Canonical grammar backing import/export/parse routines (e.g., DH PKCS#3 in `dh.c`).
- **Risks:** Schema changes must stay synchronized with parsing code and external standards.
- **Study notes:** Includes legacy and draft-era structures (e.g., MLDSA formats), indicating broad compatibility intent.

### `sources/security/gnutls/lib/gnutls.pc.in`
- **Purpose:** pkg-config template for downstream build integration.
- **Important symbols/config:** `Libs: -lgnutls`, `Libs.private`, `@GNUTLS_REQUIRES_PRIVATE@`, include/lib dirs.
- **Dependencies:** Autoconf substitution variables.
- **Integration role:** Build-time metadata exported to consumers.
- **Risks:** Incorrect private deps can break static linking scenarios.
- **Study notes:** Includes URL/version/description and private link flags for optional backends.

### `sources/security/gnutls/lib/gnutls_int.h`
- **Purpose:** Primary internal header defining core constants, macros, enums, structs, and utility inlines for session/record/handshake internals.
- **Important symbols/config:** Massive set including `gnutls_session_int`, `internals_st`, `security_parameters_st`, record/DTLS constants, handshake flags (`HSK_*`), extension IDs, buffer types, epoch handling, size limits.
- **Dependencies:** Nearly all internal subsystems (algorithms, mpi, mem, system, buffers, auth, transport).
- **Integration role:** Central internal ABI across `lib/`; most C files depend on this contract.
- **Risks:** High coupling; subtle invariants (state flags, buffer ownership, epoch indexing) make regressions easy if modified without cross-file updates.
- **Study notes:** Good anchor file for architecture study; traces how TLS1.2/TLS1.3/DTLS state coexist in one session object.

### `sources/security/gnutls/lib/gnutlsxx.cpp`
- **Purpose:** Thin C++ translation unit including `<gnutls/gnutlsxx.h>`.
- **Important symbols/config:** No local symbols; compile/link anchor for C++ wrapper headers.
- **Dependencies:** Build config + public C++ header.
- **Integration role:** Ensures C++ wrapper participates in build artifacts.
- **Risks:** Minimal.
- **Study notes:** Intentionally trivial.

### `sources/security/gnutls/lib/gthreads.h`
- **Purpose:** Portability layer ensuring `_Thread_local` availability across toolchains.
- **Important symbols/config:** C11 `<threads.h>` path; fallback definitions for GCC/Sun/XL/MSVC.
- **Dependencies:** Compiler feature macros and `config.h`.
- **Integration role:** Enables thread-local FIPS mode/context and similar per-thread state.
- **Risks:** Unsupported platforms fail at compile-time (`#error`).
- **Study notes:** Explicitly handles C99 compiler on C11-capable system edge case.

### `sources/security/gnutls/lib/handshake-checks.c`
- **Purpose:** Rehandshake identity consistency checks (PSK/SRP username and certificate hash stability).
- **Important symbols/config:** `_gnutls_check_id_for_change()`, `_gnutls_check_if_cert_hash_is_same()`, `GNUTLS_ALLOW_ID_CHANGE`, `GNUTLS_E_SESSION_USER_ID_CHANGED`.
- **Dependencies:** Auth info extractors for PSK/SRP/cert, SHA-256 hash API, session internals cache fields.
- **Integration role:** Defensive handshake policy check to prevent peer identity swapping during renegotiation.
- **Risks:** Behavior depends on correct population of auth info structures; saved username/cert hash lifecycle must remain consistent across session resets.
- **Study notes:** Enforced unless app explicitly allows ID change via session flags.

### `sources/security/gnutls/lib/handshake-defs.h`
- **Purpose:** TLS 1.3 HKDF label strings and handshake constants.
- **Important symbols/config:** Label macros (`"c hs traffic"`, `"res master"`, etc.), `HRR_RANDOM`, `TLS13_TICKETS_TO_SEND`, `TLS13_APPENDIX_D4`.
- **Dependencies:** Used by handshake key schedule/traffic secret derivation logic elsewhere.
- **Integration role:** Centralizes protocol literal values to avoid duplication.
- **Risks:** Any mismatch with RFC label bytes causes key schedule failure.
- **Study notes:** `HRR_RANDOM` constant is the canonical HelloRetryRequest marker.

