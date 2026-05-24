# Research: sources/security/openssl/test/certs/server-ecdsa-brainpoolP256r1-cert.pem

Source group: `group-027108-92025882f26a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/security/openssl/test/certs/ext-timeSpecification-periodic.pem`
- Purpose/role: Test certificate for custom/edge extension parsing, likely around periodic `timeSpecification` encoding.
- Key config/deps: X.509 PEM; unusual extension bytes in cert body; consumed by OpenSSL cert/verify tests.
- Risks/study: Nonstandard extension may trigger parser regressions; decode with `openssl x509 -text` to confirm exact OID semantics.

### `sources/security/openssl/test/certs/ext-userNotice.pem`
- Purpose/role: Fixture for `certificatePolicies`/`userNotice` extension handling.
- Key config/deps: PEM cert with policy-notice-like payload (including mixed string encodings); used by extension decode tests.
- Risks/study: Encoding edge cases (BMP/UTF8/malformed text) are high-risk for policy parser bugs.

### `sources/security/openssl/test/certs/fake-gp.pem`
- Purpose/role: Realistic long-form cert fixture (government/health-style profile) for parser/validation robustness.
- Key config/deps: Dense extension set (AIA/CRLDP/policies/SAN/subject attrs); standalone PEM input.
- Risks/study: High complexity increases risk of hidden assumptions in path/extension processing.

### `sources/security/openssl/test/certs/goodcn1-cert.pem`
- Purpose/role: “Good” name-constraints fixture (leaf cert variant 1).
- Key config/deps: Multiple CNs + SAN (`IP=192.168.0.1`); pairs with `goodcn1-key.pem`; issued by test NC CA.
- Risks/study: CN-vs-SAN matching behavior and odd CN entries are the main verification edge.

### `sources/security/openssl/test/certs/goodcn1-key.pem`
- Purpose/role: Private key for `goodcn1-cert.pem`.
- Key config/deps: Unencrypted PKCS#8 RSA key; used in signing/handshake fixtures.
- Risks/study: Test-only key material; avoid accidental reuse outside test tree.

### `sources/security/openssl/test/certs/goodcn2-cert.pem`
- Purpose/role: Second “good” NC leaf cert fixture.
- Key config/deps: PEM cert signed by `Test NC CA 1`; pairs with `goodcn2-key.pem`.
- Risks/study: Used to verify expected-accept paths under NC logic.

### `sources/security/openssl/test/certs/goodcn2-chain.pem`
- Purpose/role: Prebuilt chain bundle for `goodcn2` tests.
- Key config/deps: Concatenated PEMs (leaf + intermediate); feeds `-untrusted`/chain-building tests.
- Risks/study: Chain order and inclusion materially affect test outcomes.

### `sources/security/openssl/test/certs/goodcn2-key.pem`
- Purpose/role: Private key for `goodcn2-cert.pem`.
- Key config/deps: Unencrypted PKCS#8 RSA key.
- Risks/study: Same key-handling caution as other fixtures.

### `sources/security/openssl/test/certs/grfc.pem`
- Purpose/role: Non-ASCII/locale-heavy cert fixture (Cyrillic/GOST profile) for internationalization and algorithm support.
- Key config/deps: GOST-family identifiers and Cyrillic DN fields; standalone PEM.
- Risks/study: Good for testing ASN.1 string handling and non-RSA/ECDSA algorithm plumbing.

### `sources/security/openssl/test/certs/interCA.key`
- Purpose/role: RSA private key for `interCA.pem`.
- Key config/deps: Traditional RSA private key format.
- Risks/study: Key/cert alignment needed for chain fixtures (`leaf*`, `roots.pem`).

### `sources/security/openssl/test/certs/interCA.pem`
- Purpose/role: Intermediate CA certificate in the `rootCA -> interCA -> subinterCA/leaf` test hierarchy.
- Key config/deps: CA basic constraints + key usage; signed by rootCA.
- Risks/study: Critical in path-length and issuer/AKID-SKID chain tests.

### `sources/security/openssl/test/certs/invalid-cert.pem`
- Purpose/role: Negative fixture (`TRUSTED CERTIFICATE`) for invalid/edge trust processing.
- Key config/deps: Trusted-cert wrapper plus likely problematic attributes.
- Risks/study: Ensures rejection paths and error reporting stay stable.

### `sources/security/openssl/test/certs/key-pass-12345.pem`
- Purpose/role: Encrypted private key fixture.
- Key config/deps: PKCS#8 `ENCRYPTED PRIVATE KEY`; passphrase implied by filename (`12345`).
- Risks/study: Used for password callback/decryption test paths; weak passphrase intentional.

### `sources/security/openssl/test/certs/leaf-chain.pem`
- Purpose/role: Multi-cert chain bundle for path-building tests.
- Key config/deps: Concatenated leaf/intermediate/root(-like) certs; includes duplicates/variants.
- Risks/study: Exposes chain selection behavior and duplicate-candidate handling.

### `sources/security/openssl/test/certs/leaf-encrypted.key`
- Purpose/role: Encrypted key fixture for leaf identity.
- Key config/deps: PKCS#8 encrypted private key.
- Risks/study: Validates key decryption flow and failure modes when passphrase missing/wrong.

### `sources/security/openssl/test/certs/leaf.key`
- Purpose/role: Unencrypted leaf private RSA key.
- Key config/deps: Traditional RSA key, matches `leaf.pem`.
- Risks/study: Baseline key-loading path fixture.

### `sources/security/openssl/test/certs/leaf.pem`
- Purpose/role: Leaf certificate in root/intermediate chain tests.
- Key config/deps: Signed by `subinterCA`; pairs with `leaf.key`.
- Risks/study: Used to confirm standard end-entity validation behavior.

### `sources/security/openssl/test/certs/many-constraints.pem`
- Purpose/role: Stress fixture for very large Name Constraints extension sets.
- Key config/deps: Huge permitted/excluded subtree lists (`t*.test`, `x*.test`), CA profile.
- Risks/study: Memory/perf bounds, parser limits, and constraint evaluation complexity.

### `sources/security/openssl/test/certs/many-names1.pem`
- Purpose/role: Stress fixture with many subject RDN/email entries plus SANs.
- Key config/deps: Extremely large DN/email list and SAN block.
- Risks/study: Tests decoding scalability and name-matching performance/limits.

### `sources/security/openssl/test/certs/many-names2.pem`
- Purpose/role: SAN-heavy stress cert variant (larger SAN set than `many-names1`).
- Key config/deps: Massive `subjectAltName` list (`t0..t1024.test` style).
- Risks/study: Boundary behavior for SAN parsing and hostname matcher loops.

### `sources/security/openssl/test/certs/many-names3.pem`
- Purpose/role: Mixed DN/email-heavy stress variant with very large identity lists.
- Key config/deps: Large combined subject/email content; reduced extension set vs SAN-heavy variant.
- Risks/study: Good for ASN.1 size/offset handling and parser resilience.

### `sources/security/openssl/test/certs/mkcert.sh`
- Purpose/role: Core generator script used to build test cert/key fixtures.
- Key config/deps: Functions: `key`, `req`, `cert`, `genroot`, `genca`, `genee*`, `genct`, `genpc`; env knobs `DAYS`, `OPENSSL_SIGALG`, `OPENSSL_KEYALG`, `OPENSSL_KEYBITS`, `REQMASK`, `NC`; depends on `openssl`, and for CT path `go` + `ctutil/sctgen`.
- Risks/study: Process substitution and dynamic extfile assembly are fragile; serial reuse (`-set_serial 1/2`) is intentional for tests; CT generator path introduces external toolchain dependency.

### `sources/security/openssl/test/certs/nc-uri-cert.pem`
- Purpose/role: Name constraints URI-focused leaf fixture.
- Key config/deps: SAN contains URI forms (`foo://...`, `bar://...`); signed under NC CA 4.
- Risks/study: URI subtree matching rules are subtle and easy to regress.

### `sources/security/openssl/test/certs/nca+anyEKU.pem`
- Purpose/role: Trusted cert fixture with explicit “any EKU” trust metadata.
- Key config/deps: `TRUSTED CERTIFICATE` encoding carries trust attributes beyond plain X.509.
- Risks/study: Confirms trust-object parsing and EKU policy interpretation.

### `sources/security/openssl/test/certs/nca+serverAuth.pem`
- Purpose/role: Trusted cert constrained to serverAuth trust use.
- Key config/deps: Trusted wrapper with serverAuth trust bits.
- Risks/study: Used to verify purpose filtering at chain terminal.

### `sources/security/openssl/test/certs/ncca-cert.pem`
- Purpose/role: Name-constraints CA fixture (broad NC patterns).
- Key config/deps: NC extension with DNS/email/IP-like constraints; pairs with `ncca-key.pem`.
- Risks/study: Central for permitted/excluded subtree correctness tests.

### `sources/security/openssl/test/certs/ncca-key.pem`
- Purpose/role: Private key for `ncca-cert.pem`.
- Key config/deps: Unencrypted RSA PKCS#8.
- Risks/study: Test-only sensitive material.

### `sources/security/openssl/test/certs/ncca1-cert.pem`
- Purpose/role: NC CA variant 1 fixture.
- Key config/deps: Includes NCs and long validity; pairs with `ncca1-key.pem`.
- Risks/study: Variant coverage for parser and evaluator behavior.

### `sources/security/openssl/test/certs/ncca1-key.pem`
- Purpose/role: Private key for `ncca1-cert.pem`.
- Key config/deps: Unencrypted RSA key.
- Risks/study: Same key handling caveat.

### `sources/security/openssl/test/certs/ncca2-cert.pem`
- Purpose/role: NC CA variant 2 emphasizing “bad” namespace constraints.
- Key config/deps: Constraints oriented to `bad.*`; pairs with `ncca2-key.pem`.
- Risks/study: Negative-match expectation fixture.

### `sources/security/openssl/test/certs/ncca2-key.pem`
- Purpose/role: Private key for `ncca2-cert.pem`.
- Key config/deps: Unencrypted RSA key.
- Risks/study: Test key only.

### `sources/security/openssl/test/certs/ncca3-cert.pem`
- Purpose/role: NC sub-CA fixture signed by NC CA 1.
- Key config/deps: CA cert with its own NC extension (`good.net`/`ok.good.com` style).
- Risks/study: Exercises NC inheritance through multi-level paths.

### `sources/security/openssl/test/certs/ncca3-key.pem`
- Purpose/role: Private key for `ncca3-cert.pem`.
- Key config/deps: Unencrypted RSA key.
- Risks/study: As above.

### `sources/security/openssl/test/certs/ncca4-cert.pem`
- Purpose/role: NC CA 4 fixture with URI/name-constraint interplay.
- Key config/deps: Minimal NC extension (`good.org`) and CA bits; pairs with `ncca4-key.pem`.
- Risks/study: Used with `nc-uri-cert.pem` for URI constraint semantics.

### `sources/security/openssl/test/certs/ncca4-key.pem`
- Purpose/role: Private key for `ncca4-cert.pem`.
- Key config/deps: Unencrypted RSA key.
- Risks/study: Test-only key material.

### `sources/security/openssl/test/certs/nccaothername-cert.pem`
- Purpose/role: NC CA fixture targeting `otherName` SAN type.
- Key config/deps: Name constraints include `otherName` OID content; pairs with `nccaothername-key.pem`.
- Risks/study: `otherName` handling is niche and parser-sensitive.

### `sources/security/openssl/test/certs/nccaothername-key.pem`
- Purpose/role: Private key for `nccaothername-cert.pem`.
- Key config/deps: Unencrypted RSA key.
- Risks/study: Standard fixture-key caution.

### `sources/security/openssl/test/certs/nroot+anyEKU.pem`
- Purpose/role: Trusted root fixture with anyEKU trust.
- Key config/deps: Trusted wrapper around root cert.
- Risks/study: Confirms root-purpose override behavior.

### `sources/security/openssl/test/certs/nroot+serverAuth.pem`
- Purpose/role: Trusted root constrained to serverAuth.
- Key config/deps: Trusted metadata for purpose filtering.
- Risks/study: Distinguishes CA EKU vs trust-purpose semantics.

### `sources/security/openssl/test/certs/p256-ee-rsa-ca-cert.pem`
- Purpose/role: P-256 end-entity cert signed by RSA CA (cross-algorithm fixture).
- Key config/deps: EC P-256 SPKI, RSA-signed certificate; pairs with `p256-ee-rsa-ca-key.pem`.
- Risks/study: Useful for mixed key/signer algorithm interoperability.

### `sources/security/openssl/test/certs/p256-ee-rsa-ca-key.pem`
- Purpose/role: P-256 private key for `p256-ee-rsa-ca-cert.pem`.
- Key config/deps: EC PKCS#8 key.
- Risks/study: Ensures EC key loading in mixed-chain tests.

### `sources/security/openssl/test/certs/p256-server-cert.pem`
- Purpose/role: P-256 ECDSA server cert under P-384 test root.
- Key config/deps: ECDSA cert with SAN/CN server identity; pairs with `p256-server-key.pem`.
- Risks/study: Cross-curve chain validation fixture.

### `sources/security/openssl/test/certs/p256-server-key.pem`
- Purpose/role: P-256 server private key.
- Key config/deps: EC PKCS#8 key.
- Risks/study: Baseline ECDSA key fixture.

### `sources/security/openssl/test/certs/p384-root-key.pem`
- Purpose/role: P-384 ECDSA root private key.
- Key config/deps: EC key for `p384-root.pem`.
- Risks/study: Root signing fixture for ECDSA test paths.

### `sources/security/openssl/test/certs/p384-root.pem`
- Purpose/role: Self-signed P-384 ECDSA root CA.
- Key config/deps: CA basic constraints + SKID/AKID.
- Risks/study: Root anchor for ECDSA-only path tests.

### `sources/security/openssl/test/certs/p384-server-cert.pem`
- Purpose/role: P-384 server cert signed by P-384 root.
- Key config/deps: ECDSA EE cert; pairs with `p384-server-key.pem`.
- Risks/study: Same-curve reference fixture for ECDSA validation.

### `sources/security/openssl/test/certs/p384-server-key.pem`
- Purpose/role: Private key for `p384-server-cert.pem`.
- Key config/deps: EC P-384 PKCS#8 key.
- Risks/study: Standard test key handling.

### `sources/security/openssl/test/certs/pathlen.pem`
- Purpose/role: CA cert with explicit path length constraints.
- Key config/deps: CA profile with policy fields and likely pathLen in constraints context.
- Risks/study: Used for chain-depth enforcement and failure expectations.

### `sources/security/openssl/test/certs/pc1-cert.pem`
- Purpose/role: Proxy certificate fixture (RFC 3820 style), level 1.
- Key config/deps: Contains `proxyCertInfo`; pairs with `pc1-key.pem`.
- Risks/study: Proxy path validation is specialized and regression-prone.

### `sources/security/openssl/test/certs/pc1-key.pem`
- Purpose/role: Private key for proxy cert `pc1-cert.pem`.
- Key config/deps: Unencrypted RSA key.
- Risks/study: Used in proxy chain generation/verification tests.

### `sources/security/openssl/test/certs/pc2-cert.pem`
- Purpose/role: Multi-level proxy certificate fixture (proxy 2).
- Key config/deps: Subject includes stacked proxy CNs; pairs with `pc2-key.pem`.
- Risks/study: Tests delegated proxy chain semantics.

### `sources/security/openssl/test/certs/pc2-key.pem`
- Purpose/role: Private key for `pc2-cert.pem`.
- Key config/deps: Unencrypted RSA key.
- Risks/study: Test-only secret.

### `sources/security/openssl/test/certs/pc5-cert.pem`
- Purpose/role: Another proxy cert variant (`proxy 5`) for policy/path coverage.
- Key config/deps: Proxy extension variant and subject stacking; pairs with `pc5-key.pem`.
- Risks/study: Confirms handling of different proxy policies/depths.

### `sources/security/openssl/test/certs/pc5-key.pem`
- Purpose/role: Private key for `pc5-cert.pem`.
- Key config/deps: Unencrypted RSA key.
- Risks/study: Standard key exposure caution.

### `sources/security/openssl/test/certs/pkitsta.pem`
- Purpose/role: Long-lived trust anchor fixture (“PKITS-style” trust anchor).
- Key config/deps: Self-signed CA with policy/basic constraints.
- Risks/study: Core anchor for conformance-style validation vectors.

### `sources/security/openssl/test/certs/root+anyEKU.pem`
- Purpose/role: Trusted root with anyEKU trust attribute.
- Key config/deps: `TRUSTED CERTIFICATE` with trust object metadata.
- Risks/study: Checks trust-purpose mapping in verifier.

### `sources/security/openssl/test/certs/root+clientAuth.pem`
- Purpose/role: Trusted root constrained to clientAuth.
- Key config/deps: Trusted wrapper includes clientAuth trust flag.
- Risks/study: Prevents unintended serverAuth acceptance in purpose tests.

### `sources/security/openssl/test/certs/root+serverAuth.pem`
- Purpose/role: Trusted root constrained to serverAuth.
- Key config/deps: Trusted wrapper includes serverAuth trust flag.
- Risks/study: Purpose filter coverage.

### `sources/security/openssl/test/certs/root-anyEKU.pem`
- Purpose/role: Alternate naming variant of root anyEKU trusted fixture.
- Key config/deps: Same trust-object pattern.
- Risks/study: Redundant fixture names may confuse manual selection.

### `sources/security/openssl/test/certs/root-cert-768.pem`
- Purpose/role: Weak/legacy-size RSA root cert fixture (768-bit key).
- Key config/deps: Small modulus, self-signed CA.
- Risks/study: Intended for security-level rejection tests.

### `sources/security/openssl/test/certs/root-cert-md5.pem`
- Purpose/role: Root cert signed with MD5.
- Key config/deps: Legacy signature algorithm (`md5WithRSAEncryption`).
- Risks/study: Negative/legacy acceptance-path testing for signature algorithm policies.

### `sources/security/openssl/test/certs/root-cert-rsa2.pem`
- Purpose/role: Root cert fixture using RSASSA-PKCS1-v1_5 with explicit params encoding variant.
- Key config/deps: Looks like alternate SPKI/alg encoding for compatibility checks.
- Risks/study: Parser/interoperability edge around algorithm identifiers.

### `sources/security/openssl/test/certs/root-cert.pem`
- Purpose/role: Primary baseline RSA root CA fixture.
- Key config/deps: Self-signed, CA:true, SKID/AKID, long validity.
- Risks/study: Core trust anchor for many server/CA test certs.

### `sources/security/openssl/test/certs/root-cert2.pem`
- Purpose/role: Secondary baseline root CA fixture (different key material/subject naming variant).
- Key config/deps: Self-signed CA.
- Risks/study: Used where dual-root differentiation is needed.

### `sources/security/openssl/test/certs/root-clientAuth.pem`
- Purpose/role: Trusted root constrained to clientAuth (alternate naming).
- Key config/deps: Trusted wrapper with clientAuth bits.
- Risks/study: Same purpose-filter test vector class.

### `sources/security/openssl/test/certs/root-cross-cert.pem`
- Purpose/role: Cross-certificate for root CA signed by “Cross Root”.
- Key config/deps: Issuer differs from subject root; enables alternate trust paths.
- Risks/study: Important for cross-sign chain-building/path preference tests.

### `sources/security/openssl/test/certs/root-ed25519.pem`
- Purpose/role: Ed25519 root cert fixture including textual decode preface.
- Key config/deps: Contains both `openssl x509 -text` dump and PEM block; with matching `.privkey`/`.pubkey`.
- Risks/study: Mixed text+PEM file consumers must read PEM safely; useful for docs and regression snapshots.

### `sources/security/openssl/test/certs/root-ed25519.privkey.pem`
- Purpose/role: Ed25519 private key for `root-ed25519.pem`.
- Key config/deps: PKCS#8 key.
- Risks/study: Key used for algorithm-specific signing tests.

### `sources/security/openssl/test/certs/root-ed25519.pubkey.pem`
- Purpose/role: Ed25519 public key fixture.
- Key config/deps: SPKI PEM.
- Risks/study: Used for key decode/compare utilities independent of certs.

### `sources/security/openssl/test/certs/root-ed448-cert.pem`
- Purpose/role: ED448 root CA certificate fixture.
- Key config/deps: Ed448 self-signed CA, long validity; pairs with `root-ed448-key.pem`.
- Risks/study: Covers modern Edwards algorithm support path.

### `sources/security/openssl/test/certs/root-ed448-key.pem`
- Purpose/role: ED448 private key.
- Key config/deps: PKCS#8 Ed448 key.
- Risks/study: Needed for Ed448 sign/verify regression tests.

### `sources/security/openssl/test/certs/root-expired.pem`
- Purpose/role: Expired root certificate fixture.
- Key config/deps: NotAfter predates NotBefore-window tests (intentionally expired).
- Risks/study: Validates time-check enforcement and trust-anchor expiration behavior.

### `sources/security/openssl/test/certs/root-key-768.pem`
- Purpose/role: Private key for 768-bit root fixture.
- Key config/deps: RSA private key matching `root-cert-768.pem`.
- Risks/study: Weak key fixture should never leak into non-test use.

### `sources/security/openssl/test/certs/root-key.pem`
- Purpose/role: Private key for main `root-cert.pem`.
- Key config/deps: Unencrypted RSA key.
- Risks/study: Shared across many generated fixtures; accidental modification breaks broad test set.

### `sources/security/openssl/test/certs/root-key2.pem`
- Purpose/role: Private key for `root-cert2.pem`.
- Key config/deps: Alternate RSA keypair.
- Risks/study: Needed for dual-root scenario coverage.

### `sources/security/openssl/test/certs/root-ml-dsa-44-cert.pem`
- Purpose/role: Post-quantum ML-DSA-44 root certificate fixture.
- Key config/deps: Very large cert/signature payload; algorithm OIDs from emerging PQC profiles; pairs with `root-ml-dsa-44-key.pem`.
- Risks/study: Size/performance and parser-limit stress; strong candidate for boundary bugs.

### `sources/security/openssl/test/certs/root-ml-dsa-44-key.pem`
- Purpose/role: ML-DSA-44 private key fixture.
- Key config/deps: Very large PKCS#8-like key representation.
- Risks/study: Memory handling and PEM parser robustness tests.

### `sources/security/openssl/test/certs/root-name2.pem`
- Purpose/role: Root cert with alternate subject name (“Root Cert 2”).
- Key config/deps: Standard RSA self-signed CA.
- Risks/study: Distinguished-name matching and multi-root identity disambiguation.

### `sources/security/openssl/test/certs/root-nonca.pem`
- Purpose/role: Root-like cert without CA basic constraints assert (or with conflicting profile).
- Key config/deps: Presents as trust anchor candidate but non-CA semantics.
- Risks/study: Verifier behavior for non-CA trust anchors is a known edge.

### `sources/security/openssl/test/certs/root-noserver.pem`
- Purpose/role: Trusted root explicitly not trusted for server usage.
- Key config/deps: Trusted wrapper with non-server trust metadata.
- Risks/study: Validates purpose denial behavior.

### `sources/security/openssl/test/certs/root-serverAuth.pem`
- Purpose/role: Trusted root for serverAuth only.
- Key config/deps: Trusted metadata with serverAuth intent.
- Risks/study: Purpose scoping fixture.

### `sources/security/openssl/test/certs/root2+clientAuth.pem`
- Purpose/role: `root2` trust fixture limited to clientAuth.
- Key config/deps: Trusted wrapper around root2 cert.
- Risks/study: Confirms per-anchor purpose isolation.

### `sources/security/openssl/test/certs/root2+serverAuth.pem`
- Purpose/role: `root2` trust fixture limited to serverAuth.
- Key config/deps: Trusted metadata variant.
- Risks/study: Companion to clientAuth variant for differential testing.

### `sources/security/openssl/test/certs/root2-serverAuth.pem`
- Purpose/role: Alternate naming of root2 serverAuth-trusted fixture.
- Key config/deps: Trusted wrapper data same class as `root2+serverAuth.pem`.
- Risks/study: Naming overlap can cause fixture selection mistakes.

### `sources/security/openssl/test/certs/rootCA.key`
- Purpose/role: Traditional RSA private key for verbose `rootCA.pem` fixture set.
- Key config/deps: Matches `rootCA.pem` and chain files using AU/Internet Widgits naming.
- Risks/study: Anchor key for legacy chain fixtures.

### `sources/security/openssl/test/certs/rootCA.pem`
- Purpose/role: Root CA fixture with embedded human-readable certificate dump plus PEM.
- Key config/deps: Includes full textual parse and PEM; subject `C=AU...CN=rootCA`.
- Risks/study: Dual-format file can trip naive PEM readers if they expect PEM-only input.

### `sources/security/openssl/test/certs/rootcert.pem`
- Purpose/role: Baseline root cert fixture used by classic server example chain.
- Key config/deps: Self-signed RSA root (`Root CA`), likely pairs with `rootkey.pem`.
- Risks/study: Fundamental anchor for legacy test cases.

### `sources/security/openssl/test/certs/rootkey.pem`
- Purpose/role: Private key matching `rootcert.pem`.
- Key config/deps: Unencrypted RSA PKCS#8.
- Risks/study: Keep confined to tests.

### `sources/security/openssl/test/certs/roots.pem`
- Purpose/role: Bundle of root/intermediate-like certs for chain-store loading tests.
- Key config/deps: Multi-PEM concatenation.
- Risks/study: Bundle ordering and duplicate subjects influence chain resolution behavior.

### `sources/security/openssl/test/certs/sca+anyEKU.pem`
- Purpose/role: Sub-CA trusted fixture with anyEKU trust.
- Key config/deps: Trusted wrapper on sub-CA cert.
- Risks/study: Confirms trust on intermediates/sub-CAs when explicitly trusted.

### `sources/security/openssl/test/certs/sca+clientAuth.pem`
- Purpose/role: Sub-CA trusted only for clientAuth.
- Key config/deps: Trusted cert metadata.
- Risks/study: Purpose filtering at non-root trust anchor level.

### `sources/security/openssl/test/certs/sca+serverAuth.pem`
- Purpose/role: Sub-CA trusted only for serverAuth.
- Key config/deps: Trusted wrapper metadata.
- Risks/study: Companion differential vector to clientAuth variant.

### `sources/security/openssl/test/certs/sca-anyEKU.pem`
- Purpose/role: Alternate naming of sub-CA anyEKU trusted fixture.
- Key config/deps: Same trust-object class.
- Risks/study: Redundant naming increases fixture confusion risk.

### `sources/security/openssl/test/certs/sca-cert.pem`
- Purpose/role: Plain sub-CA certificate (non-trusted-wrapper variant).
- Key config/deps: CA cert signed by root, with EKU extension present.
- Risks/study: Distinguishes plain X.509 from `TRUSTED CERTIFICATE` behavior.

### `sources/security/openssl/test/certs/sca-clientAuth.pem`
- Purpose/role: Sub-CA trusted for clientAuth (alternate naming variant).
- Key config/deps: Trusted wrapper.
- Risks/study: Purpose enforcement test vector.

### `sources/security/openssl/test/certs/sca-serverAuth.pem`
- Purpose/role: Sub-CA trusted for serverAuth (alternate naming variant).
- Key config/deps: Trusted wrapper.
- Risks/study: Purpose enforcement counterpart.

### `sources/security/openssl/test/certs/server-cecdsa-cert.pem`
- Purpose/role: Server cert using compressed EC public key encoding.
- Key config/deps: EE cert for compressed-key decode path; pairs with `server-cecdsa-key.pem`.
- Risks/study: Compressed point support and interoperability edge.

### `sources/security/openssl/test/certs/server-cecdsa-key.pem`
- Purpose/role: EC private key for compressed ECDSA server cert.
- Key config/deps: `EC PRIVATE KEY` format.
- Risks/study: Key/cert must remain aligned for compressed-point tests.

### `sources/security/openssl/test/certs/server-dsa-cert.pem`
- Purpose/role: DSA server certificate fixture.
- Key config/deps: DSA SPKI and signatures; pairs with `server-dsa-key.pem`, optional pubkey fixture.
- Risks/study: Legacy algorithm path coverage; often disabled at higher security levels.

### `sources/security/openssl/test/certs/server-dsa-key.pem`
- Purpose/role: Private DSA key for server DSA cert.
- Key config/deps: PKCS#8 DSA key with domain parameters.
- Risks/study: Legacy algorithm handling path.

### `sources/security/openssl/test/certs/server-dsa-pubkey.pem`
- Purpose/role: Standalone DSA public key fixture.
- Key config/deps: SPKI PEM.
- Risks/study: Used for key-parse and public-key operations independent of cert.

### `sources/security/openssl/test/certs/server-ecdsa-brainpoolP256r1-cert.pem`
- Purpose/role: Server cert on BrainpoolP256r1 curve.
- Key config/deps: ECDSA cert using Brainpool OIDs; pairs with corresponding key.
- Risks/study: Non-NIST curve interoperability and curve-policy support tests.

### `sources/security/openssl/test/certs/server-ecdsa-brainpoolP256r1-key.pem`
- Purpose/role: BrainpoolP256r1 private key.
- Key config/deps: EC PKCS#8 key.
- Risks/study: Validates brainpool curve key loading/signing.

### `sources/security/openssl/test/certs/server-ecdsa-cert.pem`
- Purpose/role: Baseline ECDSA server cert.
- Key config/deps: P-256 style EE cert; pairs with `server-ecdsa-key.pem`.
- Risks/study: Common positive path for ECDSA TLS/cert verify tests.

### `sources/security/openssl/test/certs/server-ecdsa-key.pem`
- Purpose/role: Private key for baseline ECDSA server cert.
- Key config/deps: EC PKCS#8 key.
- Risks/study: Standard fixture key.

### `sources/security/openssl/test/certs/server-ed25519-cert.pem`
- Purpose/role: Ed25519 server certificate fixture.
- Key config/deps: Ed25519 SPKI/signature; pairs with `server-ed25519-key.pem`.
- Risks/study: EdDSA certificate algorithm path coverage.

### `sources/security/openssl/test/certs/server-ed25519-key.pem`
- Purpose/role: Ed25519 private key.
- Key config/deps: PKCS#8 key.
- Risks/study: Supports Ed25519 signing/handshake tests.

### `sources/security/openssl/test/certs/server-ed448-cert.pem`
- Purpose/role: Ed448 server certificate fixture.
- Key config/deps: Ed448 cert with SAN CN-like alias; pairs with `server-ed448-key.pem`.
- Risks/study: Less common algorithm path, useful for coverage breadth.

### `sources/security/openssl/test/certs/server-ed448-key.pem`
- Purpose/role: Ed448 private key fixture.
- Key config/deps: PKCS#8 Ed448 key.
- Risks/study: Algorithm-specific decode/sign tests.

### `sources/security/openssl/test/certs/server-ml-dsa-44-cert.pem`
- Purpose/role: ML-DSA-44 server/end-entity certificate fixture.
- Key config/deps: Very large PQC cert and signature payload; pairs with `server-ml-dsa-44-key.pem`.
- Risks/study: Stresses verifier memory, ASN.1 size handling, and PQC OID plumbing.

### `sources/security/openssl/test/certs/server-ml-dsa-44-key.pem`
- Purpose/role: ML-DSA-44 private key for server cert.
- Key config/deps: Large private key encoding.
- Risks/study: Parser robustness/performance and key-operation path testing.

### `sources/security/openssl/test/certs/server-pss-cert.pem`
- Purpose/role: RSA-PSS server cert fixture.
- Key config/deps: SPKI/signature uses RSA-PSS context; pairs with `server-pss-key.pem`.
- Risks/study: PSS parameter handling and compatibility with verifier policies.

### `sources/security/openssl/test/certs/server-pss-key.pem`
- Purpose/role: RSA-PSS private key fixture.
- Key config/deps: PKCS#8 with RSA-PSS algorithm identifiers.
- Risks/study: Ensures key loader honors RSA-PSS parameterized keys.

### `sources/security/openssl/test/certs/server-pss-restrict-cert.pem`
- Purpose/role: RSA-PSS cert with restrictive PSS parameters.
- Key config/deps: Explicit PSS hash/MGF/salt constraints; pairs with restricted key.
- Risks/study: Critical for rejecting incompatible signature parameter combinations.

### `sources/security/openssl/test/certs/server-pss-restrict-key.pem`
- Purpose/role: RSA-PSS restricted private key.
- Key config/deps: Key algorithm parameters encode restrictions.
- Risks/study: Tests strict parameter matching in signing/verification.

### `sources/security/openssl/test/certs/server-trusted.pem`
- Purpose/role: Trusted-wrapper form of baseline `servercert.pem`.
- Key config/deps: `TRUSTED CERTIFICATE` + trust attributes.
- Risks/study: Distinguishes object-store trust metadata from plain cert behavior.

### `sources/security/openssl/test/certs/servercert.pem`
- Purpose/role: Baseline RSA server end-entity cert fixture (`server.example`).
- Key config/deps: Signed by test root, SAN includes `server.example`.
- Risks/study: Core positive-path server certificate used across many verify/TLS tests.

