# Research: sources/security/openssl/crypto/cms/cms_smime.c

Source group: `group-026846-7c171e2bfd01`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/security/openssl/crypto/cms/cms_sd.c`

**Purpose**
- Core SignedData/SignerInfo implementation for CMS: signer creation, digest/signature algorithm selection, signed-attribute handling, final signing, and signature/content verification.
- Bridges legacy ASN.1 method behavior and provider-era EVP APIs (including md-less and post-quantum-capable key types).

**Important symbols and configuration**
- SignedData lifecycle:
  - `cms_get0_signed()`, `cms_signed_data_init()`, `CMS_SignedData_init()`
  - `cms_sd_set_version()` adjusts CMS/SignerInfo versions based on cert/CRL/signer-id/content type rules.
- Signer setup:
  - `CMS_add1_signer()` is the central constructor (key-cert match, signer ID mode, digest selection, attr defaults, CAdES attrs, cert inclusion).
  - `ossl_cms_set1_SignerIdentifier()`, `ossl_cms_SignerIdentifier_*()`.
- Algorithm mapping/control:
  - `cms_sd_asn1_ctrl()` dispatches to RSA-specific control, generic mapping, or legacy `pkey_ctrl`.
  - `cms_generic_sign()` maps digest+pkey to signature OID.
  - `cms_signature_nomd()`, `cms_mdless_signing()` detect keys that sign without external digest framing.
- Digest policy table:
  - `key2data[]` defines per-key defaults/requirements (`md_nid`, `noattr_md_nid`, MUST vs SHOULD) for ED25519/ED448, ML-DSA, SLH-DSA variants.
  - `ossl_cms_adjust_md()` enforces/chooses digest considering `CMS_NOATTR`.
- Signing/verification flow:
  - `cms_SignerInfo_content_sign()`, `ossl_cms_SignedData_final()`, `CMS_SignerInfo_sign()`
  - `CMS_SignerInfo_verify()`, `CMS_SignerInfo_verify_ex()` (attr signature + content/messageDigest checks)
- Capability/metadata helpers:
  - `CMS_add_standard_smimecap()`, `CMS_add_smimecap()`, `CMS_add_simple_smimecap()`
  - CAdES ESS attrs via `ossl_cms_add1_signing_cert*()`.

**Dependencies**
- Heavy EVP/X509/ASN.1/CMS internals: `EVP_MD(_CTX)`, `EVP_PKEY(_CTX)`, `EVP_SIGNATURE`, `X509_ALGOR`, `BIO`, ESS structures.
- Internal CMS/X509 helpers from `cms_local.h`, `crypto/x509.h`, `crypto/ess.h`.
- Relies on provider fetch (`EVP_MD_fetch`, `EVP_SIGNATURE_fetch`) via `CMS_CTX` libctx/propq.

**Integration role**
- This is the SignedData engine used by high-level APIs in `cms_smime.c` (`CMS_sign_ex`, `CMS_verify`, `CMS_final`, etc.).
- Encapsulates algorithm-policy decisions so higher layers mostly orchestrate I/O and trust checks.

**Risks / sharp edges**
- Digest policy complexity: MUST/SHOULD behavior and `CMS_NOATTR` interactions can cause subtle interoperability issues.
- `cms_bio_read()` reads full BIO into memory for some sign/verify paths (large-content memory pressure).
- Mixed legacy/provider control paths (`pkey->ameth->pkey_ctrl` vs EVP fetch paths) increase behavior variance by key type/provider.
- ED448 special-case (`NID_undef` default digest path) intentionally returns failure in some branches; easy to mis-handle in callers.
- Attribute correctness is strict (contentType/messageDigest/signingTime); malformed attrs fail verification.

**Study notes**
- Trace `CMS_add1_signer()` end-to-end first; most policy is concentrated there.
- Then follow finalize path: `ossl_cms_SignedData_final()` → `cms_SignerInfo_content_sign()` → `CMS_SignerInfo_sign()`.
- For verification, separate two layers mentally:
  - Signed attributes signature (`CMS_SignerInfo_verify()`).
  - Content hash/signature check (`CMS_SignerInfo_verify_ex()`).

---

## `sources/security/openssl/crypto/cms/cms_smime.c`

**Purpose**
- High-level CMS S/MIME orchestration API: create/sign/encrypt/compress/decrypt/verify CMS objects and stream content through BIO chains.
- Implements operational flows around lower-level CMS primitives (from `cms_sd.c` and related modules).

**Important symbols and configuration**
- Content streaming/utilities:
  - `cms_get_text_bio()`, `cms_copy_content()`, `do_free_upto()`, `check_content()`
  - `CMS_final()` and `CMS_final_digest()` drive data through `CMS_dataInit()` + `CMS_dataFinal_ex()`.
- Data/digest/encrypted-data wrappers:
  - `CMS_data(_create/_ex)`, `CMS_digest_create(_ex)`, `CMS_digest_verify()`
  - `CMS_EncryptedData_encrypt(_ex)`, `CMS_EncryptedData_decrypt()`
- Signature APIs:
  - `CMS_sign(_ex)`, `CMS_sign_receipt()`, `CMS_verify()`, `CMS_verify_receipt()`
  - Certificate-chain validation helper: `cms_signerinfo_verify_cert()`.
- Envelope decrypt key selection:
  - `CMS_decrypt_set1_pkey(_and_peer)`, `CMS_decrypt_set1_key()`, `CMS_decrypt_set1_password()`
  - KTRI/KARI/KEMRI/PWRI/KEKRI handling, plus anti-oracle timing/error behavior.
- Encrypt API:
  - `CMS_encrypt_ex()` chooses AuthEnvelopedData for AEAD ciphers, else EnvelopedData.
- Compression (conditional):
  - `CMS_compress()`, `CMS_uncompress()` gated by `OPENSSL_NO_ZLIB`.

**Dependencies**
- Uses CMS core entry points (`CMS_dataInit`, `CMS_dataFinal_ex`, `CMS_SignerInfo_verify_ex`, `CMS_add1_signer`, recipient APIs).
- Depends on BIO/SMIME transforms (`SMIME_crlf_copy`, `SMIME_text`) and X509 store verification (`X509_STORE_CTX`).
- Context-aware via `CMS_CTX` libctx/propq where relevant.

**Integration role**
- This is the primary user-facing workflow layer above low-level CMS internals.
- Coordinates:
  - certificate resolution/trust checks,
  - detached vs embedded content handling,
  - canonicalization/text-mode behavior,
  - recipient key trial logic during decryption.

**Risks / sharp edges**
- Flag interactions are dense (`CMS_TEXT`, `CMS_BINARY`, `CMS_DETACHED`, `CMS_PARTIAL`, `CMS_STREAM`, `CMS_CADES`, verification-skip flags).
- Verification path has multiple phases (cert lookup, chain validation, signed-attr verification, content verification); skipping flags can reduce security if misused.
- Decrypt routines intentionally alter error/timing behavior (MMA mitigation); debugging vs non-debug semantics differ.
- BIO ownership/freeing is subtle (`do_free_upto`, `tmpin/tmpout/cmsbio` branches); maintenance risk for leaks/double-free regressions.
- Text canonicalization (`SMIME_crlf_copy`) changes input bytes for non-binary detached flows; can surprise consumers expecting raw content semantics.

**Study notes**
- Read `CMS_verify()` as the central control-flow map; it exercises most important verification behavior.
- For decryption behavior, study `CMS_decrypt_set1_pkey_and_peer()` recipient loop and return semantics by recipient type.
- Keep a small flag matrix while studying; many branches are flag-driven rather than type-driven.

