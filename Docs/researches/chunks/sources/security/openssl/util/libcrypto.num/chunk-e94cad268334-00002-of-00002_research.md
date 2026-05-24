## `sources/security/openssl/util/libcrypto.num` (chunk `e94cad268334-00002-of-00002`)

### Purpose
This chunk is the tail of OpenSSL’s `libcrypto` symbol manifest: it enumerates exported API symbols, ordinal IDs, first export version (`4_0_0`, `4_1_0`), and export conditions/tags (`EXIST::FUNCTION:...`).  
It acts as ABI/export-control data rather than implementation code.

### Important symbols and configuration patterns
- Core runtime/context/threading: `OSSL_LIB_CTX_*`, `CRYPTO_THREAD_*`, `CRYPTO_atomic_*`, `OSSL_sleep`.
- Error framework: `ERR_*`, `OSSL_ERR_STATE_*`.
- Certificate Transparency: `CT_POLICY_EVAL_CTX_*`, `SCT_*`, `CTLOG_*`, `CTLOG_STORE_*`.
- OCSP surface: very large `OCSP_*` family including request/response parsing, signing, verification, and ASN.1 codecs.
- PKCS and CMS families: `PKCS12_*`, `PKCS7_*`, `PKCS8_*`, `PKCS5_*`, `CMS_*`.
- X.509/X.509v3: dominant portion (`X509_*`, `X509_CRL_*`, `X509_REQ_*`, `X509_STORE_*`, `X509_VERIFY_PARAM_*`, `X509V3_*`), including object lifecycle, parsing/serialization, chain validation, extension handling.
- Newer/less-common structures: `X509_ACERT_*` and many `OSSL_*` ASN.1 object families.
- 4.1 additions at end with unknown ordinals (`?`): e.g. `CTLOG_STORE_add0_log`, `CRYPTO_atomic_load_ptr`, `EVP_EC_affine2oct`, `OPENSSL_sk_set_copy_thunks`.

### Dependencies / feature gates visible in manifest
- Feature/class tags: `CT`, `OCSP`, `CMS`, `SRP`, `RFC3779`, `SCRYPT`, `UI_CONSOLE`, `MD5`, `STDIO`.
- Platform-conditional export example: `OCSP_crlID_new` vs `OCSP_crlID2_new` split by `!VMS` / `VMS`.
- Compatibility lifecycle tags: `DEPRECATEDIN_1_1_0`, `DEPRECATEDIN_3_0`, `DEPRECATEDIN_3_1`, `DEPRECATEDIN_4_0`, `DEPRECATEDIN_4_1`.

### Integration role
- Defines stable external ABI contract for `libcrypto`.
- Drives linker/export map generation and symbol-number continuity across releases.
- Connects public headers/features to concrete exported symbols and availability conditions.

### Risks
- ABI break risk if ordinals/symbol entries are reordered, removed, or conditionals changed incorrectly.
- Conditional/tag drift can cause platform-specific missing exports or inconsistent builds.
- Deprecations remain exported for compatibility, which increases maintenance and misuse risk.
- Large X.509/OCSP/PKCS attack surface implies review burden for downstream consumers and wrappers.

### Study notes
- Treat entries as API inventory checkpoints by subsystem (CT, OCSP, PKCS, X509, X509V3).
- Track migration pressure from deprecated families (notably legacy key-type-specific and SRP APIs).
- For 4.1 work, focus on tail additions (`?` ordinals) and ensure header declarations, docs, and export scripts stay aligned.
