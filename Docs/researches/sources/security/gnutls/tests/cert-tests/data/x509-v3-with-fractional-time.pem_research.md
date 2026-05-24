# Research: sources/security/gnutls/tests/cert-tests/data/x509-v3-with-fractional-time.pem

Source group: `group-026714-cfa09db1cd37`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/tests/cert-tests/data/template-overflow2.pem`
- Purpose: X.509 PEM fixture targeting boundary/overflow handling (name strongly suggests length/overflow regression coverage).
- Important symbols/configuration: RSA cert, long validity (`2007-04-22` to `2281-02-03`), SAN with multiple DNS/IP/email entries, standard v3 extensions (KU/EKU/SKI/CRL DP).
- Dependencies: ASN.1 DER length parser, X.509 time parsing (`GeneralizedTime`), SAN/extension decoders.
- Integration role: Negative/robustness test input for certificate loader and validator paths.
- Risks: Integer/time-range assumptions or extension-length mishandling could trigger parser bugs.
- Study notes: Compare behavior with normal template certs to isolate what “overflow2” changes (likely encoded lengths/time fields).

### `sources/security/gnutls/tests/cert-tests/data/template-rsa-sha3-224.pem`
- Purpose: Fixture for RSA certificate signed with SHA3-224.
- Important symbols/configuration: Signature algorithm OID corresponds to RSA+SHA3-224; otherwise matches baseline template subject/key/extension profile.
- Dependencies: SignatureAlgorithm OID recognition, RSA-SHA3 verification support.
- Integration role: Algorithm-acceptance regression test for newer SHA3 signatures.
- Risks: Builds without SHA3 support may reject/skip; policy mismatch across versions.
- Study notes: Diff against `template-test.pem` to confirm only signature algorithm/signature bytes differ.

### `sources/security/gnutls/tests/cert-tests/data/template-rsa-sha3-256.pem`
- Purpose: RSA+SHA3-256 certificate parsing/verification fixture.
- Important symbols/configuration: SHA3-256 signature OID; same RSA key/template extensions as baseline.
- Dependencies: ASN.1 OID mapping and crypto backend SHA3-256.
- Integration role: Confirms acceptance of SHA3-256 signatures in X.509 chain logic.
- Risks: Backend capability drift can cause false negatives.
- Study notes: Treat as compatibility matrix input with other SHA3 variants.

### `sources/security/gnutls/tests/cert-tests/data/template-rsa-sha3-384.pem`
- Purpose: RSA+SHA3-384 certificate fixture.
- Important symbols/configuration: SHA3-384 signature OID/DER encoding; otherwise template-like cert body.
- Dependencies: SHA3-384 digest/signature verify path.
- Integration role: Extends algorithm coverage to higher SHA3 digest size.
- Risks: OID support gaps; unexpected policy rejection for non-default algorithms.
- Study notes: Useful for pinpointing digest-specific failures vs generic SHA3 support.

### `sources/security/gnutls/tests/cert-tests/data/template-rsa-sha3-512.pem`
- Purpose: RSA+SHA3-512 certificate fixture.
- Important symbols/configuration: SHA3-512 signature algorithm OID; same baseline key/subject/extension structure.
- Dependencies: SHA3-512 in crypto provider plus X.509 signature dispatch.
- Integration role: Highest SHA3 variant in this set; completes RSA-SHA3 suite coverage.
- Risks: Algorithm availability/configuration differences across platforms.
- Study notes: Validate parser + verifier path symmetry across all 224/256/384/512 files.

### `sources/security/gnutls/tests/cert-tests/data/template-sgenerate.pem`
- Purpose: Generated template certificate variant (name indicates “self-generate” style fixture).
- Important symbols/configuration: Subject differs from Cindy-template family (`CN=Nik` etc), includes SAN/KU/EKU/SKI/AKI/CRL DP, RSA key.
- Dependencies: Full X.509 v3 extension decoding including Authority Key Identifier.
- Integration role: Alternative profile to ensure tests are not overfitted to one subject DN layout.
- Risks: Mixed extension criticality and issuer/subject combos can expose validation edge cases.
- Study notes: Compare with `template-unique.pem` and `template-test.pem` for extension/body deltas.

### `sources/security/gnutls/tests/cert-tests/data/template-test-ecc.key`
- Purpose: ECC private key fixture for template-based cert/key generation tests.
- Important symbols/configuration: `SECP256R1` key, explicit private scalar and affine `x/y`, includes PEM `EC PRIVATE KEY`.
- Dependencies: EC key parser, named-curve handling, PEM decode.
- Integration role: ECC counterpart to RSA key fixtures; enables EC certificate/signing test paths.
- Risks: Key material is static test data; accidental production reuse must be avoided.
- Study notes: Key ID shown in header can be used to cross-check derived public key consistency.

### `sources/security/gnutls/tests/cert-tests/data/template-test.key`
- Purpose: Baseline RSA private key fixture used by multiple template cert/CSR artifacts.
- Important symbols/configuration: RSA ~1024-bit key with full CRT parameters, PEM `RSA PRIVATE KEY`, low security label.
- Dependencies: RSA private key parsing (PKCS#1), CRT component validation.
- Integration role: Common signing key for template cert family (`template-test.pem`, SHA3 variants, TLS feature CSR/cert).
- Risks: Weak size is intentional for tests but unsuitable for real use; parser must still accept legacy sizes.
- Study notes: Shared public key ID (`5D:40:...:5F`) links this key to several cert fixtures.

### `sources/security/gnutls/tests/cert-tests/data/template-test.pem`
- Purpose: Core “normal” template certificate fixture.
- Important symbols/configuration: RSA cert, standard subject fields (including UID/pseudonym/title style attributes), SAN with DNS/IP/email, KU/EKU/SKI/CRL DP.
- Dependencies: General X.509 parser/validator and extension decoders.
- Integration role: Baseline positive fixture for many cert parsing and inspection tests.
- Risks: Old validity/signature defaults may interact with strict policy modes.
- Study notes: Use as control sample when testing specialized variants (SHA3, TLS feature, overflow, UTF-8).

### `sources/security/gnutls/tests/cert-tests/data/template-tlsfeature.csr`
- Purpose: PKCS#10 CSR fixture containing TLS Feature extension requests.
- Important symbols/configuration: RSA-SHA256 self-signature, requested extensions include SAN, basic constraints, key purpose/usage, TLS Features (`status_request` value 5 and `17`).
- Dependencies: CSR parser, requested-extension extraction, TLS Feature OID handling.
- Integration role: Ensures CSR extension request decoding preserves TLS feature list.
- Risks: Unknown feature value (`17`) tests tolerance; strict validators may mishandle.
- Study notes: Pair with `template-tlsfeature.pem` to compare requested vs issued extension encoding.

### `sources/security/gnutls/tests/cert-tests/data/template-tlsfeature.pem`
- Purpose: Certificate fixture with TLS Feature extension embedded.
- Important symbols/configuration: Contains `id-pe-tlsfeature` extension (`OCSP Must-Staple` style data), plus usual SAN/KU/EKU/SKI/CRL DP.
- Dependencies: X.509 extension parser for TLS feature sequence.
- Integration role: Regression input for cert-side TLS Feature support (not just CSR).
- Risks: Libraries may ignore unknown/optional feature codes; parsing order/criticality issues.
- Study notes: Confirm round-trip display of feature values and extension critical flag.

### `sources/security/gnutls/tests/cert-tests/data/template-unique.pem`
- Purpose: Certificate fixture including a unique-identifier style encoding edge case.
- Important symbols/configuration: After SubjectPublicKeyInfo there is unusual encoded data (`gQgAERQjJCUSJIIGAAAVIyQl...`) before extensions, suggesting issuer/subject unique ID fields or crafted structure.
- Dependencies: TBSCertificate optional field parsing (version-dependent), ASN.1 tag handling.
- Integration role: Exercises legacy/rare X.509 fields seldom present in modern certs.
- Risks: Optional field mis-tagging can desynchronize parser state.
- Study notes: Good candidate for strict DER conformance and backward-compat checks.

### `sources/security/gnutls/tests/cert-tests/data/template-utf8.pem`
- Purpose: UTF-8 and policy-extension stress fixture.
- Important symbols/configuration: Subject/issuer contain non-ASCII (Greek + emoji-like CN), extensive `certificatePolicies`/policy qualifiers with UTF-8 text and URIs.
- Dependencies: UTF-8 DN decoding, policy extension parser, string type normalization.
- Integration role: Validates internationalized DN handling and policy text extraction.
- Risks: Charset conversion bugs, display/normalization inconsistencies, parser assumptions about PrintableString.
- Study notes: Verify output stability across locales and text rendering paths.

### `sources/security/gnutls/tests/cert-tests/data/test-null.p12`
- Purpose: Binary PKCS#12 fixture likely containing NULL/empty/edge password handling behavior.
- Important symbols/configuration: Raw DER-like blob (not PEM), includes encrypted content structures typical of PFX.
- Dependencies: PKCS#12 parser, MAC/integrity check logic, password-to-key derivation behavior.
- Integration role: Negative/compatibility test for import of atypical PKCS#12 encodings.
- Risks: Malformed BER/DER lengths can trigger parse or allocation faults.
- Study notes: Inspect via ASN.1 dump during debugging; treat as non-text binary fixture.

### `sources/security/gnutls/tests/cert-tests/data/truncated.pub`
- Purpose: Deliberately truncated/invalid public-key input.
- Important symbols/configuration: Contains only minimal invalid bytes.
- Dependencies: Public key file loader error handling.
- Integration role: Ensures robust rejection paths (no crash, clear error code).
- Risks: Incomplete buffers can expose out-of-bounds reads in weak parsers.
- Study notes: Baseline malformed-input test; useful for fuzz-regression correlation.

### `sources/security/gnutls/tests/cert-tests/data/unclient.p12`
- Purpose: PKCS#12 fixture marked “Unencrypted ... Client Cert” in embedded metadata.
- Important symbols/configuration: Binary PFX with likely unencrypted key/cert bag plus integrity container.
- Dependencies: PKCS#12 bag parser, certificate/key extraction, charset handling for friendlyName.
- Integration role: Tests import behavior for unencrypted client PKCS#12 containers.
- Risks: Accepting unencrypted private keys may have policy implications; parser must still support for compatibility.
- Study notes: Contrast with `test-null.p12` to separate malformed/null-password vs unencrypted content cases.

### `sources/security/gnutls/tests/cert-tests/data/unencpkcs8.pem`
- Purpose: Unencrypted PKCS#8 private key fixture with ASN.1 dump plus PEM body.
- Important symbols/configuration: `PrivateKeyInfo` (`version=0`, `rsaEncryption` OID), encapsulated RSA private key integers listed.
- Dependencies: PKCS#8 decoder, PKCS#1 inner key parsing, ASN.1 length/integer handling.
- Integration role: Positive fixture for importing unencrypted PKCS#8 RSA keys.
- Risks: Big-integer parsing edge cases (leading zeroes, lengths).
- Study notes: Header dump is useful oracle for expected parsed fields.

### `sources/security/gnutls/tests/cert-tests/data/userid.pem`
- Purpose: Regression fixture for UID attribute encoded as `IA5String` (non-standard for modern DirectoryString expectations).
- Important symbols/configuration: File comments document historical compatibility issue; tiny RSA-512 self-signed cert with `UID=simon`.
- Dependencies: DN attribute type/value decoder tolerant to legacy string types.
- Integration role: Backward-compatibility test to avoid regressions in UID parsing.
- Risks: Strict ASN.1 type enforcement could break legacy cert acceptance.
- Study notes: Comments include provenance and rationale; preserve as documentation-backed test.

### `sources/security/gnutls/tests/cert-tests/data/very-long-dn.pem`
- Purpose: Extreme-length DN/SAN stress fixture.
- Important symbols/configuration: Massive subject containing encoded SAN-like payload (`2.5.29.17=#...`) and huge SAN list; 2048-bit RSA cert.
- Dependencies: DN parser, hex-encoded attribute parsing, memory management for very long fields.
- Integration role: Exercises limits on distinguished name and extension rendering/parsing.
- Risks: Large allocations, truncation bugs, UI/log overflow, potential DOS vectors.
- Study notes: Critical for boundary tests around maximum name/extension sizes.

### `sources/security/gnutls/tests/cert-tests/data/x509-v1-with-iid.pem`
- Purpose: X.509 v1-style certificate containing issuer unique ID–like trailing field.
- Important symbols/configuration: v1 cert body with unusual ending bytes before signature (`...AAYEGAAECAwQF...` pattern suggests optional unique ID field encoding).
- Dependencies: Version-aware TBSCertificate parser tolerating optional legacy fields.
- Integration role: Compatibility test for non-v3 certs carrying atypical optional identifiers.
- Risks: Parser may wrongly reject or misinterpret field placement by version.
- Study notes: Compare with `x509-v1-with-sid.pem` to distinguish IID vs SID handling.

### `sources/security/gnutls/tests/cert-tests/data/x509-v1-with-sid.pem`
- Purpose: X.509 v1-style certificate with subject unique ID–like encoding variant.
- Important symbols/configuration: Similar profile to prior file but different crafted bytes near TBSCertificate tail (`...AYIDAAEG...`).
- Dependencies: ASN.1 optional bit-string parsing for unique IDs.
- Integration role: Companion negative/compatibility fixture for legacy unique-ID semantics.
- Risks: Off-by-one/bit-length parsing bugs in BIT STRING fields.
- Study notes: Treat as pairwise differential test with `x509-v1-with-iid.pem`.

### `sources/security/gnutls/tests/cert-tests/data/x509-v3-with-fractional-time.pem`
- Purpose: Certificate fixture using fractional seconds in time encoding.
- Important symbols/configuration: NotBefore includes fractional component (`...3026.6Z` style), v3 cert, RSA-SHA256.
- Dependencies: Time parser for generalized/UTC time with fractional seconds.
- Integration role: Ensures parser accepts or correctly normalizes fractional timestamp encodings.
- Risks: Strict parsers may reject fractional syntax; timezone/fraction handling inconsistencies.
- Study notes: Useful for validating canonicalization and display output of validity times.

### `sources/security/gnutls/tests/cert-tests/data/x509-with-zero-version.pem`
- Purpose: Certificate fixture with explicit zero/invalid version encoding edge case.
- Important symbols/configuration: TBSCertificate starts with atypical version-related bytes (`AwIB/wIBAT...`), plus standard RSA v3-like extensions.
- Dependencies: Certificate version decoder and validation logic.
- Integration role: Negative robustness test for malformed/ambiguous version fields.
- Risks: Accepting malformed version may weaken validation assumptions; rejecting too broadly may break compatibility.
- Study notes: Check expected test outcome (reject vs tolerate) in harness logic.

### `sources/security/gnutls/tests/cert-tests/data/xmpp-othername.pem`
- Purpose: Real-world cert fixture emphasizing SAN `otherName` entries for XMPP addresses.
- Important symbols/configuration: Large RSA-4096 cert, SAN includes repeated DNS and `XMPP Address` values, EKU includes server/client + vendor OIDs, RSA-SHA1 signature.
- Dependencies: SAN parser supporting `otherName` (XMPP OID), EKU/AIA/CRL DP parsing.
- Integration role: Compatibility test for XMPP identity extraction and non-DNS SAN handling.
- Risks: Duplicate SAN entries and deprecated SHA1 signature can trigger policy or dedup logic issues.
- Study notes: Good fixture for hostname/XMPP-ID matching behavior and SAN precedence rules.

