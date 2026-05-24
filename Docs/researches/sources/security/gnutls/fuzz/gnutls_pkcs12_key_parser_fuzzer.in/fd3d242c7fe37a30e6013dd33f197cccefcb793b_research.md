# Research: sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/fd3d242c7fe37a30e6013dd33f197cccefcb793b

Source group: `group-026564-56a7c7f0a30a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/fa8d659bec4f30de9a3aff44aad5561322497692`
- **Purpose:** Large DER PKCS#12 seed (~7338 bytes) for deep parser coverage (nested authenticated-safe contents, encrypted payloads, and MAC trailer).
- **Important symbols/config:** Top-level `SEQUENCE`, version `INTEGER 3`, outer `OBJECT : pkcs7-data`, and trailing MAC structure using `sha1`; includes PKCS#9-style bag attributes with visible UTF-16 text `Test key`.
- **Dependencies exercised:** ASN.1/DER decoding, PKCS#7 container handling, PKCS#12 MAC verification path, PBE/PBKDF parameter decoding (seen in embedded OIDs for PBES/PBKDF/AES families).
- **Integration role:** Direct corpus input for `gnutls_pkcs12_key_parser_fuzzer.c`, which calls `gnutls_pkcs12_import`, `gnutls_pkcs12_verify_mac("1234")`, and `gnutls_pkcs12_simple_parse("1234", ...)`.
- **Risks targeted:** Deep nesting, large encrypted OCTET payloads, and attribute parsing edge cases can trigger bounds/length/state bugs in import + simple-parse paths.
- **Study notes:** Filename matches SHA-1 of content (corpus convention). This sample has a near-duplicate sibling (`fd7497...`) with only a few byte mutations.

## FILE: `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/fd3d242c7fe37a30e6013dd33f197cccefcb793b`
- **Purpose:** Mid-size DER PKCS#12 seed (~3349 bytes), structurally similar to a real PFX but shorter than the 7.3KB seeds.
- **Important symbols/config:** Version `INTEGER 3`, outer `pkcs7-data`, nested encrypted content blobs, trailing `sha1` MAC block, and visible bag-attribute text `bundle-crl`.
- **Dependencies exercised:** Same PKCS#12 import/verify/parse stack, with emphasis on alternate safe-bag composition and attribute combinations (including CRL-related metadata).
- **Integration role:** Helps corpus diversity for the same harness path (`import -> verify_mac -> simple_parse`) while reducing input size and complexity versus very large seeds.
- **Risks targeted:** Mixed bag/attribute arrangements and compact nested content can expose different parser control-flow and cleanup paths than the larger variants.
- **Study notes:** Also SHA-1-addressed filename. Good candidate to diff against other seeds when isolating which bag/attribute patterns drive new coverage.

## FILE: `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/fd7497a011668c1dd703f6418f71a24ea2fc93bf`
- **Purpose:** Large DER PKCS#12 seed (~7338 bytes) that is almost identical to `fa8d...` but intentionally mutated.
- **Important symbols/config:** Same high-level structure as `fa8d...` (version `3`, `pkcs7-data`, large encrypted OCTET blocks, `sha1` MAC trailer, `Test key` attribute text).
- **Dependencies exercised:** Same parser/decrypt/MAC/attribute code paths as `fa8d...`, but with mutation-driven perturbations inside nested blobs.
- **Integration role:** Mutation-pair seed used to keep fuzzing pressure on sensitive offsets without losing overall structural validity.
- **Risks targeted:** Small byte changes in deep encrypted/ASN.1 regions can expose fragile assumptions in length handling, decryption parameter parsing, or bag iteration.
- **Study notes:** `cmp` shows only **15 byte differences** versus `fa8d...`, making this a useful A/B corpus pair for regression triage.

## FILE: `sources/security/gnutls/fuzz/gnutls_pkcs12_key_parser_fuzzer.in/fe3357f1eb940c2631076fbc0883ad22dc1d89ef`
- **Purpose:** Highly malformed/degenerate PKCS#12-like seed (~1474 bytes) focused on ASN.1 robustness rather than realistic key material.
- **Important symbols/config:** Version `INTEGER 0` (unusual here), outer `pkcs7-data`, then repetitive BER-like indefinite-length (`0x80`) and repeated synthetic OID/tag patterns; still ends with `sha1` MAC-format trailer.
- **Dependencies exercised:** Low-level ASN.1 length/tag decoder and error-handling paths before/around normal PKCS#12 bag parsing.
- **Integration role:** “Structure-stress” corpus entry for early rejection/error cleanup behavior in `gnutls_pkcs12_import` and follow-on operations.
- **Risks targeted:** Indefinite-length constructs, repeated malformed nodes, and inconsistent tag/value forms are classic triggers for parser loops, overreads, and state desync bugs.
- **Study notes:** This is the most non-natural sample in the set; useful for hardening parse-fail correctness and memory safety, not semantic PKCS#12 correctness.

