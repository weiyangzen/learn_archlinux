# Research: sources/security/openssl/test/smime-eml/SignedInvalidMappingFromanyPolicyTest7.eml

Source group: `group-027220-6a3f0c2b7a2c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/openssl/test/smime-eml/SignedInvalidMappingFromanyPolicyTest7.eml`

**Purpose**
- Static S/MIME test fixture representing a **signed email** labeled `Invalid Mapping From anyPolicy Test7`.
- Designed to exercise certificate-policy handling around an **invalid mapping from `anyPolicy`** (as indicated by subject/name fields and cert CNs embedded in the signature).

**Important symbols / configuration**
- MIME envelope:
  - `Content-Type: multipart/signed`
  - `protocol="application/pkcs7-signature"`
  - `micalg="sha-256"`
  - Explicit multipart boundary.
- Message body part:
  - `Content-Type: text/plain`
  - Payload: “This is a sample signed message.”
- Signature part:
  - `Content-Type: application/pkcs7-signature; name="smime.p7s"`
  - Base64 PKCS#7/CMS blob.
- Embedded cert naming strongly signals policy-mapping scenario:
  - `Mapping From anyPolicy CA`
  - `Invalid Mapping From anyPolicy EE Certificate Test7`
  - Root/trust anchor naming present.

**Dependencies**
- Consumed by OpenSSL S/MIME/CMS verification test flows (parser + signature verifier + X.509 policy engine).
- Depends on:
  - MIME canonicalization rules for `multipart/signed`.
  - PKCS#7/CMS decoding.
  - X.509 chain/policy processing behavior.

**Integration role**
- Acts as a reproducible **negative-policy test input**: valid signed-message container format, but certificate policy mapping conditions intended to be rejected under policy validation logic.
- Useful for regression detection when changing CMS verify paths or X.509 policy-map handling.

**Risks / fragility**
- Fixture is opaque and large (base64 blob), so intent is hard to audit without decoding.
- `multipart/signed` tests are sensitive to line endings/canonicalization; accidental whitespace/EOL edits can invalidate signature behavior.
- If test harness expectations are not explicit about failure reason, failures can be misattributed (parse/signature/policy).

**Study notes**
- Decode/analyze with OpenSSL tooling to confirm policy-map extensions and chain contents:
  - `openssl smime -verify -in <file> -inform SMIME ...`
  - `openssl pkcs7 -in smime.p7s -inform DER|PEM -print_certs -text`
  - `openssl asn1parse` for extension-level inspection.
- When reviewing failures, separate stages:
  1. MIME parse
  2. CMS signature validity
  3. Chain building
  4. Policy mapping evaluation (`anyPolicy` mapping rejection).

