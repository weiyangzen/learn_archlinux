### FILE: `sources/security/gnutls/fuzz/gnutls_x509_verify_fuzzer.repro/5b24d9a0bdb049a203a1fac98d2854bbc6062195`
- **Purpose:** Regression corpus input for `gnutls_x509_verify_fuzzer`; exercises DER certificate import/verification error paths with a heavily malformed cert-like blob.
- **Important symbols/configuration (in data):** 1394-byte ASN.1 `SEQUENCE` starts like X.509, but `tbsCertificate` version field is mutated (`[0]` length `0x20`, `INTEGER 0x20`) and serial is `0x20` repeated; signature OID bytes map to `1.2.840.113549.1.1.2` (MD2-with-RSA style legacy OID).
- **Dependencies:** Consumed by `LLVMFuzzerTestOneInput` in `fuzz/gnutls_x509_verify_fuzzer.c` via `gnutls_x509_crt_import(..., GNUTLS_X509_FMT_DER)` and `gnutls_x509_crt_list_verify(...)`; loaded automatically by `fuzz/main.c` from `<target>.repro` during `make check`.
- **Integration role:** Works with static embedded VeriSign CA in the fuzzer; intended to keep parser robustness and non-crash behavior for malformed cert structure.
- **Risks:** Opaque binary fixture is fragile in text workflows; this sample fails ASN.1 parsing very early, so it may under-exercise deeper chain-verify logic compared with near-valid inputs.
- **Study notes:** Same byte length as companion repro (`1394`) but diverges immediately in header fields; `openssl asn1parse` aborts near offset 13 (`ASN1_get_object:too long`), confirming it is a structural-corruption case.

### FILE: `sources/security/gnutls/fuzz/gnutls_x509_verify_fuzzer.repro/cacdb69aaf394120d761291f43983336d15c7be3`
- **Purpose:** Near-valid/partially mutated cert corpus for the same verify fuzzer; drives deeper ASN.1/X.509 field traversal before verification failure.
- **Important symbols/configuration (in data):** 1394-byte DER-like v3 cert (`[0] INTEGER 02`), SHA1-with-RSA OID (`1.2.840.113549.1.1.5`), issuer CN `VeriSign Class 3 Code Signing 2010 CA`, subject fields for `ROBLOX Corporation`, validity `120817000000Z` to `150909235959Z`, and multiple X.509v3 extensions (KU/EKU/CRL/AIA/AKI plus vendor OIDs).
- **Dependencies:** Same harness path as above; parsed as leaf cert against embedded CA, then checked through `gnutls_x509_crt_list_verify` with permissive fuzz flags (`ALLOW_UNSORTED_CHAIN`, `ALLOW_BROKEN`, `DISABLE_TRUSTED_TIME_CHECKS`).
- **Integration role:** Represents a “structured but suspicious” input class (more semantic coverage than hard-corrupt blobs), useful for extension parsing and policy handling paths.
- **Risks:** Contains odd extension payloads/mutations (for example malformed URL text in AIA bytes), so behavior may differ across parsers; good for crash/regression defense but not a correctness oracle for PKI policy.
- **Study notes:** `openssl asn1parse` walks full structure, unlike the other repro; the two files are close relatives (same size, many byte-level differences concentrated in version/serial and several subject/extension regions), indicating mutation-based corpus lineage.
