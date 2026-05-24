# Research: sources/security/openssl/ssl/t1_trce.c

Source group: `group-027065-8e8427b4569c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/openssl/ssl/t1_lib.c`

**Purpose**
- Core TLS/DTLS policy and plumbing file for SSL: protocol method tables, group/sigalgs loading, negotiation checks, cert-chain suitability checks, ticket decrypt path, cipher/sig filtering, and several public API helpers.
- Acts as the decision engine for “is this crypto choice allowed/usable now?” across versions (TLS 1.0–1.3, DTLS) and modes (Suite B, QUIC constraints, legacy compatibility).

**Important symbols / configuration**
- Protocol method vtables: `TLSv1_enc_data`, `TLSv1_1_enc_data`, `TLSv1_2_enc_data`, `TLSv1_3_enc_data`.
- Group defaults and pseudo-groups:
  - `TLS_DEFAULT_GROUP_LIST` includes hybrid/PQ groups (e.g., `X25519MLKEM768`) and classical fallbacks.
  - `DEFAULT_GROUP_NAME`, `SUITE_B_GROUP_NAME`, tuple/prefix grammar (`?`, `*`, `-`, `/`, `:`) parsed by `tls1_set_groups_list()`.
- Provider capability loaders:
  - `ssl_load_groups()` via `"TLS-GROUP"` and `add_provider_groups()`.
  - `ssl_load_sigalgs()` via `"TLS-SIGALG"` and `add_provider_sigalgs()`.
- Signature algorithm machinery:
  - Built-in tables: `tls12_sigalgs`, `sigalg_lookup_tbl`, `legacy_rsa_sigalg`, `tls_default_sigalg`.
  - Runtime cache: `ssl_setup_sigalgs()` builds `ctx->sigalg_lookup_cache` + `ctx->tls12_sigalgs`.
- Negotiation/validation hotspots:
  - Group selection: `tls1_shared_group()`, `tls_valid_group()`, `tls_group_allowed()`.
  - Peer signature checks: `tls12_check_peer_sigalg()`.
  - Certificate suitability: `tls1_check_chain()`, `tls_choose_sigalg()`, `find_sig_alg()`.
- Session tickets:
  - `tls_get_ticket_from_client()`, `tls_decrypt_ticket()`, callback hooks and renew logic.
- Security gates:
  - `tls12_sigalg_allowed()`, `ssl_set_sig_mask()`, `ssl_cipher_disabled()`, `ssl_security_cert_chain()`.

**Dependencies**
- Heavy use of OpenSSL core/provider APIs: `OSSL_PROVIDER_get_capabilities`, `EVP_KEYMGMT_fetch`, `EVP_PKEY_*`, `EVP_MD_*`, `OBJ_*`, `CONF_parse_list`.
- Coupled to SSL internal structs (`SSL_CONNECTION`, `SSL_CTX`, `CERT`, `SSL_SESSION`) and security callback infrastructure (`ssl_security`, `ssl_ctx_security`).
- Integrates with QUIC path (`SSL_IS_QUIC_INT_HANDSHAKE`) and TLS ticket callbacks (`ticket_key_evp_cb`, `decrypt_ticket_cb`).

**Integration role**
- Sits between parsed handshake inputs and final cryptographic choices.
- Converts provider-declared capabilities into runtime-usable TLS group/sigalg catalogs.
- Enforces protocol-version, policy, and key/certificate constraints before any signature/cipher/group is accepted.
- Provides API-level observability/configuration (`SSL_get_sigalgs`, `SSL_set_tlsext_max_fragment_length`, etc.).

**Risks**
- Complexity risk: many cross-cutting conditionals (TLS version, DTLS, Suite B, legacy behavior, provider availability) can cause subtle regressions.
- Parsing/state risk in group-list grammar (`gid_cb`/`tuple_cb`): tuple/keyshare/remove interactions are intricate.
- Provider nondeterminism caveat is explicitly acknowledged when matching fetched keymgmt provider in `add_provider_sigalgs()`.
- Security compatibility edge cases:
  - Legacy fallback paths (SHA1/PKCS1/DSA/GOST) coexist with TLS 1.3 restrictions.
  - Ticket decryption has multiple callback modes; misuse can alter renewal/acceptance semantics.
- Memory-management sensitivity: many dynamic arrays and ownership transfers across context fields.

**Study notes**
- Read in this order: provider loading (`ssl_load_groups/sigalgs`) → cache setup (`ssl_setup_sigalgs`) → negotiation (`tls1_set_shared_sigalgs`, `tls12_check_peer_sigalg`, `tls_choose_sigalg`) → cert validation (`tls1_check_chain`) → ticket flow.
- Track version gates carefully (`SSL_CONNECTION_IS_TLS13`, DTLS version comparisons) since behavior frequently branches there.
- For debugging negotiation failures, correlate `SSLfatal(...WRONG_SIGNATURE_TYPE/NO_SHARED_SIGNATURE_ALGORITHMS/WRONG_CURVE)` sites with `tls12_sigalg_allowed()` and `tls_group_allowed()` decisions.

---

### FILE: `sources/security/openssl/ssl/t1_trce.c`

**Purpose**
- Human-readable TLS/DTLS packet tracing/decoder used by `SSL_trace()`.
- Decodes record headers, handshake messages, extensions, ciphers/groups/sigalgs, and selected cert/key-exchange payload details into BIO output.

**Important symbols / configuration**
- Lookup tables map numeric codes to names:
  - Versions, content types, handshake types, ciphers (`ssl_ciphers_tbl`), extensions (`ssl_exts_tbl`), groups (`ssl_groups_tbl`), sigalgs (`ssl_sigalg_tbl`), cert types, etc.
- Core printers:
  - `ssl_print_handshake()`, `ssl_print_extension()`, `ssl_print_client_hello()`, `ssl_print_server_hello()`, `ssl_print_certificates()`, `ssl_print_ticket()`.
- Entry point:
  - `SSL_trace(int write_p, int version, int content_type, ...)`.
- QUIC integration:
  - If QUIC trace handler can decode, it short-circuits; otherwise falls back to TLS trace handling.

**Dependencies**
- Internal SSL structures/macros (`SSL_CONNECTION`, handshake constants).
- BIO output APIs, ASN.1/X509 parse/print helpers, optional compression backends (`zlib`, `brotli`, `zstd`) for compressed cert tracing.
- `internal/quic_trace.h` for QUIC-specific handling.

**Integration role**
- Diagnostic/observability layer only; does not drive handshake logic.
- Mirrors wire-format parsing structure of TLS/DTLS records/extensions to aid debugging interop and protocol failures.
- Useful companion to `t1_lib.c` when investigating why negotiation selected/rejected algorithms.

**Risks**
- Table staleness risk: new IANA values may print as `UNKNOWN` until table updates.
- Parser strictness: many length checks return parse failure; malformed or newer structures may truncate trace usefulness.
- Potentially sensitive logging: certificates, key exchange blobs, and ticket bytes are printed in trace output.

**Study notes**
- Start from `SSL_trace()` switch on `content_type`, then follow `ssl_print_handshake()` dispatch per handshake message type.
- For extension debugging, focus on `ssl_print_extension()` branches for `supported_groups`, `signature_algorithms`, `key_share`, `supported_versions`.
- Compare trace codepoints with negotiation tables in `t1_lib.c` to explain “advertised vs accepted” outcomes.

