# Research: sources/security/openssl/doc/man3/SSL_CTX_set1_cert_comp_preference.pod

Source group: `group-026994-7f068ef6dbe8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/doc/man3/RSA_sign_ASN1_OCTET_STRING.pod`
- **Purpose:** Documents deprecated low-level RSA sign/verify helpers for DER-encoded ASN.1 OCTET STRING payloads.
- **Important symbols/config:** `RSA_sign_ASN1_OCTET_STRING()`, `RSA_verify_ASN1_OCTET_STRING()`, `OPENSSL_API_COMPAT` hiding, `RSA_size(rsa)` buffer sizing.
- **Dependencies:** `<openssl/rsa.h>`, RNG seeding (`RAND(7)`), error queue (`ERR_get_error(3)`).
- **Integration role:** Legacy API path; OpenSSL explicitly directs users to `EVP_PKEY` APIs instead.
- **Risks:** Deprecated and semantically odd (“no recognizable purpose”); easy misuse of output buffer sizing and RNG state.
- **Study notes:** Treat as migration target; map call sites to EVP signing/verification interfaces.

### `sources/security/openssl/doc/man3/RSA_size.pod`
- **Purpose:** Size/strength introspection for RSA keys.
- **Important symbols/config:** `RSA_bits()` (active), `RSA_size()` and `RSA_security_bits()` (deprecated in 3.0), `OPENSSL_API_COMPAT`.
- **Dependencies:** `<openssl/rsa.h>`, `BN_security_bits(3)`, EVP replacements (`EVP_PKEY_get_*`).
- **Integration role:** Used for buffer sizing and policy/security checks in legacy RSA flows.
- **Risks:** `rsa` and `rsa->n` must be non-NULL; deprecated functions may disappear under compat macros.
- **Study notes:** Prefer EVP-level size/bits/security queries for provider-era compatibility.

### `sources/security/openssl/doc/man3/SCT_new.pod`
- **Purpose:** Lifecycle and field accessors for CT Signed Certificate Timestamp objects.
- **Important symbols/config:** `SCT_new*`, `SCT_free`, `SCT_set/get_*`; enums `sct_version_t`, `ct_log_entry_type_t`, `sct_source_t`; ownership split (`set0` takes ownership, `set1` copies).
- **Dependencies:** `<openssl/ct.h>`, RFC 6962 semantics, related `SCT_validate(3)`.
- **Integration role:** Core object model feeding CT verification and reporting paths.
- **Risks:** Validation status resets on setters; unsupported versions/types rejected; memory ownership mistakes with `set0`/`set1`.
- **Study notes:** Track “source” side effects (`SCT_set_source()` can infer/set entry type).

### `sources/security/openssl/doc/man3/SCT_print.pod`
- **Purpose:** Human-readable rendering of SCTs and validation status.
- **Important symbols/config:** `SCT_print`, `SCT_LIST_print`, `SCT_validation_status_string`.
- **Dependencies:** `<openssl/ct.h>`, `BIO`, optional `CTLOG_STORE` for log descriptions.
- **Integration role:** Diagnostics/observability layer after validation.
- **Risks:** Status text is meaningful only after prior `SCT_validate()`/`SCT_LIST_validate()`.
- **Study notes:** Keep `CTLOG_STORE` populated if you want useful log-name output.

### `sources/security/openssl/doc/man3/SCT_validate.pod`
- **Purpose:** Signature and policy validation for single SCT or SCT stacks.
- **Important symbols/config:** `SCT_validate`, `SCT_LIST_validate`, `SCT_get_validation_status`; enum `sct_validation_status_t`.
- **Dependencies:** `<openssl/ct.h>`, `CT_POLICY_EVAL_CTX` (certificate, issuer for precert, CT log store).
- **Integration role:** Security gate for CT-based trust signals.
- **Risks:** Return code and status differ (`SCT_LIST_validate` can return 0 even when one valid SCT may still be operationally sufficient); missing context yields `UNVERIFIED/UNKNOWN_LOG`.
- **Study notes:** Evaluate per-SCT status, not just aggregate return.

### `sources/security/openssl/doc/man3/SHA256_Init.pod`
- **Purpose:** SHA-1/SHA-2 one-shot and incremental hash APIs.
- **Important symbols/config:** One-shot `SHA1/SHA224/SHA256/SHA384/SHA512`; incremental `*_Init/Update/Final` deprecated since 3.0.
- **Dependencies:** `<openssl/sha.h>`, EVP replacements (`EVP_Digest*`, `EVP_Q_digest`).
- **Integration role:** Legacy digest layer still widely referenced in older code.
- **Risks:** `md == NULL` uses static buffer (not thread-safe); SHA-1 is weak for modern security use.
- **Study notes:** Keep one-shot helpers only where acceptable; prefer EVP for algorithm agility/provider use.

### `sources/security/openssl/doc/man3/SMIME_read_ASN1.pod`
- **Purpose:** Generic S/MIME parser into ASN.1 value types (CMS/PKCS7).
- **Important symbols/config:** `SMIME_read_ASN1_ex`, legacy wrapper `SMIME_read_ASN1`; flags `CMS_BINARY`, `SMIME_ASCIICRLF`; `libctx/propq`.
- **Dependencies:** `<openssl/asn1.h>`, ASN1 item dispatch (`ASN1_ITEM_rptr(...)`), error queue.
- **Integration role:** Lower-level parser under CMS/PKCS7 specific wrappers.
- **Risks:** Primitive MIME parser; memory BIO buffering limits message size; complex multipart may fail.
- **Study notes:** Prefer higher-level `SMIME_read_CMS_ex` / `SMIME_read_PKCS7_ex`.

### `sources/security/openssl/doc/man3/SMIME_read_CMS.pod`
- **Purpose:** Parse S/MIME into `CMS_ContentInfo`.
- **Important symbols/config:** `SMIME_read_CMS_ex`, `SMIME_read_CMS`; flags for binary/CRLF behavior.
- **Dependencies:** `<openssl/cms.h>`, `CMS_ContentInfo_new_ex`, `CMS_verify`.
- **Integration role:** Common ingest path for signed/encrypted CMS mail objects.
- **Risks:** Parser assumes base64 CMS; quoted-printable/binary PKCS payload limitations; memory BIO size limits.
- **Study notes:** Initialize `*bcont = NULL` before call for future compatibility.

### `sources/security/openssl/doc/man3/SMIME_read_PKCS7.pod`
- **Purpose:** Parse S/MIME into `PKCS7`.
- **Important symbols/config:** `SMIME_read_PKCS7_ex`, `SMIME_read_PKCS7`.
- **Dependencies:** `<openssl/pkcs7.h>`, `PKCS7_new_ex`, `PKCS7_verify`.
- **Integration role:** Legacy PKCS#7 counterpart of CMS parser.
- **Risks:** Same MIME/base64 and memory-BIO constraints as CMS version.
- **Study notes:** Modern code typically prefers CMS APIs, but this remains compatibility-relevant.

### `sources/security/openssl/doc/man3/SMIME_write_ASN1.pod`
- **Purpose:** Generic ASN.1 (CMS/PKCS7) to S/MIME serializer with MIME headers.
- **Important symbols/config:** `SMIME_write_ASN1_ex`, `SMIME_write_ASN1`; flags `CMS_DETACHED`, `CMS_TEXT`, `CMS_STREAM`; `libctx/propq`.
- **Dependencies:** `<openssl/asn1.h>`, digest alg list (`STACK_OF(X509_ALGOR)`), ASN1 item choice.
- **Integration role:** Low-level writer beneath CMS/PKCS7-specific wrappers.
- **Risks:** Non-stream detached signing can require reading input twice; BER indefinite-length output under streaming.
- **Study notes:** Prefer `SMIME_write_CMS`/`SMIME_write_PKCS7` unless you need generic dispatch.

### `sources/security/openssl/doc/man3/SMIME_write_CMS.pod`
- **Purpose:** Serialize `CMS_ContentInfo` to S/MIME with MIME framing.
- **Important symbols/config:** `SMIME_write_CMS`; flags detached/text/stream.
- **Dependencies:** `<openssl/cms.h>`, `CMS_sign`/`CMS_verify`.
- **Integration role:** Standard CMS outbound encoding path.
- **Risks:** Always base64-encodes; no disable switch documented.
- **Study notes:** Streaming flag must align with earlier CMS object creation flags.

### `sources/security/openssl/doc/man3/SMIME_write_PKCS7.pod`
- **Purpose:** Serialize `PKCS7` to S/MIME.
- **Important symbols/config:** `SMIME_write_PKCS7`; `PKCS7_DETACHED/TEXT/STREAM`.
- **Dependencies:** `<openssl/pkcs7.h>`, `PKCS7_sign`/`PKCS7_verify`.
- **Integration role:** Legacy outbound PKCS#7 mail payload path.
- **Risks:** Always base64-encodes; detached non-stream mode requires double read.
- **Study notes:** Behavior parallels CMS writer but with PKCS7 flags/types.

### `sources/security/openssl/doc/man3/SRP_Calc_B.pod`
- **Purpose:** SRP math primitives for server/client key derivation and parameters.
- **Important symbols/config:** `SRP_Calc_*` family, `_ex` variants with `libctx/propq`; deprecated since 3.0 with no replacement.
- **Dependencies:** `<openssl/srp.h>`, RFC 2945 semantics, fetched crypto in `_ex` variants.
- **Integration role:** Internal/legacy SRP authentication workflows.
- **Risks:** Deprecated dead-end API; potential long-term removal; typo indicates low maintenance area.
- **Study notes:** If still needed, isolate behind compatibility layer and monitor upstream deprecation trajectory.

### `sources/security/openssl/doc/man3/SRP_VBASE_new.pod`
- **Purpose:** Manage server-side SRP verifier database and user lookup.
- **Important symbols/config:** `SRP_VBASE_new/init/add0_user/get1_by_user`; seed-key dummy-user behavior per RFC 5054.
- **Dependencies:** `<openssl/srp.h>`, verifier file format, `SRP_user_pwd_*`.
- **Integration role:** Runtime verifier store backing SRP authentication.
- **Risks:** Deprecated/no replacement; non-standard base64 verifier file format; ownership transfer on add/get calls.
- **Study notes:** Dummy-user flow is important for username enumeration resistance.

### `sources/security/openssl/doc/man3/SRP_create_verifier.pod`
- **Purpose:** Create SRP salt/verifier and manage RFC5054 group parameters.
- **Important symbols/config:** `SRP_create_verifier*_ex`, `SRP_get_default_gN`, `SRP_check_known_gN_param`; deprecated.
- **Dependencies:** `<openssl/srp.h>`, RFC 5054, `BN_*` and allocation rules (`OPENSSL_free` vs `BN_free`).
- **Integration role:** Provisioning-side SRP credential generation.
- **Risks:** Mixed return conventions (`int`, `char *` sentinel `"*"`/group id); legacy non-standard base64 APIs discouraged.
- **Study notes:** Prefer BN-based path over string-encoded historical API for correctness.

### `sources/security/openssl/doc/man3/SRP_user_pwd_new.pod`
- **Purpose:** Construct and populate SRP per-user verifier records.
- **Important symbols/config:** `SRP_user_pwd_new/free/set1_ids/set_gN/set0_sv`; deprecated.
- **Dependencies:** `<openssl/srp.h>`, ownership rules (`set0_sv` transfers, `set_gN` does not).
- **Integration role:** Data object used by `SRP_VBASE` APIs.
- **Risks:** Easy lifetime bugs around g/N memory and set0 ownership.
- **Study notes:** Keep explicit ownership ledger in any legacy SRP integration.

### `sources/security/openssl/doc/man3/SSL_CIPHER_get_name.pod`
- **Purpose:** Introspection for cipher-suite names, IDs, properties, and descriptions.
- **Important symbols/config:** `SSL_CIPHER_get_*`, `OPENSSL_cipher_name`, `SSL_CIPHER_find`, AEAD/kx/auth/digest NID getters.
- **Dependencies:** `<openssl/ssl.h>`, `EVP_MD`, NID taxonomy, client hello cipher list APIs.
- **Integration role:** Policy logging, debugging, compatibility negotiation diagnostics.
- **Risks:** OpenSSL cipher ID != IANA protocol ID; some getters return `NID_undef` or `(NONE)`.
- **Study notes:** Prefer protocol ID for wire-level correlation; use standard_name/OpenSSL_name mapping carefully.

### `sources/security/openssl/doc/man3/SSL_COMP_add_compression_method.pod`
- **Purpose:** Manage global TLS compression method registry.
- **Important symbols/config:** `SSL_COMP_add_compression_method`, getters, deprecated `SSL_COMP_free_compression_methods`.
- **Dependencies:** `<openssl/ssl.h>`, `COMP_METHOD`.
- **Integration role:** Legacy compression integration (rare in modern secure deployments).
- **Risks:** Compression generally discouraged (security/interoperability); global process-wide setting, no per-connection control.
- **Study notes:** In modern configs this is usually disabled; document if enabled for private protocols only.

### `sources/security/openssl/doc/man3/SSL_CONF_CTX_new.pod`
- **Purpose:** Allocate/free `SSL_CONF_CTX` for command-based SSL configuration.
- **Important symbols/config:** `SSL_CONF_CTX_new`, `SSL_CONF_CTX_free`.
- **Dependencies:** `<openssl/ssl.h>`, paired with `SSL_CONF_cmd*` APIs.
- **Integration role:** Entry point for reusable CLI/config-file SSL option parsing.
- **Risks:** Forgetting free in long-lived tooling paths.
- **Study notes:** Useful for centralizing app config parsing instead of ad-hoc option logic.

### `sources/security/openssl/doc/man3/SSL_CONF_CTX_set1_prefix.pod`
- **Purpose:** Set command prefix for `SSL_CONF_cmd` option namespace.
- **Important symbols/config:** `SSL_CONF_CTX_set1_prefix`, defaults differ by flags (`CMDLINE` vs `FILE`).
- **Dependencies:** `<openssl/ssl.h>`, flag state in `SSL_CONF_CTX`.
- **Integration role:** Namespacing SSL config directives among app options.
- **Risks:** Prefix case sensitivity changes with mode; empty-prefix semantics differ.
- **Study notes:** Set flags before prefix to avoid parse surprises.

### `sources/security/openssl/doc/man3/SSL_CONF_CTX_set_flags.pod`
- **Purpose:** Enable/disable parser behavior and scope flags in `SSL_CONF_CTX`.
- **Important symbols/config:** `SSL_CONF_CTX_set_flags`, `SSL_CONF_CTX_clear_flags`; flags for source (`CMDLINE/FILE`), role (`CLIENT/SERVER`), cert handling, error reporting.
- **Dependencies:** `<openssl/ssl.h>`, impacts `SSL_CONF_cmd`/`SSL_CONF_cmd_argv`.
- **Integration role:** Controls which directives are recognized and how strictly.
- **Risks:** Mutually exclusive mode flags silently ignore conflicting sets; missing `SHOW_ERRORS` hides parsing failures from error queue.
- **Study notes:** Always inspect returned flag mask to confirm effective state.

### `sources/security/openssl/doc/man3/SSL_CONF_CTX_set_ssl_ctx.pod`
- **Purpose:** Bind `SSL_CONF_CTX` to target `SSL_CTX`/`SSL` and finalize config application.
- **Important symbols/config:** `SSL_CONF_CTX_set_ssl_ctx`, `SSL_CONF_CTX_set_ssl`, `SSL_CONF_CTX_finish`.
- **Dependencies:** `<openssl/ssl.h>`, command processor.
- **Integration role:** Bridges parsed directives into concrete SSL objects.
- **Risks:** Skipping `finish()` can miss deferred defaults/operations.
- **Study notes:** NULL target allows syntax validation mode.

### `sources/security/openssl/doc/man3/SSL_CONF_cmd.pod`
- **Purpose:** Central command engine for SSL configuration from CLI/files.
- **Important symbols/config:** `SSL_CONF_cmd`, `SSL_CONF_cmd_value_type`; very broad command catalog (protocols, groups, sigalgs, ciphers, certs, options).
- **Dependencies:** `<openssl/ssl.h>`, `SSL_CONF_CTX` flags/prefix, provider capabilities, many SSL option setters.
- **Integration role:** Core abstraction for externalized SSL policy/config.
- **Risks:** Deprecated/fragile commands (`Protocol`, old `-no_tls*` style), command ordering effects, mixed TLS/DTLS bounds complexity, evolving defaults (security levels, PQ groups).
- **Study notes:** Prefer `MinProtocol/MaxProtocol` + explicit group/sigalg policies; treat return codes (`-2/-3/0/1/2`) as parser contract.

### `sources/security/openssl/doc/man3/SSL_CONF_cmd_argv.pod`
- **Purpose:** Convenience wrapper to consume command-line args with `SSL_CONF`.
- **Important symbols/config:** `SSL_CONF_cmd_argv`.
- **Dependencies:** `<openssl/ssl.h>`, configured `SSL_CONF_CTX`.
- **Integration role:** Minimal CLI parser integration hook.
- **Risks:** Negative codes need careful handling (`-2` missing argument, `-1` processing error).
- **Study notes:** Useful when interleaving OpenSSL options with app-specific args.

### `sources/security/openssl/doc/man3/SSL_CTX_add1_chain_cert.pod`
- **Purpose:** Manage per-certificate chain material on `SSL_CTX`/`SSL`, build and select chains.
- **Important symbols/config:** `set0/set1/add0/add1/get0/clear`, `*_build_cert_chain`, `*_set_current_cert`.
- **Dependencies:** `<openssl/ssl.h>`, X509 stores, chain-building verification logic.
- **Integration role:** Fine-grained certificate chain control for multi-cert/server deployments.
- **Risks:** Ownership/refcount semantics (`0` vs `1` APIs), “current cert” dependence, confusion with `extra_chain_cert` APIs.
- **Study notes:** Pre-building chains can improve performance and avoid per-handshake rebuild errors.

### `sources/security/openssl/doc/man3/SSL_CTX_add_extra_chain_cert.pod`
- **Purpose:** Add/get/clear legacy “extra chain certs” on `SSL_CTX`.
- **Important symbols/config:** `SSL_CTX_add_extra_chain_cert`, `SSL_CTX_get_extra_chain_certs(_only)`, clear.
- **Dependencies:** `<openssl/ssl.h>`, X509 stack.
- **Integration role:** Older single-chain mechanism for outbound chain completion.
- **Risks:** One chain set per `SSL_CTX` only; limited flexibility for multiple key types; library takes ownership of added cert.
- **Study notes:** Prefer newer per-certificate chain APIs for complex deployments.

### `sources/security/openssl/doc/man3/SSL_CTX_add_session.pod`
- **Purpose:** Explicitly add/remove sessions in internal session cache.
- **Important symbols/config:** `SSL_CTX_add_session`, `SSL_CTX_remove_session`.
- **Dependencies:** `<openssl/ssl.h>`, `SSL_SESSION_free`, cache mode flags.
- **Integration role:** App-driven cache population/control, especially with internal-store disabled.
- **Risks:** Return `0` can mean duplicate identical add; remove marks non-resumable and decrefs.
- **Study notes:** Useful with external caches and strict resumption policy management.

### `sources/security/openssl/doc/man3/SSL_CTX_config.pod`
- **Purpose:** Apply named SSL config sections from loaded OpenSSL config modules.
- **Important symbols/config:** `SSL_CTX_config`, `SSL_config`; section indirection via `ssl_conf` module.
- **Dependencies:** `<openssl/ssl.h>`, `CONF_modules_load_file`, `SSL_CONF_cmd` command set.
- **Integration role:** Runtime policy injection without hardcoding.
- **Risks:** Hidden behavior changes if config file changes; requires config already loaded.
- **Study notes:** Good future-proofing mechanism for protocol/cipher policy evolution.

### `sources/security/openssl/doc/man3/SSL_CTX_ctrl.pod`
- **Purpose:** Internal generic control entry points for SSL/SSL_CTX.
- **Important symbols/config:** `SSL_CTX_ctrl`, `SSL_ctrl`, callback variants.
- **Dependencies:** `<openssl/ssl.h>`.
- **Integration role:** Backend for higher-level macros/functions.
- **Risks:** Not for direct use; command-dependent semantics.
- **Study notes:** Treat as internal plumbing reference only.

### `sources/security/openssl/doc/man3/SSL_CTX_dane_enable.pod`
- **Purpose:** Enable and operate DANE TLSA-based authentication in TLS clients.
- **Important symbols/config:** `SSL_CTX_dane_enable`, `SSL_dane_enable`, `SSL_dane_tlsa_add`, match-info getters, DANE flags.
- **Dependencies:** `<openssl/ssl.h>`, X509 verification path, DNSSEC-provided TLSA data, RFC6698/7671.
- **Integration role:** Adds DNSSEC-backed trust model alongside/over PKIX.
- **Risks:** Must load usable TLSA records pre-handshake; subtle verify-mode behavior for opportunistic DANE; EE name-check flag has security tradeoffs.
- **Study notes:** Track `SSL_dane_tlsa_add()` result per record; no usable records means fallback semantics matter.

### `sources/security/openssl/doc/man3/SSL_CTX_flush_sessions.pod`
- **Purpose:** Expire old sessions from internal cache (Y2038-safe API).
- **Important symbols/config:** `SSL_CTX_flush_sessions_ex(time_t)`, deprecated `SSL_CTX_flush_sessions(long)`.
- **Dependencies:** `<openssl/ssl.h>`, session cache config/callbacks.
- **Integration role:** Cache hygiene and resource control.
- **Risks:** Old API not Y2038 safe; only internal cache scanned.
- **Study notes:** Use `_ex` and sync with external cache via remove callback behavior.

### `sources/security/openssl/doc/man3/SSL_CTX_free.pod`
- **Purpose:** Decrement refcount and free `SSL_CTX` when it reaches zero.
- **Important symbols/config:** `SSL_CTX_free`.
- **Dependencies:** `<openssl/ssl.h>`, session cache callbacks.
- **Integration role:** Lifecycle endpoint for context and attached resources.
- **Risks:** Session-remove callback may trigger external cache deletion side effects.
- **Study notes:** Unset remove callback before free if external cache retention is desired.

### `sources/security/openssl/doc/man3/SSL_CTX_get0_param.pod`
- **Purpose:** Access/set X509 verification params and shorthand purpose/trust setters.
- **Important symbols/config:** `SSL_CTX_get0_param`, `SSL_set1_param`, `*_set_purpose`, `*_set_trust`.
- **Dependencies:** `<openssl/ssl.h>`, `X509_VERIFY_PARAM`.
- **Integration role:** Primary hook for hostname, flags, trust purpose tuning.
- **Risks:** Returned pointers are internal/non-owning.
- **Study notes:** Common pattern is mutate param object in place via get0 pointer.

### `sources/security/openssl/doc/man3/SSL_CTX_get_verify_mode.pod`
- **Purpose:** Introspect current verify mode/depth/callback on `SSL_CTX`/`SSL`.
- **Important symbols/config:** `SSL_CTX_get_verify_mode`, `SSL_get_verify_depth`, callback getters.
- **Dependencies:** `<openssl/ssl.h>`.
- **Integration role:** Diagnostics/assertions for runtime verification policy.
- **Risks:** Depth `-1` means default, not “disabled”.
- **Study notes:** Useful for confirming inherited vs per-SSL overrides.

### `sources/security/openssl/doc/man3/SSL_CTX_has_client_custom_ext.pod`
- **Purpose:** Check if a client custom extension handler is registered.
- **Important symbols/config:** `SSL_CTX_has_client_custom_ext`.
- **Dependencies:** `<openssl/ssl.h>`, custom ext registration API.
- **Integration role:** Capability/introspection helper for extension plumbing.
- **Risks:** Only indicates handler presence, not successful runtime use.
- **Study notes:** Pair with add-client-custom-ext registration paths.

### `sources/security/openssl/doc/man3/SSL_CTX_load_verify_locations.pod`
- **Purpose:** Configure trusted CA sources (file/dir/store/defaults).
- **Important symbols/config:** `SSL_CTX_load_verify_*`, `SSL_CTX_set_default_verify_*`.
- **Dependencies:** `<openssl/ssl.h>`, PEM files, hashed CA dir (`openssl rehash`), store URI support.
- **Integration role:** Foundation of peer cert validation and chain building.
- **Risks:** CA list for client-cert requests is separate (not auto-derived); stale/expired duplicates can cause surprising failures due to first-match behavior.
- **Study notes:** Understand CAfile-first then CApath lookup ordering and lazy directory lookups.

### `sources/security/openssl/doc/man3/SSL_CTX_new.pod`
- **Purpose:** Create/refcount SSL context with chosen TLS/DTLS method and optional libctx/propq.
- **Important symbols/config:** `SSL_CTX_new_ex`, `SSL_CTX_new`, `SSL_CTX_up_ref`, `TLS_*_method`, `DTLS_*_method`.
- **Dependencies:** `<openssl/ssl.h>`, provider algorithm fetching via `OSSL_LIB_CTX`.
- **Integration role:** Root object for all SSL session configs and inheritance.
- **Risks:** Mutating `SSL_CTX` after creating `SSL` objects or across threads is unsafe; legacy method names deprecated/removed.
- **Study notes:** Use version-flexible methods and set min/max protocol explicitly.

### `sources/security/openssl/doc/man3/SSL_CTX_sess_number.pod`
- **Purpose:** Read internal session cache and handshake/resumption counters.
- **Important symbols/config:** `SSL_CTX_sess_*` statistics getters.
- **Dependencies:** `<openssl/ssl.h>`, cache mode/resumption mechanisms.
- **Integration role:** Operational telemetry for session behavior.
- **Risks:** Metrics are context-local and interpretation depends on client/server mode.
- **Study notes:** Distinguish cache misses vs timeouts vs external cache hits.

### `sources/security/openssl/doc/man3/SSL_CTX_sess_set_cache_size.pod`
- **Purpose:** Set/get internal session cache size hint.
- **Important symbols/config:** `SSL_CTX_sess_set_cache_size`, `SSL_CTX_sess_get_cache_size`; `0` means unlimited.
- **Dependencies:** `<openssl/ssl.h>`, session flush behavior.
- **Integration role:** Memory/performance tuning for resumption.
- **Risks:** Limit is a hint; shrinking cache purges old sessions opportunistically, not synchronized with expiry.
- **Study notes:** Pair tuning with explicit flush strategy.

### `sources/security/openssl/doc/man3/SSL_CTX_sess_set_get_cb.pod`
- **Purpose:** Register callbacks for external server-side session caching.
- **Important symbols/config:** `*_set_new_cb`, `*_set_remove_cb`, `*_set_get_cb` and getters.
- **Dependencies:** `<openssl/ssl.h>`, `SSL_SESSION` refcounting, cache modes.
- **Integration role:** Synchronization bridge between internal cache events and external stores.
- **Risks:** Refcount ownership in callbacks is subtle; TLS 1.3 can emit multiple `new_session_cb` events post-handshake.
- **Study notes:** Enforce one-time TLS1.3 resumption policy by removing reused sessions if desired.

### `sources/security/openssl/doc/man3/SSL_CTX_sessions.pod`
- **Purpose:** Expose internal session cache lhash handle.
- **Important symbols/config:** `SSL_CTX_sessions`.
- **Dependencies:** `<openssl/ssl.h>`, `LHASH(SSL_SESSION)`.
- **Integration role:** Read/search internal cache data.
- **Risks:** Must not mutate hash directly; linked-list invariants maintained separately.
- **Study notes:** Use official add/remove APIs for modifications.

### `sources/security/openssl/doc/man3/SSL_CTX_set0_CA_list.pod`
- **Purpose:** Manage CA-name lists sent between peers (client-CA and generic CA-list APIs).
- **Important symbols/config:** `set/get/add` variants for `SSL_CTX`/`SSL`, plus peer CA list retrieval.
- **Dependencies:** `<openssl/ssl.h>`, `STACK_OF(X509_NAME)`, TLS 1.3 `certificate_authorities` extension behavior.
- **Integration role:** Controls acceptable CA hints in certificate request flows.
- **Risks:** Setting client-side CA list has privacy/performance implications; does not establish trust by itself.
- **Study notes:** Distinguish CA-name hints from trust anchors loaded via verify locations.

### `sources/security/openssl/doc/man3/SSL_CTX_set1_cert_comp_preference.pod`
- **Purpose:** Configure TLS 1.3 certificate compression preferences and pre-compressed cert data.
- **Important symbols/config:** preference setters, compress/get/set precompressed cert APIs; algs `brotli/zlib/zstd`.
- **Dependencies:** `<openssl/ssl.h>`, RFC 8879, server certificate context.
- **Integration role:** Handshake bandwidth/latency optimization for cert transmission.
- **Risks:** Server-only for precompression APIs; doc inconsistency around `len` wording (elements vs bytes); disabled via TX/RX options.
- **Study notes:** Client certs are compressed on-demand (cannot be precompressed).

### `sources/security/openssl/doc/man3/SSL_CTX_set1_curves.pod`
- **Purpose:** Configure/query supported TLS groups (formerly curves), including tuple/keyshare syntax.
- **Important symbols/config:** `*_set1_groups(_list)`, `SSL_get_shared_group`, `SSL_get_negotiated_group`, `SSL_CTX_get0_implemented_groups`; legacy `*_curves*` synonyms.
- **Dependencies:** `<openssl/ssl.h>`, IANA group registry, TLS1.3 keyshare/HRR mechanics, provider-added groups.
- **Integration role:** Critical policy control for key exchange strength, interoperability, and PQ/hybrid adoption.
- **Risks:** NID-list API can be unsafe with mixed-strength/provider groups; tuple semantics are complex; bad keyshare choices can increase HRR/latency.
- **Study notes:** Prefer list syntax for precise ordering, optional groups (`?`), removals (`-`), and keyshare markers (`*`).

### `sources/security/openssl/doc/man3/SSL_CTX_set1_sigalgs.pod`
- **Purpose:** Set supported signature algorithms for handshake and client-auth.
- **Important symbols/config:** `*_set1_sigalgs(_list)`, `*_set1_client_sigalgs(_list)`; list supports `algorithm+hash` or TLS1.3 scheme names.
- **Dependencies:** `<openssl/ssl.h>`, provider capabilities/security level constraints.
- **Integration role:** Shapes negotiated signature schemes and cert-request behavior.
- **Risks:** Unsupported/weak algorithms filtered by security level; integer-pair API is error-prone.
- **Study notes:** Use list form with `?` for optional algorithms across variable provider environments.

### `sources/security/openssl/doc/man3/SSL_CTX_set1_verify_cert_store.pod`
- **Purpose:** Set/get dedicated verify-store and chain-store on `SSL_CTX`/`SSL`.
- **Important symbols/config:** `set0/set1/get0` for verify and chain stores.
- **Dependencies:** `<openssl/ssl.h>`, `X509_STORE`, chain-building logic.
- **Integration role:** Fine-grained trust/path-building separation beyond single shared cert store.
- **Risks:** Ownership/refcount semantics differ (`0` vs `1`); SSL instances copy parent pointers at `SSL_new`.
- **Study notes:** Useful when you need different stores for peer validation vs outbound chain assembly.

### `sources/security/openssl/doc/man3/SSL_CTX_set_alpn_select_cb.pod`
- **Purpose:** Configure ALPN/NPN advertisement, selection, and result inspection.
- **Important symbols/config:** `SSL_CTX_set_alpn_protos`, `SSL_CTX_set_alpn_select_cb`, `SSL_select_next_proto`, getters for negotiated protocol.
- **Dependencies:** `<openssl/ssl.h>`, protocol-list wire format, SNI callback ordering.
- **Integration role:** Application protocol negotiation (HTTP/2, etc.) in handshake.
- **Risks:** `set_alpn_protos` returns 0 on success (inverted convention); malformed protocol-list format causes failures; NPN not usable for QUIC.
- **Study notes:** ALPN callback should ignore selected output on NO_OVERLAP and return fatal/noack appropriately.

### `sources/security/openssl/doc/man3/SSL_CTX_set_cert_cb.pod`
- **Purpose:** Dynamic certificate selection callback during handshake.
- **Important symbols/config:** `SSL_CTX_set_cert_cb`, `SSL_set_cert_cb`; callback return contract (`1/0/<0`).
- **Dependencies:** `<openssl/ssl.h>`, cert/key setters, chain APIs.
- **Integration role:** Late-binding cert logic based on handshake parameters.
- **Risks:** Callback always runs; returning negative requires stateful retry handling; sanity checks may reject selected chain.
- **Study notes:** Preferred over older client-cert callback for flexible server/client certificate selection logic.

### `sources/security/openssl/doc/man3/SSL_CTX_set_cert_store.pod`
- **Purpose:** Replace/get `SSL_CTX` certificate verification store.
- **Important symbols/config:** `SSL_CTX_set_cert_store` (takes ownership), `SSL_CTX_set1_cert_store` (up-ref), `SSL_CTX_get_cert_store`.
- **Dependencies:** `<openssl/ssl.h>`, `X509_STORE`.
- **Integration role:** Core trust store injection and advanced X509 store customization.
- **Risks:** Wrong setter choice can cause double-free or leaks; shared store use requires `set1`.
- **Study notes:** Prefer `SSL_CTX_load_verify_locations` unless you need custom X509_STORE behavior.

### `sources/security/openssl/doc/man3/SSL_CTX_set_cert_verify_callback.pod`
- **Purpose:** Override default peer certificate verification procedure.
- **Important symbols/config:** `SSL_CTX_set_cert_verify_callback`; callback with `X509_STORE_CTX`.
- **Dependencies:** `<openssl/ssl.h>`, `X509_verify_cert`, `SSL_set_retry_verify`, verify mode.
- **Integration role:** Full custom verification control path.
- **Risks:** Easy to create insecure acceptance logic; must set coherent `X509_STORE_CTX` error state; behavior differs with `SSL_VERIFY_NONE`.
- **Study notes:** Prefer standard verify callback (`SSL_CTX_set_verify`) unless full replacement is truly required.

### `sources/security/openssl/doc/man3/SSL_CTX_set_cipher_list.pod`
- **Purpose:** Configure TLS≤1.2 cipher list and TLS1.3 ciphersuites.
- **Important symbols/config:** `SSL_CTX_set_cipher_list`, `SSL_CTX_set_ciphersuites`, per-SSL variants, defaults getters.
- **Dependencies:** `<openssl/ssl.h>`, cipher-string grammar (`openssl-ciphers(1)`), cert/key/DH prerequisites.
- **Integration role:** Central handshake cryptographic policy.
- **Risks:** Unknown entries silently ignored unless nothing remains; server-side usable set depends on loaded certs/params; case sensitivity changes in OpenSSL 4.0.
- **Study notes:** Manage TLS1.2 and TLS1.3 policies separately and verify effective shared ciphers at runtime.

### `sources/security/openssl/doc/man3/SSL_CTX_set_client_cert_cb.pod`
- **Purpose:** Legacy client certificate callback when server requests cert and none pre-set.
- **Important symbols/config:** `SSL_CTX_set_client_cert_cb`, getter; callback may return cert/key or suspend.
- **Dependencies:** `<openssl/ssl.h>`, `SSL_use_certificate`/`SSL_use_PrivateKey`.
- **Integration role:** Older interactive/dynamic client-auth mechanism.
- **Risks:** Can’t return full chain cleanly; installed cert persists on SSL object across `SSL_clear`; requires object recreation for reset.
- **Study notes:** Marked as largely broken/superseded by newer cert callback model.

### `sources/security/openssl/doc/man3/SSL_CTX_set_client_hello_cb.pod`
- **Purpose:** Early server-side ClientHello inspection and policy adjustment callback.
- **Important symbols/config:** `SSL_CTX_set_client_hello_cb`, `SSL_client_hello_get0_*`, extension enumeration APIs; `SSL_client_hello_isv2` deprecated (always 0 in 4.0+).
- **Dependencies:** Handshake state, SNI interactions, extension parsing utilities.
- **Integration role:** Earliest decision point for cert/context/protocol/cipher routing.
- **Risks:** Must handle retry semantics carefully (`SSL_ERROR_WANT_CLIENT_HELLO_CB`); raw field APIs vs recognized-extension APIs differ; ECH affects visible ClientHello (inner vs outer).
- **Study notes:** Prefer this over servername callback for predictable ordering and richer input context.

