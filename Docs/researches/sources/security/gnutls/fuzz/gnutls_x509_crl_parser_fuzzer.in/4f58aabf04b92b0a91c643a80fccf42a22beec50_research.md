# Research: sources/security/gnutls/fuzz/gnutls_x509_crl_parser_fuzzer.in/4f58aabf04b92b0a91c643a80fccf42a22beec50

Source group: `group-026610-85684f5d48ff`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/security/gnutls/fuzz/gnutls_x509_crl_parser_fuzzer.in/027756c2bcbe9c7e40d84f1d95a1096869d2b88a`
- **Purpose:** Seed looks like a DER X.509 CRL targeting normal CRL decode plus RSA-PSS parameter parsing.
- **Important symbols/configuration:** Issuer `CN=CA-`; `thisUpdate=2018-09-16 13:35:42Z`; `nextUpdate=9999-12-31 23:59:59Z`; includes revoked entry; CRL extensions include AKI (`2.5.29.35`) and CRL-number-like field (`2.5.29.20`); signature algorithm appears RSA-PSS with SHA-256/MGF1 params.
- **Dependencies:** ASN.1 DER length/tag parser, DN parser, UTCTime/GeneralizedTime handling, CRL entry decode, extension decode, RSA-PSS AlgorithmIdentifier decode.
- **Integration role:** Exercises a “mostly valid, parameterized crypto” path in `gnutls_x509_crl_parser_fuzzer`.
- **Risks:** PSS param nesting and very large time values are classic parser edge cases (bounds/validation mistakes).
- **Study notes:** Good sample for stepping through `AlgorithmIdentifier` + extension handling order before signature bytes are consumed.

### FILE: `sources/security/gnutls/fuzz/gnutls_x509_crl_parser_fuzzer.in/444a5c0edcfed360801be0cb99e1898e12c218d7`
- **Purpose:** Human-readable issuer-heavy CRL seed with one revoked cert and SHA1-with-RSA style signature metadata.
- **Important symbols/configuration:** Issuer includes `C=NN`, long `O`/`CN` strings (“Nothern Nowhere Trust Anchor”); update window in 2010; revoked serial present; extension `2.5.29.20` appears set to integer `1`.
- **Dependencies:** String decoding for RDNs, CRL entry sequence parsing, extension integer decode, RSA signature algorithm decode.
- **Integration role:** Adds coverage for long/odd DN components and text handling inside issuer fields.
- **Risks:** Long DN attributes can expose string length handling bugs and normalization assumptions.
- **Study notes:** Useful for checking whether parser behavior differs when issuer DN is verbose vs minimal.

### FILE: `sources/security/gnutls/fuzz/gnutls_x509_crl_parser_fuzzer.in/48e9607eb3f073f7845690be49b6acd2547d7362`
- **Purpose:** Variant of the CA- / RSA-PSS CRL seed with different serial/extension/signature bytes.
- **Important symbols/configuration:** Same structural pattern as `027756...`; issuer `CN=CA-`; 2018 `thisUpdate`; far-future `nextUpdate`; AKI + CRL-number-like extensions; RSA-PSS-style AlgorithmIdentifier.
- **Dependencies:** Same as other PSS seeds: nested ASN.1 parameters, time decode, CRL extension decode.
- **Integration role:** Mutation neighbor for differential pathing in PSS parameter/entry parsing.
- **Risks:** Near-duplicate seeds with altered internals can trigger subtle state-machine inconsistencies.
- **Study notes:** Compare parser traces against `027756...` to isolate branches controlled by extension/signature bytes.

### FILE: `sources/security/gnutls/fuzz/gnutls_x509_crl_parser_fuzzer.in/4903c7d58c4077490c7c63d884b9993087298594`
- **Purpose:** Compact CRL seed using SHA256-with-RSA OID and minimal issuer naming.
- **Important symbols/configuration:** Issuer `CN=CA-`; update range `2014-09-13` to `2015-09-13`; revoked list appears empty; includes AKI and CRL-number-like extension.
- **Dependencies:** CRL TBSCertList parsing without revoked entries, extension parser, SHA256-RSA alg decode.
- **Integration role:** Covers valid-looking “empty revocation list” branch.
- **Risks:** Empty optional sequence handling can cause null/length bugs.
- **Study notes:** Good baseline for parser behavior when `revokedCertificates` is absent/empty.

### FILE: `sources/security/gnutls/fuzz/gnutls_x509_crl_parser_fuzzer.in/4f58aabf04b92b0a91c643a80fccf42a22beec50`
- **Purpose:** Older-style CRL seed with verbose VeriSign-like issuer attributes and email DN component.
- **Important symbols/configuration:** Issuer includes multiple `OU` values and `emailAddress=simon@josefsson.org`; date range `2006-12-27` to `2007-02-07`; one revoked certificate entry; RSA signature metadata.
- **Dependencies:** Multi-attribute RDN handling, emailAddress attribute decode (`pkcs-9`), CRL entry parse.
- **Integration role:** Stresses legacy naming conventions and mixed attribute OIDs in issuer DN.
- **Risks:** Attribute-type assumptions (ordering/duplication) may break on legacy issuer layouts.
- **Study notes:** Useful for checking DN canonicalization and duplicate-OU behavior.

### FILE: `sources/security/gnutls/fuzz/gnutls_x509_crl_parser_fuzzer.in/50dca39ea79c6e5d3911d8b44d7328c8bfcfad08`
- **Purpose:** CRL seed with multiple revoked entries and large/noisy signature tail.
- **Important symbols/configuration:** Issuer `CN=CA-3`; `thisUpdate=2008-03-31 22:00:10Z`; several revoked serials; extensions include AKI and likely CRL number; signature alg appears SHA256-with-RSA.
- **Dependencies:** Repeated revoked-entry loop parsing, extension parsing, large BIT STRING ingestion.
- **Integration role:** Increases coverage for list iteration and large payload robustness.
- **Risks:** Large trailing signature data can reveal bounds, allocation, or over-read issues.
- **Study notes:** Good candidate for sanitizer runs focused on memory safety in revoked-entry loops.

### FILE: `sources/security/gnutls/fuzz/gnutls_x509_crl_parser_fuzzer.in/606fe2f10c22d77172998298d331155c5841fab6`
- **Purpose:** Non-CRL-looking DER object (appears certificate-like, DSA-signed) likely included to test reject/error paths.
- **Important symbols/configuration:** DSA-with-SHA1 OID (`1.2.840.10040.4.3`); subject/issuer-style DN fields (`C=us,O=sun,OU=jes,CN=greg`); validity-like times.
- **Dependencies:** Front-end ASN.1 dispatch and object-type validation before CRL-specific parsing.
- **Integration role:** Negative seed to ensure parser fails safely on wrong X.509 object class.
- **Risks:** Type confusion between cert/CRL structures could cause out-of-bounds reads.
- **Study notes:** Track whether failure is clean/early and whether error codes are stable.

### FILE: `sources/security/gnutls/fuzz/gnutls_x509_crl_parser_fuzzer.in/7ebae215244b160658517bde057f4a3653cbb32c`
- **Purpose:** Another CA-3 multi-revocation CRL variant with very large mutated signature body.
- **Important symbols/configuration:** `thisUpdate=2008-03-31 22:00:00Z`; `nextUpdate=2008-03-31 22:02:00Z`; multiple revoked entries; AKI and CRL-number-like extension pattern similar to `50dca...`.
- **Dependencies:** Same core CRL paths as `50dca...`, especially revoked list iteration and long BIT STRING handling.
- **Integration role:** Mutation partner for differential fuzzing of same logical structure.
- **Risks:** Heavy mutation in signature tail may expose length accounting bugs even after parse success/failure.
- **Study notes:** Compare crash/non-crash behavior with `50dca...` to isolate sensitivity to signature-region mutations.

### FILE: `sources/security/gnutls/fuzz/gnutls_x509_crl_parser_fuzzer.in/c780cb0ee96a448f5af0e1bb09224674546c723a`
- **Purpose:** Empty-revocation CRL seed, similar family to `4903...`, with altered AKI/CRL-number/signature bytes.
- **Important symbols/configuration:** Issuer `CN=CA-`; update range `2014-09-13 09:05:23Z` to `2015-09-13 09:05:23Z`; SHA256-with-RSA OID; AKI and CRL-number-like extension present.
- **Dependencies:** Optional revoked section handling, extension parse, RSA signature algorithm parse.
- **Integration role:** Provides close-structure variant for branch coverage around extension/value parsing.
- **Risks:** Parser may overfit to specific extension encodings; variant seeds catch that.
- **Study notes:** Pair with `4903...` for byte-level diff to map which fields alter control flow.

