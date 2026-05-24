# Research: sources/security/gnutls/tests/cert-tests/data/srv-public-localhost-signed.gpg

Source group: `group-026713-c0bf82e25edb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `key-mldsa87-both.pem`
- **Purpose / key data:** ML-DSA-87 private key test vector in PKCS#8 (`PRIVATE KEY`), “both” variant likely carrying full key material representation used by PQ parsing tests.
- **Deps / integration / risks / study:** Used by GnuTLS cert/key loaders for post-quantum key decode paths; risk is parser mismatch between seed/expanded encodings; compare with `-expanded` and `-seed` files to verify canonicalization logic.

### `key-mldsa87-expanded.pem`
- **Purpose / key data:** ML-DSA-87 PKCS#8 private key in expanded form (large body, explicit expanded secret/state data).
- **Deps / integration / risks / study:** Exercises PQ ASN.1 decoding and internal key-size handling; risk is acceptance/rejection inconsistency vs “both” and “seed” forms; study expected equivalence at derived public key level.

### `key-mldsa87-seed.pem`
- **Purpose / key data:** Minimal ML-DSA-87 PKCS#8 key carrying only seed material.
- **Deps / integration / risks / study:** Validates seed-based reconstruction path in key import; risk is incorrect expansion or weak validation of short payloads; study deterministic seed->expanded mapping behavior.

### `key-rsa-pss-raw.pem`
- **Purpose / key data:** Raw PKCS#1 RSA private key (`BEGIN RSA PRIVATE KEY`) for PSS-related tests.
- **Deps / integration / risks / study:** Baseline RSA parser input for comparison with wrapped PKCS#8 PSS form; risk is accidental algorithm-context loss when imported generically.

### `key-rsa-pss.pem`
- **Purpose / key data:** PKCS#8 `PRIVATE KEY` carrying RSA key plus RSASSA-PSS algorithm parameters.
- **Deps / integration / risks / study:** Exercises AlgorithmIdentifier/PSS parameter decoding in PKCS#8 path; risk is wrong default hash/salt interpretation; compare against `key-rsa-pss-raw.pem`.

### `key-subca-dsa.pem`
- **Purpose / key data:** DSA sub-CA private key, prefixed by extra text (`Setting log level to 2`) to test tolerant PEM scanning.
- **Deps / integration / risks / study:** Tests parser resilience to leading noise + DSA key decode; risk is strict PEM readers failing or mis-parsing; study whitespace/noise handling boundaries.

### `key-subca.pem`
- **Purpose / key data:** RSA private key used as sub-CA key fixture.
- **Deps / integration / risks / study:** Supports chain-building/signing tests; risk is confusion with similarly named DSA variant; study key-to-certificate pairing in test scripts.

### `key-subsubca.pem`
- **Purpose / key data:** Smaller RSA private key for deeper intermediate CA (“sub-sub-CA”) scenarios.
- **Deps / integration / risks / study:** Used for multi-hop chain/pathlen tests; risk is weak-key assumptions leaking into production logic (must stay test-only).

### `key-user.pem`
- **Purpose / key data:** End-entity RSA private key fixture.
- **Deps / integration / risks / study:** Drives user-cert/key association tests; risk is accidental mismatch with chain cert subjects; verify used only with corresponding user cert.

### `key-utf8-1.p12`
- **Purpose / key data:** Binary PKCS#12 blob with UTF-8-bearing metadata/attributes.
- **Deps / integration / risks / study:** Exercises PKCS#12 import, string decoding, safe-bag traversal; risk is charset handling bugs and parser overreads on complex blobs.

### `key-utf8-2.p12`
- **Purpose / key data:** Second UTF-8 PKCS#12 corpus variant for robustness coverage.
- **Deps / integration / risks / study:** Complements UTF-8 normalization/path tests; risk is differential behavior across near-duplicate encodings; compare parsing outcomes with `key-utf8-1.p12`.

### `long-dns.pem`
- **Purpose / key data:** X.509 certificate with very long CN/O/OU/SAN DNS names.
- **Deps / integration / risks / study:** Targets DN/SAN length handling and buffer limits; risk is truncation, overflow, or hostname-check bugs.

### `long-oids.pem`
- **Purpose / key data:** Human-readable certificate dump + PEM containing many unknown/long enterprise OIDs.
- **Deps / integration / risks / study:** Tests extension OID parsing/printing and unknown-extension retention; risk is OID length parsing errors and output buffer issues.

### `long-serial.pem`
- **Purpose / key data:** Certificate with long serial number and mixed SAN types.
- **Deps / integration / risks / study:** Exercises serial parsing/formatting and SAN decoding; risk is integer truncation/sign issues for serial comparisons.

### `mac-sha512.p12`
- **Purpose / key data:** PKCS#12 using SHA-512 MAC settings.
- **Deps / integration / risks / study:** Verifies MAC algorithm selection and PFX integrity checks; risk is unsupported MAC fallback or incorrect digest negotiation.

### `mem-leak.p12`
- **Purpose / key data:** PKCS#12 corpus historically tied to leak detection.
- **Deps / integration / risks / study:** Used in regression tests for allocation/free paths during failed parse; risk is reintroduced leaks under malformed nested bags.

### `multi-value-dn.pem`
- **Purpose / key data:** Certificate with multi-valued RDNs (`O=...+O=...`, `CN=...+CN=...`).
- **Deps / integration / risks / study:** Tests DN parser/serializer and equality logic for multi-AVA RDNs; risk is canonicalization bugs affecting policy/name matching.

### `name-constraints-ip.pem`
- **Purpose / key data:** Certificate chain fixture including name constraints with IP constraints.
- **Deps / integration / risks / study:** Exercises RFC 5280 name constraints enforcement on DNS/email/IP; risk is incorrect subtree checks or critical-extension handling.

### `name-constraints-ip2.pem`
- **Purpose / key data:** CA certificate dump + PEM with explicit permitted IPv4/IPv6 prefixes in Name Constraints.
- **Deps / integration / risks / study:** Tests IP mask length parsing and matching semantics; risk is prefix-length off-by-one and IPv6 normalization bugs.

### `no-ca-or-pathlen.pem`
- **Purpose / key data:** Legacy cert where BasicConstraints CA/pathLen semantics are edge-case (“CA:FALSE”, no pathlen), plus deprecated MD5 signature.
- **Deps / integration / risks / study:** Validates strict interpretation of CA capability independent of signature age; risk is treating non-CA certs as issuers.

### `no-salt.p12`
- **Purpose / key data:** PKCS#12 variant crafted around missing/zero salt conditions.
- **Deps / integration / risks / study:** Tests PBES/PBKDF parameter validation; risk is accepting weak/invalid KDF params or crashing on absent salt.

### `noclient.p12`
- **Purpose / key data:** PKCS#12 designed for client-auth usage edge cases (name suggests missing client-usable cert constraints).
- **Deps / integration / risks / study:** Exercises key-purpose filtering and bag selection; risk is choosing wrong cert from bundle.

### `openpgp-invalid10.pub`
- **Purpose / key data:** Minimal malformed OpenPGP public key packet data.
- **Deps / integration / risks / study:** Fuzzer-like negative input for OpenPGP parser; risk is OOB read/loop on truncated packet metadata.

### `openpgp-invalid11.pub`
- **Purpose / key data:** Another malformed OpenPGP public-key corpus.
- **Deps / integration / risks / study:** Broadens invalid packet-structure coverage; risk is inconsistent error mapping or memory faults.

### `openpgp-invalid9.pub`
- **Purpose / key data:** Corrupted/truncated OpenPGP blob for failure-path tests.
- **Deps / integration / risks / study:** Ensures graceful reject behavior; study parser state-machine transitions at EOF boundaries.

### `openssl-3des.p8`
- **Purpose / key data:** OpenSSL-generated encrypted PKCS#8 using PBES2 + 3DES-CBC.
- **Deps / integration / risks / study:** Interop fixture for OpenSSL-compatible PKCS#8 decryption; risk is cipher/OID mapping mismatch.

### `openssl-3des.p8.txt`
- **Purpose / key data:** Metadata companion: cipher `3DES-CBC`, PBES2 schema, salt, iterations.
- **Deps / integration / risks / study:** Used as oracle for expected parser output; helpful for validating decoded PBES2 params exactly.

### `openssl-aes128.p8`
- **Purpose / key data:** Encrypted PKCS#8 using PBES2 + AES-128-CBC.
- **Deps / integration / risks / study:** Tests AES128 PKCS#8 interop and KDF parameter parsing; risk is IV/salt length misinterpretation.

### `openssl-aes128.p8.txt`
- **Purpose / key data:** Companion expected info (AES-128-CBC, OID, salt, iter=2048).
- **Deps / integration / risks / study:** Output-golden file for certtool/parser tests.

### `openssl-aes256.p8`
- **Purpose / key data:** Encrypted PKCS#8 using PBES2 + AES-256-CBC.
- **Deps / integration / risks / study:** Similar to AES128 but checks AES256 OID path; risk is fallback to wrong key size.

### `openssl-aes256.p8.txt`
- **Purpose / key data:** Companion expected info for AES-256 PKCS#8 parameters.
- **Deps / integration / risks / study:** Golden output used for deterministic parser verification.

### `openssl-invalid-time-format.pem`
- **Purpose / key data:** Certificate with malformed/nonstandard ASN.1 time encoding in validity.
- **Deps / integration / risks / study:** Validates strict time parser behavior; risk is accepting invalid dates or misparsing timezone offsets.

### `openssl-key-ecc.p8`
- **Purpose / key data:** Unencrypted ECC private key in PKCS#8 (secp384r1-like size/profile).
- **Deps / integration / risks / study:** Exercises EC PKCS#8 decode and curve OID handling; risk is wrong curve binding.

### `openssl-keyid.p7b`
- **Purpose / key data:** PKCS#7 signedData using signer identifier by **subject key identifier**.
- **Deps / integration / risks / study:** Tests non-issuer/serial signer lookup path; risk is verifier failing to locate signer cert.

### `openssl-keyid.p7b.out`
- **Purpose / key data:** Expected parse/verify output for `openssl-keyid.p7b` (attrs, cert count, extracted objects).
- **Deps / integration / risks / study:** Golden file for regression; study signer-ID resolution and attribute decoding.

### `openssl.p12`
- **Purpose / key data:** Large OpenSSL-produced PKCS#12 bundle with certs/keys/attributes.
- **Deps / integration / risks / study:** End-to-end PKCS#12 compatibility corpus; risk is failures in complex bag nesting and friendlyName/localKeyId handling.

### `openssl.p7b`
- **Purpose / key data:** OpenSSL PKCS#7 signedData (ECDSA signer) with attached data and cert chain.
- **Deps / integration / risks / study:** Tests generic PKCS#7 import/signature verification paths.

### `openssl.p7b.out`
- **Purpose / key data:** Expected analysis output for `openssl.p7b`.
- **Deps / integration / risks / study:** Regression oracle for signer fields, signed attributes, and cert extraction.

### `p7-combined.out`
- **Purpose / key data:** Large expected PKCS#7 combined output (multiple certs/objects).
- **Deps / integration / risks / study:** Golden reference for complex parse pipelines; risk is brittle text formatting comparisons if tools change output layout.

### `p8key-illegal.pem`
- **Purpose / key data:** Encrypted PKCS#8 deliberately using illegal/unsupported parameters.
- **Deps / integration / risks / study:** Negative test for PBES parameter validation; risk is silent acceptance of invalid encryption descriptors.

### `pbes1-no-salt.p12`
- **Purpose / key data:** PKCS#12 using PBES1 with absent/empty salt edge case.
- **Deps / integration / risks / study:** Exercises legacy PBES1 validation; risk is weak-security acceptance or parser instability.

### `pbmac1-simple.p12`
- **Purpose / key data:** PKCS#12 with PBMAC1-protected integrity (simple valid case).
- **Deps / integration / risks / study:** Baseline PBMAC1 implementation check; compare with mutated PBMAC1 variants below.

### `pbmac1_256_256.bad-iter.p12`
- **Purpose / key data:** PBMAC1 case with intentionally bad iteration count encoding/value.
- **Deps / integration / risks / study:** Ensures strict KDF iteration validation; risk is DoS via huge/signed/zero iteration mishandling.

### `pbmac1_256_256.bad-salt.p12`
- **Purpose / key data:** PBMAC1 case with invalid salt field (e.g., malformed/placeholder).
- **Deps / integration / risks / study:** Tests salt parsing strictness; risk is use of attacker-controlled default/empty salt.

### `pbmac1_256_256.extended-mac.p12`
- **Purpose / key data:** PBMAC1 with MAC length/structure extended beyond expected.
- **Deps / integration / risks / study:** Validates MAC length checks; risk is buffer overread/acceptance of noncanonical MACs.

### `pbmac1_256_256.good.p12`
- **Purpose / key data:** Known-good PBMAC1 SHA-256/256 profile.
- **Deps / integration / risks / study:** Positive control for PBMAC1 regression matrix.

### `pbmac1_256_256.no-len.p12`
- **Purpose / key data:** PBMAC1 with missing expected length field(s).
- **Deps / integration / risks / study:** ASN.1 robustness test; risk is implicit-length confusion and decode ambiguity.

### `pbmac1_256_256.short-len.p12`
- **Purpose / key data:** PBMAC1 with short/incorrect DER length.
- **Deps / integration / risks / study:** Tests length underflow handling; risk is truncated-object acceptance.

### `pbmac1_256_256.truncated-mac.p12`
- **Purpose / key data:** PBMAC1 with MAC bytes intentionally truncated.
- **Deps / integration / risks / study:** Verifies integrity failure path and no partial-compare bugs.

### `pbmac1_512_256.good.p12`
- **Purpose / key data:** Valid PBMAC1 profile using SHA-512 digest with 256-bit output policy.
- **Deps / integration / risks / study:** Confirms algorithm agility (digest/output-size combinations).

### `pbmac1_512_512.good.p12`
- **Purpose / key data:** Valid PBMAC1 SHA-512 full-length profile.
- **Deps / integration / risks / study:** Completes PBMAC1 positive coverage for high-strength parameters.

### `pkcs1-pad-broken.pem`
- **Purpose / key data:** Certificate chain where RSA signature PKCS#1 v1.5 padding is intentionally broken (first cert).
- **Deps / integration / risks / study:** Negative verification test for strict PKCS#1 padding checks; risk is signature-forgery acceptance if lax.

### `pkcs1-pad-broken2.pem`
- **Purpose / key data:** Another broken-padding RSA cert sample (different size/profile).
- **Deps / integration / risks / study:** Broadens failure coverage across key sizes.

### `pkcs1-pad-broken3.pem`
- **Purpose / key data:** Third broken-padding corpus including CA-like cert.
- **Deps / integration / risks / study:** Ensures verifier rejects malformed signatures even on CA certs.

### `pkcs1-pad-ok.pem`
- **Purpose / key data:** Matching valid counterpart to `pkcs1-pad-broken.pem`.
- **Deps / integration / risks / study:** Confirms test harness distinguishes broken vs valid signatures correctly.

### `pkcs1-pad-ok2.pem`
- **Purpose / key data:** Valid counterpart to `pkcs1-pad-broken2.pem`.
- **Deps / integration / risks / study:** Positive control for parser/verifier behavior on similar legacy-style certs.

### `pkcs12_2certs.p12`
- **Purpose / key data:** PKCS#12 bundle containing two certificates (and likely key material).
- **Deps / integration / risks / study:** Tests multi-cert bag enumeration and selection logic.

### `pkcs12_5certs.p12`
- **Purpose / key data:** PKCS#12 bundle with larger certificate set.
- **Deps / integration / risks / study:** Stresses scaling in bag parsing and chain extraction; risk is fixed-size assumptions.

### `pkcs7-cat-ca.pem`
- **Purpose / key data:** Microsoft root CA certificate with detailed textual dump; used in PKCS#7/certificate parsing contexts.
- **Deps / integration / risks / study:** Exercises very large RSA key/cert extension parsing and printing; risk is old SHA1-root handling policy interactions.

### `pkcs7-chain-endcert-key.pem`
- **Purpose / key data:** End-entity RSA private key + full key parameters for PKCS#7 chain tests.
- **Deps / integration / risks / study:** Used to sign/verify chain-material scenarios; risk is mismatch with chain cert if test wiring breaks.

### `pkcs7-chain-root.pem`
- **Purpose / key data:** Root CA certificate for PKCS#7 chain validation fixture.
- **Deps / integration / risks / study:** Trust anchor in chain test set (`pkcs7-chain.pem`); risk is accidental reliance on test-only root outside harness.

### `pkcs7-chain.pem`
- **Purpose / key data:** Three-cert chain (end-entity, intermediate, root) in one PEM.
- **Deps / integration / risks / study:** Tests chain-order handling and path construction from concatenated PEM blocks.

### `pkcs7-detached.txt`
- **Purpose / key data:** Plain detached content string (`Hello there. How are you?`).
- **Deps / integration / risks / study:** Input payload for detached PKCS#7 signature verification tests.

### `pkcs7-eddsa-sig.p7s`
- **Purpose / key data:** Detached PKCS#7/CMS signature using Ed25519 signer cert.
- **Deps / integration / risks / study:** Exercises EdDSA CMS signature support and signer cert resolution.

### `pkcs7.smime`
- **Purpose / key data:** S/MIME message container (base64 PKCS#7 MIME entity).
- **Deps / integration / risks / study:** Tests MIME envelope parsing + CMS decode; risk is line-wrap/header parsing regressions.

### `pkcs8-eddsa.pem`
- **Purpose / key data:** Minimal Ed25519 private key in PKCS#8.
- **Deps / integration / risks / study:** Baseline EdDSA private-key import path for PKCS#8.

### `pkcs8-eddsa.pem.txt`
- **Purpose / key data:** Companion decoded key info (curve, private scalar, public X, key IDs/PIN).
- **Deps / integration / risks / study:** Golden reference for expected parse fields from `pkcs8-eddsa.pem`.

### `pkcs8-invalid1.der`
- **Purpose / key data:** Malformed DER PKCS#8 encrypted-key corpus (mutation set #1).
- **Deps / integration / risks / study:** Negative parser robustness/fuzz regression; risk is crash, leak, or excessive CPU.

### `pkcs8-invalid10.der`
- **Purpose / key data:** Small malformed PKCS#8 DER with broken parameter structure.
- **Deps / integration / risks / study:** Targets short-object boundary checks and ASN.1 length validation.

### `pkcs8-invalid11.der`
- **Purpose / key data:** Malformed PKCS#8 DER with unusual PBES/PBKDF fields.
- **Deps / integration / risks / study:** Ensures consistent reject codes for invalid algorithm params.

### `pkcs8-invalid2.der`
- **Purpose / key data:** Invalid DER variant focusing PBES1 parameter inconsistencies.
- **Deps / integration / risks / study:** Tests KDF/salt/iter sanity checks under binary corruption.

### `pkcs8-invalid3.der`
- **Purpose / key data:** Near-duplicate invalid DER corpus variant to catch parser-state differences.
- **Deps / integration / risks / study:** Useful for differential parser behavior detection across code paths.

### `pkcs8-invalid4.der`
- **Purpose / key data:** Invalid DER with altered cipher OID/param mix.
- **Deps / integration / risks / study:** Guards against accepting unsupported/contradictory encryption parameters.

### `pkcs8-invalid5.der`
- **Purpose / key data:** Invalid DER with edge iteration/salt encodings.
- **Deps / integration / risks / study:** Reject-path robustness and error classification test.

### `pkcs8-invalid6.der`
- **Purpose / key data:** Invalid DER with zero-length/empty critical fields.
- **Deps / integration / risks / study:** Checks null/empty handling; risk is null dereference.

### `pkcs8-invalid7.der`
- **Purpose / key data:** Invalid DER mutation sibling to 4/6 class.
- **Deps / integration / risks / study:** Ensures parser remains deterministic under similar corruption.

### `pkcs8-invalid8.der`
- **Purpose / key data:** Compound malformed PKCS#8 blob with duplicated/contradictory structures.
- **Deps / integration / risks / study:** Stress test for nested ASN.1 parser state recovery.

### `pkcs8-invalid9.der`
- **Purpose / key data:** Truncated/garbled encrypted PKCS#8 DER.
- **Deps / integration / risks / study:** EOF handling test; risk is overread when expected ciphertext absent.

### `pkcs8-pbes1-des-md5.pem`
- **Purpose / key data:** Encrypted PKCS#8 using legacy PBES1 DES+MD5.
- **Deps / integration / risks / study:** Validates backward compatibility for obsolete schemes; risk is policy allowing weak crypto unexpectedly.

### `pkcs8-pbes2-sha256.pem`
- **Purpose / key data:** Encrypted PKCS#8 using PBES2 with SHA-256-based KDF and AES.
- **Deps / integration / risks / study:** Modern interop baseline; compare with PBES1 case to verify policy gates.

### `privkey1.pem`
- **Purpose / key data:** RSA private key with rich textual breakdown (modulus/exponents/CRT params).
- **Deps / integration / risks / study:** Key-import + pretty-print fixture; useful for validating key-ID/PIN derivation.

### `privkey2.pem`
- **Purpose / key data:** Concatenated CA certificate plus RSA private key.
- **Deps / integration / risks / study:** Tests mixed-object PEM file scanning and object selection order.

### `privkey3.pem`
- **Purpose / key data:** EC private key (`BEGIN EC PRIVATE KEY`) on P-256 style curve.
- **Deps / integration / risks / study:** Exercises legacy EC key format import (non-PKCS#8).

### `provable-dsa2048-fips.pem`
- **Purpose / key data:** DSA-2048 private key with explicit FIPS provable prime generation validation parameters (seed/hash).
- **Deps / integration / risks / study:** Checks DSA parameter import + validation-param retention; risk is dropping provenance fields.

### `provable-dsa2048.pem`
- **Purpose / key data:** DSA-2048 key with provable parameters (non-FIPS-labeled variant).
- **Deps / integration / risks / study:** Companion to FIPS variant; compare parser outputs and key IDs.

### `provable2048.pem`
- **Purpose / key data:** RSA-2048 private key with “validation parameters” metadata block.
- **Deps / integration / risks / study:** Tests parser tolerance for certtool-annotated key dumps and canonical PEM extraction.

### `provable3072.pem`
- **Purpose / key data:** RSA-3072 private key with large CRT components and validation metadata.
- **Deps / integration / risks / study:** High-size key parsing/performance regression coverage.

### `pubkey-ecc256.pem`
- **Purpose / key data:** EC P-256 public key with text dump and PEM.
- **Deps / integration / risks / study:** Public-key import/export and pin generation reference vector.

### `pubkey-eddsa.pem`
- **Purpose / key data:** Ed25519 public key with fingerprint/PIN metadata.
- **Deps / integration / risks / study:** EdDSA public-key handling baseline.

### `rfc4134-4.5.p7b`
- **Purpose / key data:** CMS/PKCS#7 sample from RFC 4134 section 4.5 (`sample text` signed data).
- **Deps / integration / risks / study:** Standards-conformance vector for classic CMS parsing/verification.

### `rfc4134-ca-rsa.pem`
- **Purpose / key data:** RFC4134-related CA certificate (CarlRSA) used by sample signedData.
- **Deps / integration / risks / study:** Chain anchor for RFC sample verification.

### `rfc4490.p7b`
- **Purpose / key data:** PKCS#7 sample with GOST algorithms (RFC 4490 style).
- **Deps / integration / risks / study:** Exercises GOST OID/algorithm support path; risk is unsupported-algorithm graceful failure.

### `rfc4490.p7b.out`
- **Purpose / key data:** Expected decode output for `rfc4490.p7b` (signer DN, serial, algorithm).
- **Deps / integration / risks / study:** Golden output for GOST parser regression checks.

### `sha256.p12`
- **Purpose / key data:** PKCS#12 corpus emphasizing SHA-256 integrity/MAC path.
- **Deps / integration / risks / study:** Confirms SHA-256 MAC verification and bag parse interoperability.

### `simple-policy.pem`
- **Purpose / key data:** Certificate containing a simple certificate policy extension.
- **Deps / integration / risks / study:** Tests policy extension parsing/propagation; risk is policy OID mis-evaluation.

### `single-ca.p7b`
- **Purpose / key data:** PKCS#7 signedData containing a single CA certificate and signer attributes.
- **Deps / integration / risks / study:** Validates minimal cert-set handling and signer metadata extraction.

### `single-ca.p7b.out`
- **Purpose / key data:** Expected textual output for `single-ca.p7b`.
- **Deps / integration / risks / study:** Regression oracle for one-cert PKCS#7 behavior.

### `srv-public-127.0.0.1-signed.gpg`
- **Purpose / key data:** OpenPGP public key block with UID `127.0.0.1`, signed.
- **Deps / integration / risks / study:** Used for OpenPGP key import/signature checks tied to host identity mapping.

### `srv-public-all-signed.gpg`
- **Purpose / key data:** OpenPGP public key with multiple signed UIDs (`localhost` + `127.0.0.1`).
- **Deps / integration / risks / study:** Tests multi-UID selection and signature verification logic.

### `srv-public-localhost-signed.gpg`
- **Purpose / key data:** OpenPGP public key signed for `localhost`.
- **Deps / integration / risks / study:** Complements hostname-specific OpenPGP verification tests.

### `srv-public.gpg`
- **Purpose / key data:** Unspecified/multi-UID OpenPGP public key fixture.
- **Deps / integration / risks / study:** Baseline OpenPGP public key import corpus; compare against signed variants.

### `srv-secret.gpg`
- **Purpose / key data:** Corresponding OpenPGP private key block for server identities.
- **Deps / integration / risks / study:** Enables signature generation/round-trip tests with `srv-public*.gpg`; risk is handling secret-key packets securely in tests.

### `subpkt-leak.pub`
- **Purpose / key data:** Tiny malformed OpenPGP packet intended to trigger subpacket parsing edge cases.
- **Deps / integration / risks / study:** Regression for parser leak/crash issues in OpenPGP subpacket handling.

### `template-crq.pem`
- **Purpose / key data:** Template-style certificate (issued short-term) often used with CSR generation/templating tests.
- **Deps / integration / risks / study:** Exercises template-driven field population and extension defaults.

### `template-date.pem`
- **Purpose / key data:** Certificate with intentionally inconsistent validity dates (notBefore later than notAfter style edge).
- **Deps / integration / risks / study:** Date-validation negative test; risk is accepting nonsensical validity windows.

### `template-dates-after2038.pem`
- **Purpose / key data:** Certificate with GeneralizedTime dates beyond year 2038.
- **Deps / integration / risks / study:** Tests 32-bit time_t boundary robustness and generalized-time support.

### `template-dn.pem`
- **Purpose / key data:** Template cert focused on uncommon DN attributes (`surname`, `street`) and DN encoding.
- **Deps / integration / risks / study:** DN OID mapping/canonicalization test.

### `template-generalized.pem`
- **Purpose / key data:** Certificate using GeneralizedTime validity (2051–2055 range).
- **Deps / integration / risks / study:** Ensures generalized-time parsing and printing round-trips correctly.

### `template-krb5name-full.pem`
- **Purpose / key data:** Cert with multiple Kerberos principal SAN otherName entries plus DNS/IP/email SANs (full textual dump).
- **Deps / integration / risks / study:** Tests KRB5 SAN decoding and constraint matching; risk is incorrect principal parsing.

### `template-krb5name.pem`
- **Purpose / key data:** PEM form of Kerberos SAN template certificate.
- **Deps / integration / risks / study:** Companion parse input for KRB5 SAN logic without verbose annotations.

### `template-long-dns-crq.pem`
- **Purpose / key data:** PKCS#10 CSR with extremely long DN/SAN values and requested extensions.
- **Deps / integration / risks / study:** CSR parser/generator boundary test for long strings and extension request handling.

### `template-nc.pem`
- **Purpose / key data:** Certificate template containing Name Constraints extension (permitted/excluded sets across DNS/IP/email).
- **Deps / integration / risks / study:** Path validation rule test for name-constraints enforcement; risk is criticality mis-handling.

### `template-othername-xmpp.pem`
- **Purpose / key data:** Certificate with SAN `otherName` values for XMPP-style identifiers.
- **Deps / integration / risks / study:** Tests parsing of XMPP OID-based otherName entries and string extraction.

### `template-othername.pem`
- **Purpose / key data:** Certificate with diverse `otherName` SAN encodings (multiple OIDs/values).
- **Deps / integration / risks / study:** Broad otherName ASN.1 coverage; risk is decoder confusion across heterogeneous types.

### `template-overflow.pem`
- **Purpose / key data:** Certificate crafted for overflow/bounds stress (very long/edge validity + SAN data).
- **Deps / integration / risks / study:** Defensive parser regression for integer/buffer safety in certificate decode and display paths.

