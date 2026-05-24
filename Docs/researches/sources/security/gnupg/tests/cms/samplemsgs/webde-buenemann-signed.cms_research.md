# Research: sources/security/gnupg/tests/cms/samplemsgs/webde-buenemann-signed.cms

Source group: `group-026490-4f6bbb77fbb9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnupg/tests/cms/samplemsgs/README`
- **Purpose:** Index for CMS password-recipient test vectors; defines shared decryption password (`abc`) and which mode each file exercises.
- **Important symbols/config:** File naming encodes mode (`cbc`, `cbc-2`, `gcm`); `cbc-2` is explicitly for a different KDF iteration count.
- **Dependencies:** Consumed by CMS test scripts/harness logic that expects known passphrase and expected mode coverage.
- **Integration role:** Human-facing map for reproducible fixture use in `tests/cms`.
- **Risks:** Password is intentionally weak/plaintext; safe for fixtures but dangerous if copied into non-test workflows.
- **Study notes:** Treat this as authoritative metadata when validating fixture intent vs ASN.1 contents.

### `sources/security/gnupg/tests/cms/samplemsgs/pdf-signature-sample.pdf`
- **Purpose:** Signed PDF fixture for CMS/CAdES-related parsing/verification tests.
- **Important symbols/config:**
  - PDF has **incremental updates** (multiple `startxref` / `%%EOF` sections).
  - Signature dictionary includes `/SubFilter /ETSI.CAdES.detached`, `/Filter /Adobe.PPKLite`, and a `/ByteRange` entry (detached-signature semantics).
  - Contains AcroForm signature widgets and appearance XObjects.
  - Metadata shows original generation (`pdfTeX`/Emacs Org) then modification (`iText 2.1.7`), consistent with signing as a later incremental revision.
- **Dependencies:** PDF parser + CMS signature parser (certificate/chain handling, signed attributes, byte-range verification).
- **Integration role:** End-to-end “real container” test (PDF structure + CMS signature object), not just raw CMS blob parsing.
- **Risks:** Large opaque binary payload; easy to corrupt via text-mode edits/line-ending transforms. Also includes identifiable certificate subject/contact metadata.
- **Study notes:** Verify through byte-range reconstruction first, then CMS signature/cert validation; object-level diffs across revisions are useful for debugging.

### `sources/security/gnupg/tests/cms/samplemsgs/pwri-sample.cbc-2.p7m`
- **Purpose:** CMS EnvelopedData sample using password recipient info (PWRI) with CBC content encryption and alternate PBKDF2 iteration setting.
- **Important symbols/config (from visible DER/OIDs):**
  - PKCS#7/CMS envelope (`1.2.840.113549.1.7.3` path present).
  - PBKDF2 OID (`1.2.840.113549.1.5.12`) appears in recipient key derivation params.
  - PWRI-KEK algorithm arc (`...1.9.16.3.9`) appears.
  - AES-CBC content-encryption OID appears as `...3.4.1.22` (CBC variant in NIST AES arc).
- **Dependencies:** CMS ASN.1 decoder, PBKDF2 implementation, AES-CBC decrypt path, password callback/input.
- **Integration role:** Regression vector for “PWRI + CBC + non-default iteration count” handling.
- **Risks:** Binary fixture has low readability; wrong assumptions about iteration count can cause false negatives.
- **Study notes:** Compare ASN.1 parameters directly against `pwri-sample.cbc.p7m` to isolate iteration-count behavior.

### `sources/security/gnupg/tests/cms/samplemsgs/pwri-sample.cbc.p7m`
- **Purpose:** Baseline CMS PWRI sample using CBC mode.
- **Important symbols/config:**
  - PBKDF2 and PWRI OID patterns present (same family as above).
  - AES-CBC OID appears as `...3.4.1.42` (AES CBC entry in NIST arc).
  - Visible DER integer `0x2710` indicates a typical iteration-count fixture value (10000) in PBKDF2 params.
- **Dependencies:** Same as `cbc-2` (CMS + PBKDF2 + AES-CBC).
- **Integration role:** Primary CBC control sample; used to validate successful password-based unwrap/decrypt with expected params.
- **Risks:** If parsers normalize/ignore KDF params incorrectly, tests can pass for wrong reasons.
- **Study notes:** Use as control when debugging `cbc-2` failures.

### `sources/security/gnupg/tests/cms/samplemsgs/pwri-sample.gcm.p7m`
- **Purpose:** CMS PWRI sample using GCM AEAD content encryption.
- **Important symbols/config:**
  - CMS/PWRI/PBKDF2 structure appears analogous to CBC samples.
  - Content encryption OID appears as `...3.4.1.46` (AES256-GCM).
  - Includes GCM parameter block (nonce/ICV-length encoding expected in AlgorithmIdentifier params).
- **Dependencies:** CMS parser + PBKDF2 + AES-GCM (including auth tag verification).
- **Integration role:** Ensures test coverage for AEAD path, not only CBC confidentiality mode.
- **Risks:** Tag/nonce parameter parsing bugs can look like generic “bad password” failures.
- **Study notes:** When triaging, separate KDF unwrap stage from AEAD tag-check stage.

### `sources/security/gnupg/tests/cms/samplemsgs/webde-buenemann-signed.cms`
- **Purpose:** Legacy S/MIME/CMS `SignedData` fixture with embedded cert chain and signer info.
- **Important symbols/config:**
  - `SignedData` structure visible (`1.2.840.113549.1.7.2` / data content type).
  - Includes CA and end-entity certificate blocks with WEB.DE TrustCenter subjects and historical validity windows.
  - Contains signed attributes (message digest, content type, signing time) and signer identifier material.
- **Dependencies:** CMS signature verification stack, X.509 parsing/path-building, legacy algorithm support.
- **Integration role:** Backward-compatibility test for historical signed mail artifacts and certificate-chain handling.
- **Risks:** Very old certs/algorithms and expired validity can fail modern strict policies unless tests pin expected policy mode.
- **Study notes:** Distinguish structural parsing tests from cryptographic trust/policy tests (expiration, weak alg rejection, trust anchors).

**OID references used for name mapping**
- https://oidref.com/2.16.840.1.101.3.4.1.46  
- https://oidref.com/2.16.840.1.101.3.4.1.42  
- https://oidref.com/1.2.840.113549.1.5.12  
- https://oidref.com/1.2.840.113549.1.9.16.3

