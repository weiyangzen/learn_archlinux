# Research: sources/security/openssl/ssl/ssl_err_legacy.c

Source group: `group-027062-0be092192921`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/ssl/ssl_cert.c`
- **Purpose**: Core certificate state management for `SSL`/`SSL_CTX`: allocation/dup/free of `CERT`, chain assignment/building, verification (`X509` or raw public key), CA name list handling, and security-level policy callbacks.
- **Important symbols/config**
  - Lifecycle: `ssl_cert_new`, `ssl_cert_dup`, `ssl_cert_clear_certs`, `ssl_cert_free`.
  - Verification: `ssl_verify_internal`, `ssl_verify_cert_chain`, `ssl_verify_rpk`.
  - Chain ops: `ssl_cert_set0_chain`, `ssl_cert_set1_chain`, `ssl_build_cert_chain`.
  - Security policy: `ssl_security_default_callback`, `ssl_get_security_level_bits`, `ssl_security`, `ssl_ctx_security`.
  - Cert-type lookup: `ssl_cert_lookup_by_nid/pkey/idx` using `ssl_cert_info` plus provider-loaded entries.
- **Dependencies**
  - Heavy X.509 stack (`X509_STORE_CTX`, `X509_VERIFY_PARAM`, chain up-ref helpers), DANE/OCSP hooks, OpenSSL refcount/memory APIs, directory/store loaders (`OSSL_STORE`, `OPENSSL_DIR_read`).
- **Integration role**
  - Central bridge between handshake logic and PKI policy: verification callbacks, chain construction, CA names exposed in certificate request flows, per-context/per-connection security enforcement.
- **Risks**
  - Many ownership-transfer APIs (`set0`/`add0`) are easy to misuse by callers (double free/leak risk if conventions are violated).
  - Verification path has many optional branches (DANE/OCSP/custom callback); behavior depends strongly on runtime config and protocol version.
  - Directory/file CA-subject import tolerates parsing errors by clearing error stack in success paths; debugging malformed inputs can be subtle.
- **Study notes**
  - Track `CERT_PKEY` ownership rules first (`x509`, `privatekey`, `chain`, `comp_cert`).
  - Then map verification flow from `ssl_verify_internal` into handshake states (`SERVER_CERTIFICATE`, TLS 1.3 OCSP note).

---

### `sources/security/openssl/ssl/ssl_cert_comp.c`
- **Purpose**: TLS certificate-compression support (zlib/brotli/zstd), including preference configuration, pre-compression, and compressed certificate getters/setters.
- **Important symbols/config**
  - Capability/size: `ossl_comp_has_alg`, `ossl_calculate_comp_expansion`.
  - Object model: `OSSL_COMP_CERT_new/free/up_ref` (refcounted compressed cert blob).
  - Preferences: `ssl_set_cert_comp_pref`, public `SSL*_set1_cert_comp_preference`.
  - Compression paths: `ssl_compress_certs`, `SSL_compress_certs`, `SSL_CTX_compress_certs`.
  - External injection: `SSL*_set1_compressed_cert` (server-only for `SSL` object).
- **Dependencies**
  - OpenSSL COMP layer (`COMP_*`, one-shot methods), handshake serializer (`ssl3_output_cert_chain`), `WPACKET`, `CERT_PKEY.comp_cert[]`.
- **Integration role**
  - Hooks into pre-handshake server certificate handling; allows either on-demand compression or pre-supplied compressed cert payloads per algorithm.
- **Risks**
  - Feature is compile-time gated (`OPENSSL_NO_COMP_ALG`) and runtime gated by algorithm availability; behavior can differ across builds/providers.
  - Compression may expand data; code explicitly drops non-beneficial outputs, so caller expecting “compressed always exists” can be wrong.
  - `SSL_CTX_*` helpers create temporary `SSL` objects; failure/debug paths can be non-obvious.
- **Study notes**
  - Understand enum/index mapping (`TLSEXT_comp_cert_*`) and how preferences are zero-terminated arrays.
  - Follow server-state guards (`sc->server`, `SSL_in_before`) to see when APIs are valid.

---

### `sources/security/openssl/ssl/ssl_cert_table.h`
- **Purpose**: Static lookup table mapping certificate key types (`SSL_PKEY_*` index order) to auth masks.
- **Important symbols/config**
  - `ssl_cert_info[]`: RSA, RSA-PSS, DSA, EC, GOST variants, Ed25519/Ed448.
  - Contract: table order must match `SSL_PKEY_*` indices.
- **Dependencies**
  - Used by certificate lookup helpers in `ssl_cert.c` and disable checks in cipher/cert selection paths.
- **Integration role**
  - Foundational index metadata for cert-type dispatch and compatibility checks.
- **Risks**
  - Any index drift versus `SSL_PKEY_*` constants can silently misroute cert handling.
- **Study notes**
  - When adding key types, update both this table and all index-based logic (`SSL_PKEY_NUM`, provider-loaded extension path).

---

### `sources/security/openssl/ssl/ssl_ciph.c`
- **Purpose**: Cipher capability loading, cipher-string parsing/rule engine, ordered cipher-list construction (TLS<=1.2 and TLS1.3 integration), cipher property queries, and compression-method registry compatibility hooks.
- **Important symbols/config**
  - Capability tables: `ssl_cipher_table_cipher/mac/kx/auth`.
  - Provider fetch/init: `ssl_load_ciphers` sets disabled masks.
  - Rule engine: `ssl_cipher_apply_rule`, `ssl_cipher_process_rulestr`, `ssl_cipher_strength_sort`, `ssl_create_cipher_list`.
  - TLS1.3 controls: `SSL_CTX_set_ciphersuites`, `SSL_set_ciphersuites`, `update_cipher_list`.
  - Defaults: `OSSL_default_cipher_list`, `OSSL_default_ciphersuites`.
  - Wire output: `ssl_cipher_list_to_bytes` (includes GREASE/SCSV handling).
- **Dependencies**
  - EVP fetch APIs, SSL method cipher catalogs, stack/list utilities, tracing, config list parser, handshake packet writer.
- **Integration role**
  - Determines what ciphers are selectable and advertised; directly impacts interoperability, security posture, and handshake success/failure.
- **Risks**
  - Complex rule language and ordering semantics (`+`, `-`, `!`, `@STRENGTH`, `@SECLEVEL=`) can be misconfigured easily.
  - Runtime provider availability can disable algorithms unexpectedly.
  - Redundant `disabled_auth_mask |= SSL_aGOST12` assignments appear in `ssl_load_ciphers` (likely harmless but maintainability smell).
- **Study notes**
  - Read flow in order: `ssl_load_ciphers` -> `ssl_create_cipher_list` -> `ssl_cipher_list_to_bytes`.
  - For debugging user cipher strings, instrument `OSSL_TRACE(TLS_CIPHER)` output.

---

### `sources/security/openssl/ssl/ssl_conf.c`
- **Purpose**: Command-driven SSL/SSL_CTX configuration layer (`SSL_CONF_*`) for file-style and cmdline-style options, including ciphers, protocol bounds, cert/key paths, verify settings, CA stores, and misc knobs.
- **Important symbols/config**
  - Context object: `struct ssl_conf_ctx_st` stores mode flags + target pointers (`options`, `cert_flags`, verify flags, min/max version).
  - Command dispatch tables: `ssl_conf_cmds`, `ssl_cmd_switches`.
  - Core entry points: `SSL_CONF_cmd`, `SSL_CONF_cmd_argv`, `SSL_CONF_cmd_value_type`, `SSL_CONF_CTX_finish`.
  - Command handlers: `cmd_CipherString`, `cmd_Ciphersuites`, `cmd_Protocol`, `cmd_MinProtocol`, `cmd_MaxProtocol`, `cmd_Options`, `cmd_VerifyMode`, CA/chain/store handlers, `cmd_DHParameters`, etc.
- **Dependencies**
  - `CONF_parse_list`, SSL setters, X509 store loaders, decoder framework (`OSSL_DECODER`), CA-subject loaders from `ssl_cert.c`.
- **Integration role**
  - Primary glue from textual config/CLI options to internal SSL state; heavily used by applications and OpenSSL app tooling.
- **Risks**
  - Behavior depends on context flags (`SERVER/CLIENT/CERTIFICATE/CMDLINE/FILE`); wrong flag setup leads to “unknown command” or silent mismatch.
  - Deferred key-loading behavior (`SSL_CONF_FLAG_REQUIRE_PRIVATE`) can fail only at `SSL_CONF_CTX_finish`.
  - Some options intentionally ignored in QUIC record-padding paths; surprising if user expects strict apply/fail.
- **Study notes**
  - Start with `SSL_CONF_cmd` dispatch path, then inspect `ssl_conf_cmd_skip_prefix` and `ssl_conf_cmd_allowed`.
  - Validate finalization semantics (`canames` transfer, private-key backfill).

---

### `sources/security/openssl/ssl/ssl_err_legacy.c`
- **Purpose**: Legacy compatibility shim for deprecated SSL error-string loader API.
- **Important symbols/config**
  - `ERR_load_SSL_strings()` (only when `!OPENSSL_NO_DEPRECATED_3_0`) forwards to `OPENSSL_init_crypto(OPENSSL_INIT_LOAD_SSL_STRINGS, 0)`.
- **Dependencies**
  - OpenSSL init/error subsystem; deprecated-header exposure.
- **Integration role**
  - Preserves old application code behavior without duplicating string tables.
- **Risks**
  - Compile-time omission under deprecated-disable builds changes API availability.
- **Study notes**
  - Minimal file; mainly relevant for migration/ABI compatibility audits.

---

### `sources/security/openssl/ssl/ssl_init.c`
- **Purpose**: SSL library initialization entrypoint and one-time base init.
- **Important symbols/config**
  - `OPENSSL_init_ssl(opts, settings)` orchestrates crypto init + SSL base init.
  - `ossl_init_ssl_base` run-once task: initialize compression methods (if enabled) and sort cipher list.
  - Global stop state: `stopped`, `stoperrset`.
- **Dependencies**
  - `OPENSSL_init_crypto`, run-once infra, tracing, compression subsystem, cipher sorting internals.
- **Integration role**
  - Required bootstrap path before SSL use; ensures shared/global SSL internals are initialized once.
- **Risks**
  - If stop state is set, all future init attempts fail; error raised only once to prevent recursive init-error loops.
  - Init options auto-augment (`ADD_ALL_CIPHERS`, `ADD_ALL_DIGESTS`, optional config load), which may differ from caller expectations.
- **Study notes**
  - Track interaction with broader OpenSSL global init/shutdown lifecycle when analyzing startup or embedding issues.

