# Research: sources/security/openssl/ssl/ssl_rsa_legacy.c

Source group: `group-027064-16889757a428`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/ssl/ssl_local.h`
- **Purpose:** Core internal SSL/TLS header for `ssl/`; defines private data models, constants, feature flags, inline helpers, and cross-file function prototypes.
- **Important symbols/config:** Cipher/auth/mac bitmasks (`SSL_k*`, `SSL_a*`, `SSL_*GCM/*CCM`), digest/enc index maps (`SSL_MD_*_IDX`, `SSL_ENC_*_IDX`), protocol checks (`SSL_CONNECTION_IS_DTLS`, `SSL_CONNECTION_IS_TLS13`), early-data and ticket constants, QUIC option masks, extension index enum (`TLSEXT_IDX_*`), and internal structs (`SSL_CTX`, `SSL_SESSION`, `SSL_CONNECTION`, `SSL_METHOD`, `SSL3_ENC_METHOD`, `CERT`).
- **Dependencies:** Pulls in most SSL internals (`record`, `statem`, `packet`, `dane`, QUIC/ECH internals, refcount, tsan helpers) and public OpenSSL crypto/X509/BIO headers.
- **Integration role:** This is the internal contract tying handshake state machine, record layer, certificate management, session cache, extension processing, and protocol method dispatch together.
- **Risks:** High coupling; index/bitmask tables must stay synchronized with implementation files; many conditional-compile paths (`OPENSSL_NO_*`) can drift; lock/refcount correctness is critical due shared mutable state and secrets.
- **Study notes:** Track call flow by following prototypes grouped here (session, cipher, sigalg/group, TLS1.3 secrets, DTLS retransmit). Treat struct fields as protocol-state layout documentation.

## `sources/security/openssl/ssl/ssl_mcnf.c`
- **Purpose:** Implements SSL config-module application (`SSL_config`, `SSL_CTX_config`, system config).
- **Important symbols/config:** `ssl_do_config()` is central; defaults to `"system_default"` for system mode; uses `SSL_CONF_FLAG_*` selection based on method client/server capability and diagnostics mode.
- **Dependencies:** `openssl/conf.h`, `SSL_CONF_CTX`, internal config lookup helpers (`conf_ssl_name_find`, `conf_ssl_get`, `conf_ssl_get_cmd`), `OSSL_LIB_CTX` data slots.
- **Integration role:** Bridges config-file/module directives into runtime `SSL`/`SSL_CTX` options, cert behavior, and protocol settings.
- **Risks:** Temporarily switches default libctx (`OSSL_LIB_CTX_set0_default`), so error/restore paths are sensitive; system mode may intentionally suppress config errors unless diagnostics is enabled.
- **Study notes:** Error-stack handling (`ERR_set_mark` / pop vs clear) is deliberate; read this with `internal/sslconf` parser code for full config pipeline.

## `sources/security/openssl/ssl/ssl_rsa.c`
- **Purpose:** Certificate/private-key loading and binding APIs for `SSL`/`SSL_CTX`, plus serverinfo extension ingestion.
- **Important symbols/config:** `ssl_set_cert`, `ssl_set_pkey`, `use_certificate_chain_file`, `SSL_CTX_use_serverinfo_ex/file`, `ssl_set_cert_and_key` (`override` guard), and synthetic V1 context (`SYNTHV1CONTEXT`).
- **Dependencies:** X509/PEM/EVP/BIO parsing, `PACKET` utilities, custom extension registration APIs, `ssl_security_cert()` policy checks.
- **Integration role:** Entry point for app-supplied identity material; feeds cert/key/chain into `CERT_PKEY` slots used later by handshake and certificate selection.
- **Risks:** Subtle mismatch behavior (existing private key may be cleared on cert mismatch); serverinfo parser/registration must match extension format/version; override=false rejects replacing existing material.
- **Study notes:** Compare `SSL_use_*` vs `SSL_CTX_use_*` flows; serverinfo V1 is converted to V2 then validated+registered.

## `sources/security/openssl/ssl/ssl_rsa_legacy.c`
- **Purpose:** Legacy RSA-only key loading wrappers using deprecated low-level RSA APIs.
- **Important symbols/config:** `SSL_use_RSAPrivateKey*`, `SSL_CTX_use_RSAPrivateKey*`; wraps `RSA*` into `EVP_PKEY`.
- **Dependencies:** Deprecated `RSA_up_ref`, `EVP_PKEY_assign_RSA`, PEM/ASN1 RSA decoders.
- **Integration role:** Compatibility layer for older callers while modern internals operate on `EVP_PKEY`.
- **Risks:** Deprecated path maintenance burden; ownership/refcount handling is easy to get wrong if changed.
- **Study notes:** Functionality is intentionally thin; behavior delegates to generic private-key setters after conversion.

## `sources/security/openssl/ssl/ssl_sess.c`
- **Purpose:** Session object lifecycle, duplication, cache insert/lookup/removal, timeout maintenance, resumption selection, and session-related callbacks.
- **Important symbols/config:** `SSL_SESSION_new/free/up_ref`, `ssl_session_dup_intern`, `ssl_generate_session_id`, `ssl_get_prev_session`, `SSL_CTX_add_session/remove_session`, linked-list helpers (`SSL_SESSION_list_add/remove`), timeout calc (`ssl_session_calculate_timeout`).
- **Dependencies:** `LHASH` cache, refcount/locks, statem extension parsing for ticket/PSK paths, time helpers (`OSSL_TIME`), ticket and callback hooks.
- **Integration role:** Core resumption engine for TLS≤1.2 IDs/tickets and TLS1.3 PSK/session-ticket flow; also exposes app callback hooks for external cache and cookies.
- **Risks:** Concurrency-sensitive (ctx/session locks + shared cache/list pointers); ticket vs cache resumption branches are complex; EXTMS consistency checks can force abort/no-resume.
- **Study notes:** Read with server handshake path (`ssl_get_prev_session` callers) and ticket processing to understand when `ticket_expected` is set/reset.

## `sources/security/openssl/ssl/ssl_stat.c`
- **Purpose:** Human-readable and short-code mappings for handshake states and alert codes.
- **Important symbols/config:** `SSL_state_string_long`, `SSL_state_string`, `SSL_alert_type_string(_long)`, `SSL_alert_desc_string(_long)`.
- **Dependencies:** `SSL_get_state`, internal statem error predicate (`ossl_statem_in_error`), alert constants.
- **Integration role:** Diagnostics/logging surface for apps/tools and OpenSSL status callbacks.
- **Risks:** Mapping drift if new states/alerts are added but not reflected; short code collision/typo risk (`TWEOED` returned for both end-of-early-data directions).
- **Study notes:** Useful when decoding trace logs; keep aligned with state enums in statem headers.

## `sources/security/openssl/ssl/ssl_txt.c`
- **Purpose:** Text rendering of `SSL_SESSION` data and NSS-style keylog line formatting.
- **Important symbols/config:** `SSL_SESSION_print(_fp)`, `SSL_SESSION_print_keylog`.
- **Dependencies:** BIO I/O, protocol name helper (`ssl_protocol_to_string`), optional compression lookup, X509 verify-string formatter.
- **Integration role:** Operational observability/debug output for session artifacts.
- **Risks:** Prints sensitive secrets (master key / resumption PSK, keylog output); callers must restrict usage and output handling.
- **Study notes:** TLS1.3 path labels `master_key` as “Resumption PSK”; output reflects stored session state, not live traffic keys.

## `sources/security/openssl/ssl/ssl_utst.c`
- **Purpose:** Unit-test shim exposing internal function table when unit tests are enabled.
- **Important symbols/config:** `SSL_test_functions()` returns `openssl_ssl_test_functions` with `ssl_init_wbio_buffer`.
- **Dependencies:** `OPENSSL_NO_UNIT_TEST` gating and struct declaration in `ssl_local.h`.
- **Integration role:** Controlled test-time access to selected internals without broad symbol exposure.
- **Risks:** Minimal runtime impact; risk is test interface drift if struct/function pointers change.
- **Study notes:** Small but important for white-box tests of buffering behavior.

## `sources/security/openssl/ssl/t1_enc.c`
- **Purpose:** TLS1.x (pre-1.3 focused) key schedule and record-key setup: PRF, key block derivation, cipher-state changes, Finished MAC, master secret derivation, exporter, alert-code mapping.
- **Important symbols/config:** `tls1_PRF`, `tls1_setup_key_block`, `tls1_change_cipher_state`, `tls1_final_finish_mac`, `tls1_generate_master_secret`, `tls1_export_keying_material`, `tls1_alert_code`; ETM/TLSTREE/stream-MAC flags handling.
- **Dependencies:** EVP KDF (`tls1prf`), EVP cipher/md metadata, record-layer rekey API (`ssl_set_new_record_layer`), randoms/master secret from `SSL_CONNECTION`, trace hooks.
- **Integration role:** Cryptographic transition point from handshake parameters to active record protection for TLS/DTLS application traffic.
- **Risks:** Key-material slicing math must stay exact; mode-specific IV/tag handling (GCM/CCM/ChaCha) is brittle; exporter label checks must block prohibited labels.
- **Study notes:** Follow `s->s3.tmp.*` population from cipher selection code first, then this file’s split of MAC/key/IV into read/write directions.

