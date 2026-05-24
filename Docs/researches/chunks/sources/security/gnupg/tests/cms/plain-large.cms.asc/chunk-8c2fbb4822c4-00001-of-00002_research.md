## CHUNK Notes: `plain-large.cms.asc` (bytes 0–262144)

**File:** [sources/security/gnupg/tests/cms/plain-large.cms.asc](/home/sansha/Github/learn_archlinux/sources/security/gnupg/tests/cms/plain-large.cms.asc)  
**Chunk scope:** first 262,144 bytes of a 273,725-byte file (partial view).

### Purpose
This chunk is a large CMS encrypted test vector in armored text form. It appears designed to stress CMS/ASN.1 parsing and decryption paths (especially large encrypted payload handling), not human readability.

### Important symbols / configuration seen in this chunk
- Armor header/footer style is `-----BEGIN ENCRYPTED MESSAGE-----` (nonstandard for OpenSSL CMS input).
- CMS content type: `pkcs7-envelopedData` (`1.2.840.113549.1.7.3`).
- Inner encrypted content type: `pkcs7-data` (`1.2.840.113549.1.7.1`).
- Recipient info type is key transport (KTRI) with:
  - `issuerAndSerialNumber`: `C=DE, L=Düsseldorf, O=g10 Code GmbH, OU=Aegypten Project, CN=test cert 1`
  - serial number `0`
  - key encryption algorithm `rsaEncryption` (`1.2.840.113549.1.1.1`)
  - RSA-wrapped content key size is 128 bytes (implies RSA-1024 recipient key)
- Content encryption algorithm: `aes-128-cbc` (`2.16.840.1.101.3.4.1.2`)
- CBC IV in the prefix: `55E593430BF130CD3674D01414BD469B`
- ASN.1 encoding uses BER indefinite-length containers and chunked encrypted OCTET STRING blocks (seen as many large segments), which is relevant for streaming parsers.

### Dependencies
- CMS/PKCS#7 EnvelopedData parser.
- ASN.1 BER (including indefinite length + EOC handling).
- RSA key transport decryption with the matching private key for `test cert 1`.
- AES-128-CBC decryption implementation.
- Test harness support for this custom armor wrapper.

### Integration role in repo/tests
- Acts as a fixture under `tests/cms/` for decryption/interoperability behavior.
- Likely validates:
  - recipient matching by issuer+serial
  - RSA key unwrap + AES content decrypt
  - robustness with large encrypted content and BER chunking
  - handling of this project-specific armor label.

### Risks / edge cases
- Nonstandard armor header can break generic tools unless normalized.
- BER indefinite lengths can expose parser bugs (EOC handling, truncation detection).
- Very large payload can trigger memory/streaming regressions if code buffers entire content.
- Serial number `0` is unusual and can surface assumptions in certificate lookup code.
- Since this is a partial chunk, end-of-structure closure is not visible here; truncation behavior should be checked in chunk 2.

### Study notes
- For local inspection with OpenSSL, convert armor label `ENCRYPTED MESSAGE` to `CMS` first, then run `openssl cms -cmsout -print`.
- Use this fixture to test both success path and failure modes:
  - wrong private key
  - truncated ciphertext (especially missing BER EOC)
  - malformed recipient identifier.
