# Research: sources/security/gnutls/extra/includes/gnutls/openssl.h

Source group: `group-026541-b513b22229a0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/gnutls/extra/includes/gnutls/openssl.h`

**Purpose**
- Declares GnuTLS “extra” OpenSSL-compatibility API surface for legacy code expecting OpenSSL-style types/functions.
- Explicitly warns compatibility is limited and recommends native GnuTLS APIs for new programs.
- Acts as a shim header: mostly type aliases, constants, macros, and function prototypes (no implementation here).

**Important symbols / configuration**
- Version identity macros: `OPENSSL_VERSION_NUMBER`, `SSLEAY_VERSION_NUMBER`, `OPENSSL_VERSION_TEXT` (mapped to GnuTLS version text).
- Legacy X.509 DN buffer constants and struct: `gnutls_x509_dn` with fixed-size fields (`common_name`, `country`, etc.).
- OpenSSL-like status/error/option macros: `SSL_ERROR_*`, `SSL_VERIFY_NONE`, `SSL_OP_ALL`, `SSL_OP_NO_TLSv1`, `SSL_MODE_*`.
- Type bridges:
  - `X509_NAME -> gnutls_x509_dn`
  - `X509 -> gnutls_datum_t`
  - `SSL`, `SSL_CTX`, `SSL_METHOD`, `SSL_CIPHER`, `BIO`, `X509_STORE_CTX`
- Core state structures:
  - `SSL_CTX` stores cert/key file settings, verify callback/mode, options.
  - `SSL` wraps `gnutls_session_t`, credentials, ciphersuite info, fd transport pointers, verify fields, error/state.
- API families declared:
  - Init/config: `SSL_library_init`, `SSL_CTX_*`
  - Session I/O/lifecycle: `SSL_new/free/connect/accept/read/write/shutdown/get_error`
  - Cipher/query helpers: `SSL_get_current_cipher`, `SSL_CIPHER_*`
  - X509 helpers: `X509_get_subject_name`, `X509_NAME_oneline`, etc.
  - RAND + digests: `RAND_*`, `MD5_*`, `RIPEMD160_*`

**Dependencies**
- Direct include: `<gnutls/gnutls.h>`.
- Relies on many GnuTLS core types (`gnutls_session_t`, `gnutls_datum_t`, protocol/cipher/mac enums, transport pointers, credentials).

**Integration role**
- Interface layer for source compatibility when porting/building software written for OpenSSL APIs against GnuTLS-extra.
- Likely consumed by C code that includes `gnutls/openssl.h` and links against corresponding compatibility implementation units.

**Risks / caveats**
- Header-level warning: error functions are “not currently thread-safe”.
- Security/modernity risk: exposes legacy method names (`SSLv3_*`, `SSLv23_*`) and compatibility options that may not reflect modern TLS best practice.
- Semantic mismatch risk: OpenSSL types are lossy/remapped (`X509` as `gnutls_datum_t`), so behavior may differ from real OpenSSL.
- Fixed-size DN buffers risk truncation/format assumptions.
- Compatibility incompleteness: declared surface is partial; unsupported OpenSSL features can break consumers.

**Study notes**
- Treat this as ABI/API façade, not cryptographic implementation.
- To understand runtime behavior, inspect corresponding `.c` compatibility implementations for:
  - verify callback invocation semantics,
  - error code translation,
  - TLS method-to-priority mapping,
  - ownership/lifetime of returned `X509`/datum buffers.

