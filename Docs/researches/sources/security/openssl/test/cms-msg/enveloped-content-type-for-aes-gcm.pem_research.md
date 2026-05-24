# Research: sources/security/openssl/test/cms-msg/enveloped-content-type-for-aes-gcm.pem

Source group: `group-027111-33cfd01074c9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/openssl/test/cms-msg/enveloped-content-type-for-aes-gcm.pem`

- **Purpose**
  - Static CMS/PKCS#7 `EnvelopedData` test vector used to validate AES-GCM handling in OpenSSL CMS tests, especially the encoded content-type/algorithm metadata in `encryptedContentInfo`.

- **Important symbols / configuration present in the blob**
  - Top-level `contentType`: `pkcs7-envelopedData` (`1.2.840.113549.1.7.3`).
  - `recipientInfos`: KEK recipient (`kekri`) with:
    - `keyIdentifier`: ASCII-like bytes `43 30 46 45 45 30` (`C0FEE0`).
    - `keyEncryptionAlgorithm`: `id-aes128-wrap` (`2.16.840.1.101.3.4.1.5`).
  - `encryptedContentInfo`:
    - `contentType`: `pkcs7-data` (`1.2.840.113549.1.7.1`).
    - `contentEncryptionAlgorithm`: `aes-128-gcm` (`2.16.840.1.101.3.4.1.6`).
    - GCM params encoded as ASN.1 `SEQUENCE` with 12-byte IV (`81314068876454986B4641A9`) and integer `16` (tag length).
  - `unprotectedAttrs`: absent.

- **Dependencies**
  - Consumed by OpenSSL CMS test tooling/fixtures (`openssl cms` parser, ASN.1 decoder, CMS EnvelopedData logic).
  - Depends on OID mappings for PKCS#7/CMS, AES Key Wrap, and AES-GCM.

- **Integration role**
  - Acts as a regression/compatibility fixture for CMS message parsing and algorithm parameter interpretation.
  - Provides deterministic encoded input for tests without runtime key generation.

- **Risks / gotchas**
  - Binary fixture is opaque; intent is not self-documenting without decode tooling.
  - Fragile to strict/legacy parser differences around GCM parameter encoding and tag-length handling.
  - Uses hardcoded cryptographic material; suitable for tests only, not operational examples.

- **Study notes**
  - Decode command: `openssl cms -cmsout -print -inform PEM -in <file>`.
  - Good sample for examining CMS `kekri` + AES-GCM parameter encoding in ASN.1.
  - Filename suggests focus on content-type behavior for AES-GCM enveloped content; verify companion tests for assertions.

