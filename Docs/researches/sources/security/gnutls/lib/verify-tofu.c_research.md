# Research: sources/security/gnutls/lib/verify-tofu.c

Source group: `group-026632-48a0894de868`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/lib/verify-tofu.c`
- **Purpose**: Implements TOFU-style stored public key verification/storage for GnuTLS, including default file-backed `known_hosts` handling and pluggable trust DB callbacks.
- **Important symbols/config**:
  - `struct gnutls_tdb_int` with function pointers: `store`, `cstore`, `verify`.
  - Public APIs: `gnutls_verify_stored_pubkey()`, `gnutls_store_pubkey()`, `gnutls_store_commitment()`, `gnutls_tdb_init()/deinit()`, setter APIs for callbacks.
  - Default backend format lines: `|g0|host|service|expiration|base64_spki` and `|c0|...|hash_algo|hex_hash`.
  - Default file path resolution via `find_config_file()` and config path helpers.
- **Dependencies**:
  - X.509/raw key extraction: `_gnutls_x509_raw_crt_to_raw_pubkey`.
  - Hash/base64 utilities (`_gnutls_hash_fast`, `_gnutls_bin2hex`, nettle `base64_encode_raw`).
  - GnuTLS error/assert/log/memory/locking helpers.
- **Integration role**: Bridges certificate/raw public key material to persistent trust decisions (TOFU pinning) and supports alternate storage engines through callback injection.
- **Risks**:
  - Parsing is delimiter-driven (`strtok_r`, `|`); malformed lines are treated as parse errors and may be noisy.
  - `gnutls_store_commitment()` note says default backend is not thread-safe; `store_pubkey()` uses mutex, `store_commitment()` does not.
  - Verification collapses many backend errors to `GNUTLS_E_NO_CERTIFICATE_FOUND` except mismatch, potentially hiding I/O/parse issues upstream.
- **Study notes**:
  - Host/service wildcard behavior (`*`) is central.
  - Expiration is enforced at read time.
  - Certificate type switch (`GNUTLS_CRT_X509` vs `GNUTLS_CRT_RAWPK`) is repeated across store/verify paths and must stay consistent.

### `sources/security/gnutls/lib/vko.c`
- **Purpose**: Implements GOST VKO-based key transport wrapping/unwrapping logic, separated from TLS core for reuse.
- **Important symbols/config**:
  - `_gnutls_gost_vko_key()`: derives KEK from peer/pub params + UKM, then hashes to final KEK.
  - `_gnutls_gost_keytrans_encrypt()` and `_gnutls_gost_keytrans_decrypt()`.
  - Digest selection: `GNUTLS_DIG_GOSTR_94` for `GNUTLS_PK_GOST_01`, otherwise `GNUTLS_DIG_STREEBOG_256`.
  - ASN.1 structure: `GNUTLS.GostR3410-KeyTransport`.
- **Dependencies**:
  - PK/nonce derivation and GOST wrap/unwrap internals.
  - libtasn1 ASN.1 create/read/write/DER encode/decode.
  - X.509 helper writers/readers for ASN fields and public key params.
- **Integration role**: Provides cryptographic packet construction/parsing for GOST key transport messages consumed by higher-level protocol flows.
- **Risks**:
  - Strict parameter matching (`algo`, `gost_params`, `curve`, OID) can reject cross-parameter inputs; correct but interoperability-sensitive.
  - UKM equality check is mandatory; mismatch yields decryption failure.
  - Careful cleanup is required across many failure branches (mostly handled).
- **Study notes**:
  - `maskKey` is written as empty (`zero_data`), which matches expected structure usage here.
  - Decrypt path reconstructs sender ephemeral public params from ASN and re-derives KEK before unwrap.

### `sources/security/gnutls/lib/vko.h`
- **Purpose**: Internal header exposing GOST key transport encrypt/decrypt entry points.
- **Important symbols/config**:
  - Declarations for `_gnutls_gost_keytrans_encrypt()` and `_gnutls_gost_keytrans_decrypt()`.
- **Dependencies**: Relies on GnuTLS internal types (`gnutls_pk_params_st`, `gnutls_datum_t`) from including translation units.
- **Integration role**: Thin linkage contract between VKO implementation and callers in the library.
- **Risks**:
  - Minimal interface: correctness depends on caller-provided key params/UKM consistency.
- **Study notes**:
  - No policy/config here; all behavior is in `vko.c`.

### `sources/security/gnutls/lib/x509.h`
- **Purpose**: Internal X.509-related declarations and PEM marker macros shared across lib code.
- **Important symbols/config**:
  - `_gnutls_x509_cert_verify_peers()` and `_gnutls_x509_raw_privkey_to_gkey()` prototypes.
  - PEM token macros: certificate, OCSP response, CRL separators.
- **Dependencies**: Includes `libtasn1.h`; depends on broader GnuTLS internal type universe.
- **Integration role**: Central lightweight header for cross-file X.509 utility access and common PEM constants.
- **Risks**:
  - Macro string constants must remain aligned with parser expectations elsewhere.
- **Study notes**:
  - `PEM_CERT_SEP2` (`BEGIN X509 CERTIFICATE`) indicates compatibility with legacy PEM label variants.

### `sources/security/gnutls/lib/x509_b64.c`
- **Purpose**: Implements base64 and PEM-armoring encode/decode helpers plus public API wrappers.
- **Important symbols/config**:
  - Core internals: `_gnutls_fbase64_encode()`, `_gnutls_fbase64_decode()`, `_gnutls_base64_decode()`.
  - Public APIs: `gnutls_pem_base64_encode/decode`, `...encode2/decode2`, `gnutls_base64_encode2/decode2`.
  - Uses size macros (`B64FSIZE`, `BASE64_ENCODE_RAW_LENGTH`, `BASE64_DECODE_LENGTH`) and `INCR` bounds-check macro.
- **Dependencies**:
  - Nettle base64 codec (`base64_encode_raw`, decode ctx/update/final).
  - GnuTLS memory/error/string helpers and mem search helper (`memmem`).
- **Integration role**: Shared encoding/decoding substrate used by certificate/key import/export and PEM parsing paths.
- **Risks**:
  - Header/footer search is substring-based; malformed mixed-content inputs may fail with generic decode/header errors.
  - `cpydata()` strips whitespace and stops on `-`; behavior is intentional for PEM body extraction but may surprise for non-PEM payloads.
  - Zero-length decoded payloads are mostly treated as errors (except explicit `data_size==0` case in raw decoder).
- **Study notes**:
  - Encodes in 48-byte chunks (64 base64 chars/line), consistent with PEM line conventions.
  - API variants split between caller-provided buffer sizing and auto-allocation semantics.

### `sources/security/gnutls/lib/x509_b64.h`
- **Purpose**: Internal header for base64/PEM helper declarations and sizing macros.
- **Important symbols/config**:
  - Function prototypes for `_gnutls_fbase64_encode`, `_gnutls_fbase64_decode`, `_gnutls_base64_decode`.
  - `B64SIZE(data_size)` and `B64FSIZE(hsize, dsize)` macro formulas for allocation planning.
- **Dependencies**: Uses `gnutls_datum_t`, `uint8_t`, `size_t` from including context.
- **Integration role**: Compile-time contract and shared sizing math used by `x509_b64.c` and potential internal callers.
- **Risks**:
  - Macro arithmetic assumptions must match actual encoder chunk/newline behavior to avoid under/overallocation bugs.
- **Study notes**:
  - `B64FSIZE` explicitly accounts for header/footer and newline insertion, so callers should prefer it over ad-hoc sizing.

