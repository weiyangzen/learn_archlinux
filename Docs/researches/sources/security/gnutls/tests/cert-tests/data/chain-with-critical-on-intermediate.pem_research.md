# Research: sources/security/gnutls/tests/cert-tests/data/chain-with-critical-on-intermediate.pem

Source group: `group-026712-cacedfc66e8c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/gnutls/tests/cert-tests/data/ca-crl-invalid.pem`
- Purpose/role/deps: X.509 CA fixture used with CRL tests; consumed by GnuTLS cert-chain + revocation validation paths.
- Key config + risks/study: Self-signed CA (`CN=CA-0`) with SKI that does **not** match the CRL issuer key material used by the “valid” CRL fixture; study AKI/SKI linkage failure behavior.

### `sources/security/gnutls/tests/cert-tests/data/ca-crl-valid.crl`
- Purpose/role/deps: “Good” CRL fixture for revocation logic; parsed by X.509 CRL decoder and chain verifier.
- Key config + risks/study: Issuer `CN=CA-0`, very long validity, one revoked serial; contains AKI and CRL number; baseline for positive CRL acceptance.

### `sources/security/gnutls/tests/cert-tests/data/ca-crl-valid.pem`
- Purpose/role/deps: Matching CA cert for `ca-crl-valid.crl`; used to prove CRL signature/key linkage works.
- Key config + risks/study: SKI aligns with CRL AKI; key usage permits signing; compare against `ca-crl-invalid.pem` to isolate identity mismatch vs parse failure.

### `sources/security/gnutls/tests/cert-tests/data/ca-gnutls-keyid.pem`
- Purpose/role/deps: CA cert fixture with explicit Subject Key Identifier in text+PEM form.
- Key config + risks/study: Public Key ID == SKI; checks key-id derivation/lookup behavior and text-dump consistency parsing.

### `sources/security/gnutls/tests/cert-tests/data/ca-no-keyid.pem`
- Purpose/role/deps: CA cert missing SKI extension; exercises fallback key-id derivation logic.
- Key config + risks/study: BasicConstraints CA:TRUE only; useful for testing non-extension-based key identification paths.

### `sources/security/gnutls/tests/cert-tests/data/ca-no-pathlen.pem`
- Purpose/role/deps: CA cert with BasicConstraints but no pathLenConstraint; chain builder behavior fixture.
- Key config + risks/study: Short-lived RSA-512 test cert; verify policy/pathlen defaults and reject reliance on absent constraint.

### `sources/security/gnutls/tests/cert-tests/data/ca-public.gpg`
- Purpose/role/deps: OpenPGP public key fixture for non-X.509 parsing paths.
- Key config + risks/study: Test-only CA identity block; paired with secret key; validates PGP key import/metadata handling.

### `sources/security/gnutls/tests/cert-tests/data/ca-secret.gpg`
- Purpose/role/deps: OpenPGP private key fixture paired with `ca-public.gpg`.
- Key config + risks/study: Sensitive by nature but test-only; used to validate private-key parsing and signature operations in PGP code paths.

### `sources/security/gnutls/tests/cert-tests/data/ca-weird-keyid.pem`
- Purpose/role/deps: CA cert where SKI/AKI differ from derived public key id; key-id edge-case fixture.
- Key config + risks/study: Exercises precedence of extension-provided identifiers vs computed key hashes.

### `sources/security/gnutls/tests/cert-tests/data/cert-ca.p12`
- Purpose/role/deps: PKCS#12 bundle fixture (binary-ish dump) for parser/decryption robustness.
- Key config + risks/study: Likely contains CA cert+key and bag metadata; test focuses on PFX decoding, safe-bag traversal, and MAC/decrypt handling.

### `sources/security/gnutls/tests/cert-tests/data/cert-ecc256-full.pem`
- Purpose/role/deps: Verbose ECC end-entity certificate fixture (SECP256R1/ECDSA) with many extensions.
- Key config + risks/study: SAN DNS+IP, KU digitalSignature, EKU serverAuth, SKI/AKI; baseline for extension extraction and policy checks.

### `sources/security/gnutls/tests/cert-tests/data/cert-ecc256.pem`
- Purpose/role/deps: Minimal PEM-only twin of `cert-ecc256-full.pem`.
- Key config + risks/study: Same certificate bytes without pre-decoded header; validates pure PEM parse parity.

### `sources/security/gnutls/tests/cert-tests/data/cert-eddsa.pem`
- Purpose/role/deps: EdDSA-signed certificate fixture with X25519 SPKI and Ed25519 signature algorithm.
- Key config + risks/study: Algorithm combination edge-case; verifies parser separation of SPKI algorithm vs certificate signature algorithm.

### `sources/security/gnutls/tests/cert-tests/data/cert-invalid-utf8.der`
- Purpose/role/deps: Malformed DER cert aimed at invalid UTF-8 / DN string decoding robustness.
- Key config + risks/study: High-entropy/garbled subject fields and odd extensions; critical for parser hardening and memory-safety regression tests.

### `sources/security/gnutls/tests/cert-tests/data/cert-rsa-pss.pem`
- Purpose/role/deps: X.509 certificate using RSA-PSS signature algorithm parameters.
- Key config + risks/study: Long-key CA-style subject; exercises PSS AlgorithmIdentifier parsing and verification parameter handling.

### `sources/security/gnutls/tests/cert-tests/data/cert-with-crl.p12`
- Purpose/role/deps: PKCS#12 fixture including certificate material plus embedded CRL.
- Key config + risks/study: Tests PFX bag discovery beyond keys/certs (CRL bag support), bag attributes, and import ordering.

### `sources/security/gnutls/tests/cert-tests/data/cert-with-non-digits-time-ca.pem`
- Purpose/role/deps: Chain fixture targeting malformed/odd GeneralizedTime parsing in CA certs.
- Key config + risks/study: Includes two cert blocks with unusual time encodings/boundaries; validates strict date parser behavior and rejection paths.

### `sources/security/gnutls/tests/cert-tests/data/cert-with-non-digits-time.pem`
- Purpose/role/deps: End-entity malformed-time fixture (plus trailing garbage) for parser resilience.
- Key config + risks/study: Non-digit time components and extra text after PEM; tests strict PEM boundary handling and date validation.

### `sources/security/gnutls/tests/cert-tests/data/cert.dsa.1024.pem`
- Purpose/role/deps: DSA-1024 certificate fixture for legacy algorithm support.
- Key config + risks/study: Useful for signature verification and security-level policy decisions for weak/legacy key sizes.

### `sources/security/gnutls/tests/cert-tests/data/cert.dsa.2048.pem`
- Purpose/role/deps: DSA-2048 certificate fixture.
- Key config + risks/study: Covers stronger DSA parameter parsing and signature verification against SHA2-family identifiers.

### `sources/security/gnutls/tests/cert-tests/data/cert.dsa.3072.pem`
- Purpose/role/deps: DSA-3072 certificate fixture for large-parameter handling.
- Key config + risks/study: Stress-test for big-integer parsing/perf and algorithm policy gating.

### `sources/security/gnutls/tests/cert-tests/data/chain-512-ca.pem`
- Purpose/role/deps: Multi-cert chain with weak key sizes; CA/intermediate/root bundle.
- Key config + risks/study: Mixes ECC leaf and RSA weak roots/intermediates; tests chain building under low-security anchors.

### `sources/security/gnutls/tests/cert-tests/data/chain-512-leaf.pem`
- Purpose/role/deps: Leaf-first chain fixture with 512-bit-ish components.
- Key config + risks/study: Validates path construction when supplied as concatenated leaf+issuers and enforcement of minimum key sizes.

### `sources/security/gnutls/tests/cert-tests/data/chain-512-subca.pem`
- Purpose/role/deps: Sub-CA chain variant for same weak-key test family.
- Key config + risks/study: Helps isolate intermediate validation behavior vs root/leaf handling.

### `sources/security/gnutls/tests/cert-tests/data/chain-eddsa.pem`
- Purpose/role/deps: EdDSA chain fixture (CA + server cert) for modern signature suite support.
- Key config + risks/study: Validates Ed25519 certificate chain parsing and signature verification end-to-end.

### `sources/security/gnutls/tests/cert-tests/data/chain-md5.pem`
- Purpose/role/deps: Chain fixture containing MD5-signed certificate(s).
- Key config + risks/study: Security-policy negative case; must be rejected under modern signature constraints.

### `sources/security/gnutls/tests/cert-tests/data/chain-with-critical-on-endcert.pem`
- Purpose/role/deps: Chain fixture with unknown/odd **critical** extension on end cert.
- Key config + risks/study: Tests RFC-compliant failure on unrecognized critical extension at leaf.

### `sources/security/gnutls/tests/cert-tests/data/chain-with-critical-on-intermediate.pem`
- Purpose/role/deps: Same pattern as above but critical extension on intermediate.
- Key config + risks/study: Verifies rejection occurs at any chain depth, not only leaf.

### `sources/security/gnutls/tests/cert-tests/data/chain-with-critical-on-root.pem`
- Purpose/role/deps: Critical-extension edge case on root certificate.
- Key config + risks/study: Useful to confirm trust-anchor treatment and whether unknown critical root extensions are tolerated/rejected per implementation policy.

### `sources/security/gnutls/tests/cert-tests/data/client.p12`
- Purpose/role/deps: Client-certificate PKCS#12 container fixture.
- Key config + risks/study: Tests PFX import for client auth material, bag attributes (friendly name/key id), decryption and MAC checks.

### `sources/security/gnutls/tests/cert-tests/data/code-signing-ca.pem`
- Purpose/role/deps: Code-signing CA cert + private key fixture.
- Key config + risks/study: Includes private key in same file (test-only); enables signing and chain verification tests for code-signing EKU.

### `sources/security/gnutls/tests/cert-tests/data/code-signing-cert.pem`
- Purpose/role/deps: Code-signing end-entity cert + private key fixture.
- Key config + risks/study: EKU for code signing; paired with CA fixture to test issuance and purpose enforcement.

### `sources/security/gnutls/tests/cert-tests/data/commonName.cer`
- Purpose/role/deps: Historical cert containing nonstandard/legacy CN extension semantics and MD5 signature.
- Key config + risks/study: Exercises obscure extension OIDs and legacy algorithm warnings; useful for compatibility regression tests.

### `sources/security/gnutls/tests/cert-tests/data/complex-cert.pem`
- Purpose/role/deps: Certificate with heavily escaped/complex DN attributes.
- Key config + risks/study: Targets DN parsing/serialization correctness (escaping, ordering, unusual AVAs) and comparison logic.

### `sources/security/gnutls/tests/cert-tests/data/crit-extensions.pem`
- Purpose/role/deps: Cert with unusual critical private/unknown extensions.
- Key config + risks/study: Must trigger strict critical-extension processing; good negative case for extension dispatcher coverage.

### `sources/security/gnutls/tests/cert-tests/data/crl-demo1.pem`
- Purpose/role/deps: Standard CRL fixture with one revoked serial.
- Key config + risks/study: Includes AKI + CRL Number + revocation entry; baseline for successful CRL parse and revocation match.

### `sources/security/gnutls/tests/cert-tests/data/crl-demo2.pem`
- Purpose/role/deps: CRL fixture with critical delta-CRL indicator (OID 2.5.29.27).
- Key config + risks/study: No revoked certs; tests handling of critical CRL extensions and delta/full CRL semantics.

### `sources/security/gnutls/tests/cert-tests/data/crl-demo3.pem`
- Purpose/role/deps: Large real-world CRL with many revoked entries.
- Key config + risks/study: Stress/perf fixture for CRL parsing, memory behavior, and serial lookup scalability.

### `sources/security/gnutls/tests/cert-tests/data/crq-cert-no-ca-explicit.pem`
- Purpose/role/deps: Certificate containing explicit nonstandard extension sets around CA constraints.
- Key config + risks/study: Tests handling of unusual/private extension OIDs with CA semantics not explicitly standard.

### `sources/security/gnutls/tests/cert-tests/data/crq-cert-no-ca-honor.pem`
- Purpose/role/deps: Variant of above adding key usage / critical flags.
- Key config + risks/study: Used to compare policy “honor extension” behavior versus permissive/legacy interpretation.

### `sources/security/gnutls/tests/cert-tests/data/crq-cert-no-ca.pem`
- Purpose/role/deps: Minimal no-CA semantics variant.
- Key config + risks/study: Good control sample for path-building behavior when CA-indicating metadata is absent/ambiguous.

### `sources/security/gnutls/tests/cert-tests/data/csr-invalid.der`
- Purpose/role/deps: Malformed CSR DER fixture.
- Key config + risks/study: Targets CSR parser robustness (subject/SPKI/signature sections); negative parse and bounds checks.

### `sources/security/gnutls/tests/cert-tests/data/cve-2019-3829.pem`
- Purpose/role/deps: Reproducer fixture tied to CVE-2019-3829 regression testing.
- Key config + risks/study: Realistic chain/certificate pair from code-signing PKI; ensures vulnerability stays fixed across parser/validator changes.

### `sources/security/gnutls/tests/cert-tests/data/dane-test.rr`
- Purpose/role/deps: TLSA DNS record test vector for DANE verification.
- Key config + risks/study: `_443._tcp.www.example.com`, usage `3`, selector `1`, matching `1` with SPKI hash matching ECC cert fixture; validates DANE hash binding.

### `sources/security/gnutls/tests/cert-tests/data/der-key-PBE-SHA1-DES.p8`
- Purpose/role/deps: DER encoded encrypted PKCS#8 private key using legacy PBE (SHA1+DES).
- Key config + risks/study: Legacy crypto compatibility/negative-policy fixture; tests decrypt support and weak-algorithm restrictions.

### `sources/security/gnutls/tests/cert-tests/data/detached.p7b`
- Purpose/role/deps: PKCS#7/CMS detached-signature fixture with embedded certs.
- Key config + risks/study: Exercises contentType/signerInfo parsing and detached payload verification.

### `sources/security/gnutls/tests/cert-tests/data/dsa-pubkey-1018.pem`
- Purpose/role/deps: DSA certificate with atypical/near-boundary parameter sizing.
- Key config + risks/study: Validates permissiveness and parameter size checks in DSA public-key import.

### `sources/security/gnutls/tests/cert-tests/data/dsa.1024.pem`
- Purpose/role/deps: DSA private key (1024) fixture.
- Key config + risks/study: Used by signing/import tests; also policy tests for weak key acceptance/rejection.

### `sources/security/gnutls/tests/cert-tests/data/dsa.2048.pem`
- Purpose/role/deps: DSA private key (2048) fixture.
- Key config + risks/study: Covers larger-parameter private key parsing and operation correctness.

### `sources/security/gnutls/tests/cert-tests/data/dsa.3072.pem`
- Purpose/role/deps: DSA private key (3072) fixture.
- Key config + risks/study: Big-number path coverage and performance envelope test.

### `sources/security/gnutls/tests/cert-tests/data/dup-exts.pem`
- Purpose/role/deps: Certificate with duplicated extensions.
- Key config + risks/study: Critical for duplicate-extension handling policy (reject/first-wins/last-wins); should prevent ambiguous interpretation.

### `sources/security/gnutls/tests/cert-tests/data/enc2pkcs8.pem`
- Purpose/role/deps: Annotated ASN.1 dump + encrypted PKCS#8 (RC2 40-bit PBE) fixture.
- Key config + risks/study: Explicit OID/iteration/salt details make this a decoder conformance vector for weak PKCS#12 PBE schemes.

### `sources/security/gnutls/tests/cert-tests/data/encpkcs8.pem`
- Purpose/role/deps: Annotated encrypted PKCS#8 using 3DES PBE.
- Key config + risks/study: Tests alternate legacy PBE algorithm branch versus RC2 fixture.

### `sources/security/gnutls/tests/cert-tests/data/full.p7b`
- Purpose/role/deps: PKCS#7 “full” fixture with content, certs, signer info.
- Key config + risks/study: Broad CMS parser integration test: content extraction, signer attrs, duplicate cert handling.

### `sources/security/gnutls/tests/cert-tests/data/full.p7b.out`
- Purpose/role/deps: Expected decoded output/reference for `full.p7b`.
- Key config + risks/study: Golden file for regression diffing of parser output fields (signer attrs, cert count, emitted PEM order).

### `sources/security/gnutls/tests/cert-tests/data/funny-spacing.pem`
- Purpose/role/deps: PEM with odd whitespace/tab/trailing-space formatting.
- Key config + risks/study: Robustness test for PEM tokenizer; ensures tolerant parsing without accepting malformed boundaries.

### `sources/security/gnutls/tests/cert-tests/data/gost-cert-ca.pem`
- Purpose/role/deps: GOST R 34.10-2012-512 self-signed CA certificate fixture.
- Key config + risks/study: TC26 params, STREEBOG digest; validates modern GOST-2012 chain anchor parsing.

### `sources/security/gnutls/tests/cert-tests/data/gost-cert-new.pem`
- Purpose/role/deps: GOST-2012-512 end-entity cert issued by test GOST CA.
- Key config + risks/study: SAN localhost + serverAuth; verifies end-to-end GOST-2012 signature checks and AKI/SKI linking.

### `sources/security/gnutls/tests/cert-tests/data/gost-cert-nogost.pem`
- Purpose/role/deps: GOST cert intended for environments lacking curve/algorithm support.
- Key config + risks/study: Explicit “unsupported curve” note in dump; negative path for graceful failure and diagnostics.

### `sources/security/gnutls/tests/cert-tests/data/gost-cert.pem`
- Purpose/role/deps: GOST 34.10-2001 certificate with supported parameters.
- Key config + risks/study: Legacy GOST-2001 interop vector; includes noncritical vendor extension and weak-signature warning context.

### `sources/security/gnutls/tests/cert-tests/data/gost01.p12`
- Purpose/role/deps: GOST-focused PKCS#12 fixture.
- Key config + risks/study: Exercises PFX decode with GOST algorithms and bag extraction of GOST keys/certs.

### `sources/security/gnutls/tests/cert-tests/data/gost12-2.p12`
- Purpose/role/deps: PKCS#12 fixture for GOST12 variant #2.
- Key config + risks/study: Covers PBES2-GOST/TC26 parameter parsing and encrypted key extraction.

### `sources/security/gnutls/tests/cert-tests/data/gost12.p12`
- Purpose/role/deps: PKCS#12 fixture for GOST12 baseline.
- Key config + risks/study: Similar to above; useful to compare parameter-set compatibility branches.

### `sources/security/gnutls/tests/cert-tests/data/gost94-cert.pem`
- Purpose/role/deps: Legacy GOST R 34.10-94 certificate fixture.
- Key config + risks/study: OID-only algorithm IDs and old signature scheme; compatibility + legacy security policy checks.

### `sources/security/gnutls/tests/cert-tests/data/grfc.crt`
- Purpose/role/deps: Real-world Russian GOST CA certificate with rich localized subject and policy extensions.
- Key config + risks/study: Cyrillic fields, multiple policy OIDs, vendor tool extensions; strong fixture for i18n DN parsing and GOST policy logic.

### `sources/security/gnutls/tests/cert-tests/data/inhibit-anypolicy.pem`
- Purpose/role/deps: Certificate with `inhibitAnyPolicy` extension.
- Key config + risks/study: Path policy processing fixture; validates anyPolicy suppression and RFC 5280 policy tree behavior.

### `sources/security/gnutls/tests/cert-tests/data/invalid-date-day.der`
- Purpose/role/deps: DER cert with invalid day component in notBefore.
- Key config + risks/study: Negative date parser test (day out of range).

### `sources/security/gnutls/tests/cert-tests/data/invalid-date-hour.der`
- Purpose/role/deps: DER cert with invalid hour (`24`).
- Key config + risks/study: Ensures strict time-field bounds checking.

### `sources/security/gnutls/tests/cert-tests/data/invalid-date-mins.der`
- Purpose/role/deps: DER cert with invalid minutes.
- Key config + risks/study: Confirms parser rejects minute overflow.

### `sources/security/gnutls/tests/cert-tests/data/invalid-date-month.der`
- Purpose/role/deps: DER cert with invalid month.
- Key config + risks/study: Month-range validation regression test.

### `sources/security/gnutls/tests/cert-tests/data/invalid-date-secs.der`
- Purpose/role/deps: DER cert with invalid seconds.
- Key config + risks/study: Second-range validation regression test.

### `sources/security/gnutls/tests/cert-tests/data/invalid-sig.pem`
- Purpose/role/deps: Certificate chain where signature bytes are invalid.
- Key config + risks/study: Must parse but fail cryptographic verification; separates structural validity from signature validity.

### `sources/security/gnutls/tests/cert-tests/data/invalid-sig2.pem`
- Purpose/role/deps: Invalid-signature variant using mismatched signature algorithm semantics.
- Key config + risks/study: Tests verifier correctness across AlgorithmIdentifier interpretation.

### `sources/security/gnutls/tests/cert-tests/data/invalid-sig3.pem`
- Purpose/role/deps: Invalid signature / tbsCertificate algorithm mismatch variant.
- Key config + risks/study: Useful for detecting algorithm confusion bugs in verification code.

### `sources/security/gnutls/tests/cert-tests/data/invalid-sig4.pem`
- Purpose/role/deps: Real-world-style certificate with altered/invalid signature.
- Key config + risks/study: Stresses verifier against high-entropy production-like cert structures.

### `sources/security/gnutls/tests/cert-tests/data/invalid-sig5.pem`
- Purpose/role/deps: RSA-PSS/legacy mixed-signature invalid fixture.
- Key config + risks/study: Checks strictness of signature verification under parameterized signature schemes.

### `sources/security/gnutls/tests/cert-tests/data/key-ca-1234.p8`
- Purpose/role/deps: Password-encrypted PKCS#8 CA private key fixture (password likely “1234” in tests).
- Key config + risks/study: Used for decrypt-path tests and wrong-password failure handling.

### `sources/security/gnutls/tests/cert-tests/data/key-ca-dsa.pem`
- Purpose/role/deps: DSA CA private key fixture with log preface text.
- Key config + risks/study: Tests tolerant key-loader behavior when non-PEM preamble lines exist.

### `sources/security/gnutls/tests/cert-tests/data/key-ca-empty.p8`
- Purpose/role/deps: Unencrypted PKCS#8 key fixture.
- Key config + risks/study: Baseline import path; compare behavior with encrypted variants.

### `sources/security/gnutls/tests/cert-tests/data/key-ca-null.p8`
- Purpose/role/deps: Encrypted PKCS#8 fixture likely with null/edge PBE parameters.
- Key config + risks/study: Tests parser handling of uncommon/degenerate encryption parameter choices.

### `sources/security/gnutls/tests/cert-tests/data/key-ca.pem`
- Purpose/role/deps: Traditional PKCS#1 RSA private key fixture for CA.
- Key config + risks/study: Reference key for sign/verify tests and format-conversion paths.

### `sources/security/gnutls/tests/cert-tests/data/key-corpus-rc2-1.p12`
- Purpose/role/deps: PKCS#12 corpus sample using RC2-based encryption.
- Key config + risks/study: Fuzz/regression input for legacy cipher handling, PBES params, and bag parsing.

### `sources/security/gnutls/tests/cert-tests/data/key-corpus-rc2-1.p12.out`
- Purpose/role/deps: Expected decode output for `key-corpus-rc2-1.p12`.
- Key config + risks/study: Documents unsupported schema notes and extracted key metadata; golden behavior for parser updates.

### `sources/security/gnutls/tests/cert-tests/data/key-corpus-rc2-2.p12`
- Purpose/role/deps: Second RC2-heavy PKCS#12 corpus sample.
- Key config + risks/study: Additional malformed/edge combinations for robustness and crash resistance.

### `sources/security/gnutls/tests/cert-tests/data/key-corpus-rc2-3.p12`
- Purpose/role/deps: Third RC2 corpus sample with different param permutations.
- Key config + risks/study: Expands negative/compat test surface for RC2/PBE and nested safe-bags.

### `sources/security/gnutls/tests/cert-tests/data/key-dsa.pem`
- Purpose/role/deps: DSA private key fixture (traditional format).
- Key config + risks/study: Used by DSA sign and import tests; check parameter consistency with cert fixtures.

### `sources/security/gnutls/tests/cert-tests/data/key-ecc.p8`
- Purpose/role/deps: EC private key in PKCS#8 wrapper.
- Key config + risks/study: P-curve parameters embedded; format-conversion pair with `key-ecc.pem`.

### `sources/security/gnutls/tests/cert-tests/data/key-ecc.pem`
- Purpose/role/deps: Traditional SEC1 EC private key.
- Key config + risks/study: Confirms parser supports both SEC1 and PKCS#8 forms for same key material.

### `sources/security/gnutls/tests/cert-tests/data/key-gost01-2-enc.p8`
- Purpose/role/deps: Encrypted GOST 2001 PKCS#8 private key.
- Key config + risks/study: PBES2-GOST28147 parameters; used for decrypt/import of GOST keys.

### `sources/security/gnutls/tests/cert-tests/data/key-gost01-2-enc.p8.txt`
- Purpose/role/deps: Decoded reference metadata for previous file.
- Key config + risks/study: Contains cipher/OID/iteration/curve/public key ids; canonical expected parse details.

### `sources/security/gnutls/tests/cert-tests/data/key-gost01-2.p8`
- Purpose/role/deps: Plain GOST 2001 PKCS#8 key.
- Key config + risks/study: Baseline for unencrypted GOST key import.

### `sources/security/gnutls/tests/cert-tests/data/key-gost01-2.p8.txt`
- Purpose/role/deps: Human-readable decode output for `key-gost01-2.p8`.
- Key config + risks/study: Useful to verify deterministic key-id/pin derivations.

### `sources/security/gnutls/tests/cert-tests/data/key-gost01.p8`
- Purpose/role/deps: Alternate GOST 2001 key (different param set).
- Key config + risks/study: Expands coverage of CryptoPro parameter-set handling.

### `sources/security/gnutls/tests/cert-tests/data/key-gost01.p8.txt`
- Purpose/role/deps: Decode reference for `key-gost01.p8`.
- Key config + risks/study: Documents curve/digest/param set and expected public-key identifiers.

### `sources/security/gnutls/tests/cert-tests/data/key-gost12-256-2-enc.p8`
- Purpose/role/deps: Encrypted GOST 2012-256 key (TC26Z PBES).
- Key config + risks/study: Tests GOST12 encrypted PKCS#8 decrypt path and OID recognition.

### `sources/security/gnutls/tests/cert-tests/data/key-gost12-256-2-enc.p8.txt`
- Purpose/role/deps: Decoded metadata for previous encrypted GOST12 key.
- Key config + risks/study: Reference for salt/iteration/cipher and key-id derivation correctness.

### `sources/security/gnutls/tests/cert-tests/data/key-gost12-256-2.p8`
- Purpose/role/deps: Unencrypted GOST12-256 key variant.
- Key config + risks/study: Input for plain PKCS#8 GOST12 import path.

### `sources/security/gnutls/tests/cert-tests/data/key-gost12-256-2.p8.txt`
- Purpose/role/deps: Decode reference for `key-gost12-256-2.p8`.
- Key config + risks/study: Confirms expected curve/digest/IDs for regression comparison.

### `sources/security/gnutls/tests/cert-tests/data/key-gost12-256.p8`
- Purpose/role/deps: Another GOST12-256 key (different curve family).
- Key config + risks/study: Tests support for CryptoPro-XchA + TC26-Z combinations.

### `sources/security/gnutls/tests/cert-tests/data/key-gost12-256.p8.txt`
- Purpose/role/deps: Decode reference for `key-gost12-256.p8`.
- Key config + risks/study: Key pin/ids and domain parameters provide expected-output oracle.

### `sources/security/gnutls/tests/cert-tests/data/key-gost12-512.p8`
- Purpose/role/deps: GOST12-512 private key fixture.
- Key config + risks/study: Covers 512-bit parameter paths beyond GOST12-256 fixtures.

### `sources/security/gnutls/tests/cert-tests/data/key-illegal-rsa-pss.pem`
- Purpose/role/deps: Intentionally illegal RSA-PSS private key (e.g., impossible salt length).
- Key config + risks/study: Contains full key dump plus validation-failure context; ensures strict RSA-PSS key parameter sanity checks.

### `sources/security/gnutls/tests/cert-tests/data/key-illegal.pem`
- Purpose/role/deps: RSA private key fixture with inconsistent parameters.
- Key config + risks/study: Includes explicit “private key parameters validation failed”; negative test for key consistency validation.

### `sources/security/gnutls/tests/cert-tests/data/key-invalid1.der`
- Purpose/role/deps: Corrupted/invalid private key DER fixture.
- Key config + risks/study: Parser fuzz-regression sample for bounds/ASN.1 structural rejection.

### `sources/security/gnutls/tests/cert-tests/data/key-invalid2.der`
- Purpose/role/deps: Invalid DER key sample #2 (likely DSA domain param corruption).
- Key config + risks/study: Exercises resilience against malformed integer/sequence fields.

### `sources/security/gnutls/tests/cert-tests/data/key-invalid3.der`
- Purpose/role/deps: Invalid DER key sample #3.
- Key config + risks/study: Short/truncated structures test defensive parsing and error returns.

### `sources/security/gnutls/tests/cert-tests/data/key-invalid4.der`
- Purpose/role/deps: Invalid DER key sample #4 (EdDSA-ish OID context).
- Key config + risks/study: Tests unsupported/garbled key body detection.

### `sources/security/gnutls/tests/cert-tests/data/key-invalid5.der`
- Purpose/role/deps: Invalid DER key sample #5.
- Key config + risks/study: Minimal malformed structure to hit early ASN.1 failure branches.

### `sources/security/gnutls/tests/cert-tests/data/key-invalid6.der`
- Purpose/role/deps: Large malformed PKCS#1 key sample.
- Key config + risks/study: Stresses big-integer parsing and consistency checks before use.

### `sources/security/gnutls/tests/cert-tests/data/key-mldsa-inconsistent.pem`
- Purpose/role/deps: ML-DSA private key fixture with internal inconsistency (PQ crypto path).
- Key config + risks/study: Very large key blob intended to fail integrity/consistency checks; validates post-quantum key validation logic.

### `sources/security/gnutls/tests/cert-tests/data/key-mldsa-inconsistent1.pem`
- Purpose/role/deps: Another inconsistent ML-DSA key variant.
- Key config + risks/study: Near-duplicate with subtle byte differences; useful for differential validation tests.

### `sources/security/gnutls/tests/cert-tests/data/key-mldsa-inconsistent2.pem`
- Purpose/role/deps: Inconsistent ML-DSA fixture variant #2.
- Key config + risks/study: Exercises parser+validator separation for PQ key formats.

### `sources/security/gnutls/tests/cert-tests/data/key-mldsa-inconsistent3.pem`
- Purpose/role/deps: Inconsistent ML-DSA fixture variant #3.
- Key config + risks/study: Additional negative sample to ensure no acceptance due to partial-field validation.

### `sources/security/gnutls/tests/cert-tests/data/key-mldsa44-both.pem`
- Purpose/role/deps: ML-DSA-44 private key containing seed + expanded material.
- Key config + risks/study: Positive/normal PQ key fixture for full representation import/export tests.

### `sources/security/gnutls/tests/cert-tests/data/key-mldsa44-expanded.pem`
- Purpose/role/deps: ML-DSA-44 expanded-only private key fixture.
- Key config + risks/study: Verifies support for expanded representation independent of seed form.

### `sources/security/gnutls/tests/cert-tests/data/key-mldsa44-seed.pem`
- Purpose/role/deps: ML-DSA-44 seed-only private key fixture.
- Key config + risks/study: Tests deterministic expansion from seed and canonical serialization behavior.

### `sources/security/gnutls/tests/cert-tests/data/key-mldsa65-both.pem`
- Purpose/role/deps: ML-DSA-65 key with both seed and expanded data.
- Key config + risks/study: Higher security level PQ fixture; validates parameter-set-specific parsing.

### `sources/security/gnutls/tests/cert-tests/data/key-mldsa65-expanded.pem`
- Purpose/role/deps: ML-DSA-65 expanded-only key fixture.
- Key config + risks/study: Ensures expanded-only import works across parameter set 65.

### `sources/security/gnutls/tests/cert-tests/data/key-mldsa65-seed.pem`
- Purpose/role/deps: ML-DSA-65 seed-only key fixture.
- Key config + risks/study: Seed-mode PQ key handling and derivation determinism test vector.

