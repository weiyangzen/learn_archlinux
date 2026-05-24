# Research: sources/security/openssl/crypto/cmp/cmp_protect.c

Source group: `group-026843-b8f3c0dbe38a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/crypto/cmp/build.info`
- **Purpose:** Build manifest for CMP sources into `libcrypto`.
- **Important symbols/configuration:** `LIBS=../../libcrypto`; `$OPENSSLSRC` lists CMP translation units; `IF[{- !$disabled{'http'} -}]` conditionally adds `cmp_http.c`.
- **Dependencies:** OpenSSL build-system variables/macros; global `http` feature toggle.
- **Integration role:** Controls whether HTTP transport support is compiled into CMP client path.
- **Risks:** Feature skew if `http` is disabled (CMP still builds, but default HTTP transfer callback path is unavailable).
- **Study notes:** This file is the module boundary map; use it first to see optional vs always-on CMP components.

### `sources/security/openssl/crypto/cmp/cmp_asn.c`
- **Purpose:** ASN.1 model/codec layer for CMP (RFC 9810 structures) plus helper constructors/accessors.
- **Important symbols/configuration:** Large `ASN1_SEQUENCE/CHOICE/ITEM_TEMPLATE` set for `OSSL_CMP_MSG`, `OSSL_CMP_PKIBODY`, ITAVs, polling, cert response/revocation structures; helper APIs like `OSSL_CMP_ITAV_*`, `OSSL_CMP_ATAV_*`, `OSSL_CMP_CRLSTATUS_*`; `ossl_cmp_msg_cb` for libctx/propq duplication/free hooks.
- **Dependencies:** OpenSSL ASN.1 framework (`asn1t.h`), CRMF internals (`internal/crmf.h`), X509/CRL/general-name APIs, CMP error raising.
- **Integration role:** Canonical encoding/decoding and memory ownership semantics for all higher CMP layers (`cmp_msg`, `cmp_client`, `cmp_genm`, verification/protection code).
- **Risks:** Ownership-sensitive “set0/new0” APIs can cause leaks/double-free if misused; ITAV type/OID mismatches are runtime-checked, not compile-time; CRL status derivation has many fallback branches and extension assumptions.
- **Study notes:** This is the schema truth source. Read together with `cmp_local.h` type unions to understand how each `infoType` maps into `infoValue` members.

### `sources/security/openssl/crypto/cmp/cmp_client.c`
- **Purpose:** CMP client session engine: send/receive, response validation flow, polling, cert enrollment, revocation, and GENM execution.
- **Important symbols/configuration:** Core flow functions `send_receive_check`, `poll_for_response`, `cert_response`, `OSSL_CMP_try_certreq`, `OSSL_CMP_exec_certreq`, `OSSL_CMP_exec_RR_ses`, `OSSL_CMP_exec_GENM_ses`; policy toggle `ctx->unprotectedErrors`; timeout handling via `msg_timeout/total_timeout/end_time`.
- **Dependencies:** Context state (`cmp_ctx`), message builders/parsers (`cmp_msg`), message verification (`ossl_cmp_msg_check_update`), header nonce logic, HTTP/custom transfer callbacks, X509 chain validation.
- **Integration role:** Main orchestrator binding construction, transport, verification, and state updates (`ctx->status`, `newCert`, `caPubs`, `extraCertsIn`).
- **Risks:** Complex state machine around waiting/polling and nonce continuity; strict single-response assumptions (`multiple responses not supported`); optional acceptance of unprotected negative responses is a security interoperability tradeoff.
- **Study notes:** Trace status transitions (`request` → `checking_response` → accepted/rejected/waiting). Polling behavior differs between “sleeping” (`exec`) and non-blocking (`try`) paths.

### `sources/security/openssl/crypto/cmp/cmp_ctx.c`
- **Purpose:** Lifecycle and option/state management for `OSSL_CMP_CTX`.
- **Important symbols/configuration:** Constructor/destructor/reinit (`OSSL_CMP_CTX_new/free/reinit`); macro-generated getters/setters; option switch in `OSSL_CMP_CTX_set_option/get_option`; defaults (PBM params, digest, timeouts, keepalive, status).
- **Dependencies:** `cmp_local.h` struct layout, EVP fetch (`EVP_MD_fetch`), X509 store/chain utilities, HTTP teardown callbacks, OpenSSL trace logging.
- **Integration role:** Shared mutable control plane for all CMP operations: transport config, trust/auth material, enrollment template inputs, and response outputs.
- **Risks:** Many set0/set1 ownership APIs require caller discipline; invalid option values are runtime errors; reusing dirty context without `reinit` can produce protocol/state bugs.
- **Study notes:** This file is the authoritative map of defaults and tunables; compare field comments in `cmp_local.h` with `set_option` branches for behavioral impact.

### `sources/security/openssl/crypto/cmp/cmp_err.c`
- **Purpose:** Generated CMP reason-code string table and loader.
- **Important symbols/configuration:** `CMP_str_reasons[]`; `ossl_err_load_CMP_strings()`.
- **Dependencies:** OpenSSL ERR subsystem, `cmperr.h`, build flags `OPENSSL_NO_CMP`/`OPENSSL_NO_ERR`.
- **Integration role:** Human-readable diagnostics for all CMP `ERR_raise` paths across module files.
- **Risks:** Generated file (`mkerr.pl`) should not be hand-edited; stale generation could desync codes and messages.
- **Study notes:** Useful index of expected failure modes; aligns directly with many checks in `cmp_client`, `cmp_msg`, `cmp_protect`, `cmp_genm`.

### `sources/security/openssl/crypto/cmp/cmp_genm.c`
- **Purpose:** High-level General Message (GENM/GENP) client helpers for CA certs, root CA key update, CRL updates, and cert request template retrieval.
- **Important symbols/configuration:** `get_genm_itav` (single ITAV request/response selection), `OSSL_CMP_get1_caCerts`, `OSSL_CMP_get1_rootCaKeyUpdate`, `OSSL_CMP_get1_crlUpdate`, `OSSL_CMP_get1_certReqTemplate`; custom self-signed verification path (`verify_ss_cert`, `selfsigned_verify_cb`).
- **Dependencies:** CMP session executor (`OSSL_CMP_exec_GENM_ses`), ITAV helpers (`cmp_asn`), X509 verify/store APIs, trusted-store verify params.
- **Integration role:** Convenience API surface over raw GENM traffic plus semantic validation of returned artifacts.
- **Risks:** Strict assumptions on GENP shape (e.g., expecting single CRL); context must be “clean” (`status == unspecified`) before use; root CA key update validation is subtle and security-critical.
- **Study notes:** This file is policy-heavy versus plain transport. It adds validation beyond ASN.1 decode, especially around certificate time/CA-ness and trust chaining.

### `sources/security/openssl/crypto/cmp/cmp_hdr.c`
- **Purpose:** PKIHeader construction and helpers (version, sender/recipient, time, transaction ID, nonces, freeText, generalInfo).
- **Important symbols/configuration:** `ossl_cmp_hdr_init`, `ossl_cmp_hdr_set_transactionID`, nonce/random generation (`OSSL_CMP_TRANSACTIONID_LENGTH`, `OSSL_CMP_SENDERNONCE_LENGTH`), implicit confirm setters/checkers.
- **Dependencies:** CMP context fields (certs, recipient/issuer, cached nonces), ASN.1/X509 name helpers, `RAND_bytes_ex`.
- **Integration role:** Normalizes header fields for all outgoing messages and maintains anti-replay linkage via sender/recipient nonce handling.
- **Risks:** Sender identity can be NULL-DN; must pair with senderKID/protection logic in `cmp_protect`; random generation failure blocks message creation.
- **Study notes:** Header population fallback chain (recipient/sender derivation) directly affects interoperability with various CA deployments.

### `sources/security/openssl/crypto/cmp/cmp_http.c`
- **Purpose:** Default HTTP(S)-based CMP transfer callback implementation.
- **Important symbols/configuration:** `OSSL_CMP_MSG_http_perform`; content type `application/pkixcmp`; keep-alive policy via `keep_alive()` based on body type and context.
- **Dependencies:** `OSSL_HTTP_transfer`, ASN.1 i2d/d2i BIO helpers, ctx transport/network fields (`server`, `proxy`, `msg_timeout`, `http_cb`, `transfer_cb_arg` bios).
- **Integration role:** Concrete wire transport for `cmp_client` when no custom transfer callback is provided.
- **Risks:** Connection persistence behavior depends on request type and available BIO wiring; wrong TLS/port/path/proxy config yields transfer-layer failures.
- **Study notes:** Reads/writes DER-encoded `OSSL_CMP_MSG` directly; useful for debugging by instrumenting before/after `OSSL_HTTP_transfer`.

### `sources/security/openssl/crypto/cmp/cmp_local.h`
- **Purpose:** Internal CMP module contract: context struct, internal ASN.1 struct definitions, constants, and cross-file function prototypes/macros.
- **Important symbols/configuration:** `struct ossl_cmp_ctx_st` (full session state), PKIBody type IDs (`OSSL_CMP_PKIBODY_*`), request IDs, logging macros, internal APIs across `cmp_*` files.
- **Dependencies:** Public `openssl/cmp.h`, internal X509/cryptlib headers, CRMF-related types.
- **Integration role:** Central coupling point that lets CMP implementation files share internal state and helper interfaces not exposed as public API.
- **Risks:** High coupling; changes here can ripple across all CMP source files. Struct field ownership/semantics are easy to break if edited casually.
- **Study notes:** Treat this as the architecture map. Pair field comments with setter/getter implementations in `cmp_ctx.c` and operational use in `cmp_client.c`.

### `sources/security/openssl/crypto/cmp/cmp_msg.c`
- **Purpose:** CMP message construction, mutation, serialization, and key extraction from responses.
- **Important symbols/configuration:** Core builders `ossl_cmp_msg_create`, `ossl_cmp_certreq_new`, `ossl_cmp_certrep_new`, `ossl_cmp_rr_new`, `ossl_cmp_error_new`, polling/genm builders; body-type string mapping; d2i/i2d read/write helpers; cert extraction `ossl_cmp_certresponse_get1_cert`.
- **Dependencies:** Header init (`cmp_hdr`), message protection (`cmp_protect`), CRMF APIs, optional CMS path for encrypted private-key handling (`OPENSSL_NO_CMS` guard), context options/state.
- **Integration role:** Produces protocol-conformant PKIMessages consumed by client/server logic and transport layer.
- **Risks:** Many branches depend on context consistency (POPO mode, key presence, cert availability); optional CMS support affects key delivery scenarios; strict single-request assumptions.
- **Study notes:** Understand `ossl_cmp_msg_create` first; most higher-level builders compose on top of it and then call `ossl_cmp_msg_protect`.

### `sources/security/openssl/crypto/cmp/cmp_protect.c`
- **Purpose:** Applies CMP message protection (PBMAC or signature) and manages `extraCerts`.
- **Important symbols/configuration:** `ossl_cmp_calc_protection`, `ossl_cmp_msg_protect`, `pbmac_algor`, `ossl_cmp_msg_add_extraCerts`, `ossl_cmp_set_own_chain`; checks for sender identification and cert/key consistency.
- **Dependencies:** CRMF PBM parameter APIs, ASN.1 signing (`ASN1_item_sign_ex`), EVP key/digest behavior, context auth fields (`secretValue`, `cert`, `pkey`, `referenceValue`, `unprotectedSend`).
- **Integration role:** Security-critical step invoked by message builders and update helpers; finalizes header protection fields and cryptographic proof.
- **Risks:** Misconfiguration can silently switch protection mode (PBMAC vs signature vs unprotected); NULL-DN sender without senderKID is rejected; chain-building fallback may reduce conveyed cert context.
- **Study notes:** This file encodes protection policy precedence. Read alongside `cmp_vfy.c` (not in this chunk) for symmetry between protect and verify paths.

