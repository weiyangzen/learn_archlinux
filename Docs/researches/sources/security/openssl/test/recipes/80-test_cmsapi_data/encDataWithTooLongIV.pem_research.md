# Research: sources/security/openssl/test/recipes/80-test_cmsapi_data/encDataWithTooLongIV.pem

Source group: `group-027191-8b7dd8d5d5a3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/test/recipes/80-test_cmsapi_data/encDataWithTooLongIV.pem`

- **Purpose**: Negative CMS fixture for AES-GCM parameter handling; used to verify decrypt fails cleanly (no crash) when IV/nonce encoding is invalid for the CMS path.
- **Important symbols/configuration**:
  - Top-level `ContentInfo.contentType`: `id-smime-ct-authEnvelopedData` (`1.2.840.113549.1.9.16.1.23`).
  - `authEncryptedContentInfo.contentEncryptionAlgorithm`: `aes-128-gcm` (`2.16.840.1.101.3.4.1.6`).
  - GCM params encode an OCTET STRING IV of **17 bytes** (`CF1C...A5`) plus INTEGER tag length `16`; filename and test indicate this IV length is the malformed part.
  - Recipient info is key transport (`rsaEncryption`) with issuer `CN=Root CA`, serial `2`.
- **Dependencies**:
  - Parsed via `PEM_read_bio_CMS`.
  - Decrypt attempted with cert/key passed to `cmsapitest` from `test/certs/servercert.pem` and `serverkey.pem`.
- **Integration role**:
  - Wired in `test/recipes/80-test_cmsapi.t` as argv[4] to `cmsapitest`.
  - Consumed by `test_cms_aesgcm_iv_too_long()` in `test/cmsapitest.c`, which expects `CMS_decrypt(...)` to fail with `ERR_LIB_CMS` / `CMS_R_CIPHER_PARAMETER_INITIALISATION_ERROR`.
- **Risks**:
  - Behavior is error-reason specific; internal error mapping changes could fail test even if safety is preserved.
  - Fixture is intentionally malformed; “helpful” regeneration/normalization could accidentally remove the negative condition.
- **Study notes**:
  - `openssl asn1parse -inform PEM` and `openssl cms -cmsout -print` confirm authEnvelopedData + 17-byte GCM IV.

## FILE: `sources/security/openssl/test/recipes/80-test_cmsapi_data/encryptedData.der`

- **Purpose**: Minimal valid DER CMS sample for decode-path coverage (not decrypt semantics).
- **Important symbols/configuration**:
  - Top-level `ContentInfo.contentType`: `pkcs7-encryptedData` (`1.2.840.113549.1.7.6`).
  - `EncryptedData.version`: `0`.
  - `encryptedContentInfo.contentType`: `pkcs7-data` (`1.2.840.113549.1.7.1`).
  - `contentEncryptionAlgorithm`: `aes-256-cbc`; includes 16-byte IV (`71BA...2524`).
- **Dependencies**:
  - Read as binary by `BIO_new_file(derin, "r")`, decoded by `d2i_CMS_bio` and `d2i_CMS_ContentInfo`.
- **Integration role**:
  - Wired in `test/recipes/80-test_cmsapi.t` as argv[3] to `cmsapitest`.
  - Used by `test_d2i_CMS_decode()` (both decode variants) to assert successful parse and empty error queue.
- **Risks**:
  - Only exercises successful parse of one compact structure; limited coverage for edge DER/CMS forms.
  - Binary fixture can be fragile to accidental editing/corruption in non-binary-safe workflows.
- **Study notes**:
  - `openssl asn1parse -inform DER -dump` shows a short but structurally complete `EncryptedData` object with CBC params and encrypted content field.

