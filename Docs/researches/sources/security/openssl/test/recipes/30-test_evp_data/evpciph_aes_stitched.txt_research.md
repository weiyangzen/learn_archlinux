# Research: sources/security/openssl/test/recipes/30-test_evp_data/evpciph_aes_stitched.txt

Source group: `group-027160-170ef07d3ad2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/security/openssl/test/recipes/30-test_evp_data/evpciph_aes_ocb.txt`
- **Purpose:** AES-OCB EVP regression vectors, mainly `aes-128-ocb`, covering empty/non-empty plaintext and AAD, varying lengths, and tag verification behavior.
- **Important symbols/config:** `Cipher`, `Key`, `IV`, `AAD`, `Tag`, `Plaintext`, `Ciphertext`, optional `Operation = DECRYPT`, `Result = CIPHERFINAL_ERROR`.
- **Dependencies:** OCB-capable EVP cipher implementation (provider side), AEAD tag handling, and recipe parser semantics for empty fields.
- **Integration role:** Confirms encrypt/decrypt determinism against known vectors, validates tag authentication failures, and exercises x86 AES-NI OCB-specific vectors.
- **Risks/gaps:** Mostly fixed key/IV patterns; primarily AES-128 coverage; limited explicit negative cases (one main decrypt-failure case).
- **Study notes:** Includes standard-style vectors, non-standard generated vectors (including shorter tag cases), and long-message vectors targeting optimized OCB paths.

## FILE: `sources/security/openssl/test/recipes/30-test_evp_data/evpciph_aes_siv.txt`
- **Purpose:** Large AES-SIV validation corpus (`aes-128/192/256-siv`) from RFC 5297 plus Wycheproof-style robustness cases.
- **Important symbols/config:** `AAD` can appear multiple times (multi-AD inputs), `Tag` is explicit, no nonce/IV field (SIV mode), `Result = TAG_VALUE_MISMATCH` for negative tests.
- **Dependencies:** EVP SIV implementation, parser support for repeated `AAD` lines, strict tag verification logic.
- **Integration role:** Verifies correctness for empty/small/large plaintexts, block-boundary behavior, edge SIV values, and extensive tamper detection (bit-flipped tags across many bit positions).
- **Risks/gaps:** Very large and repetitive file can be maintenance-heavy; focuses on correctness outcomes rather than side-channel/timing properties.
- **Study notes:** Strong negative-test emphasis; good source to understand expected auth-failure semantics and multi-AAD input ordering.

## FILE: `sources/security/openssl/test/recipes/30-test_evp_data/evpciph_aes_stitched.txt`
- **Purpose:** Tests composite “stitched” TLS-style ciphers: AES-CBC + HMAC (SHA1/SHA256) and ETM variants including SHA512 ETM forms.
- **Important symbols/config:** `Key` + separate `MACKey`, `TLSAAD`, `TLSVersion`, `NextIV`, and ETM `Tag`.
- **Dependencies:** Composite EVP cipher implementations for CBC-HMAC families, TLS record-format logic (AAD/version/length semantics), and ETM tag generation/verification.
- **Integration role:** Validates compatibility of optimized stitched paths with expected TLS record encryption output and IV chaining.
- **Risks/gaps:** Static vectors may miss corner conditions from dynamic TLS stacks; mostly positive tests (few explicit failure outcomes).
- **Study notes:** Distinguishes MAC-then-encrypt record style vs ETM style via field patterns (`TLSAAD`/`TLSVersion` vs explicit `Tag`).

## FILE: `sources/security/openssl/test/recipes/30-test_evp_data/evpciph_aes_wrap.txt`
- **Purpose:** AES key-wrap and key-wrap-with-padding verification across RFC 3394, RFC 5649, and NIST/CAVP subsets.
- **Important symbols/config:** Alias testing (`id-aes...`, case variants), `Operation = DECRYPT`, expected failures via `Result = CIPHERUPDATE_ERROR`.
- **Dependencies:** EVP wrap/wrap-pad ciphers, unwrap integrity checks, alias resolution/case-insensitive cipher-name lookup.
- **Integration role:** Confirms wrap/unwrap correctness, alias compatibility, padded/unpadded variants, and rejection of invalid unwrap keys without plaintext release.
- **Risks/gaps:** Only subset of external vector suites; mostly fixed small sample coverage per category.
- **Study notes:** Includes `*-INV` cipher names for inverse-style test families and explicit negative unwrap integrity checks.

## FILE: `sources/security/openssl/test/recipes/30-test_evp_data/evpciph_aria.txt`
- **Purpose:** Broad ARIA coverage across classic block modes plus AEAD (`GCM`, `CCM`) from RFCs and additional vectors.
- **Important symbols/config:** Mode fields include `IV`, `NextIV`, `AAD`, `Tag`; CCM includes variable tag lengths and `SetTagLate = TRUE`; GCM includes non-12-byte IV scenarios.
- **Dependencies:** ARIA EVP implementations for ECB/CBC/CFB/CFB8/OFB/CTR/GCM/CCM, AEAD IV-length and tag-length handling.
- **Integration role:** Serves as primary interoperability/correctness matrix for ARIA in both standard and edge IV/tag configurations.
- **Risks/gaps:** Predominantly positive vectors; limited explicit failure-result cases.
- **Study notes:** Useful for validating AEAD API ordering rules (notably late tag-setting test in CCM) and non-default nonce-size behavior.

## FILE: `sources/security/openssl/test/recipes/30-test_evp_data/evpciph_bf.txt`
- **Purpose:** Blowfish (BF) sanity vectors for legacy-provider ciphers and variable key length handling.
- **Important symbols/config:** `Availablein = legacy` gates these tests; modes include `BF-ECB/CBC/OFB/CFB`; “bigger key” variants append bytes.
- **Dependencies:** OpenSSL legacy provider enabled; EVP BF implementations.
- **Integration role:** Ensures legacy cipher availability and deterministic behavior remain stable where legacy support is expected.
- **Risks/gaps:** Legacy-only path (may be skipped in modern restricted configs); small vector set.
- **Study notes:** Good quick check for provider loading and key-size parsing behavior in BF modes.

## FILE: `sources/security/openssl/test/recipes/30-test_evp_data/evpciph_camellia.txt`
- **Purpose:** Camellia mode coverage from RFC 3713/5528 and related vector sets across key sizes 128/192/256.
- **Important symbols/config:** `Operation` toggles encrypt/decrypt tests; `NextIV` chains stateful modes; covers ECB/CBC/CFB/OFB/CTR.
- **Dependencies:** EVP Camellia mode implementations and parser support for chained vector progression.
- **Integration role:** Core regression set for Camellia correctness and mode-state transitions.
- **Risks/gaps:** No AEAD coverage in this file; comment notes unsupported CFB1/CFB8 variants (tests focus on CFB128).
- **Study notes:** Contains both single-block and multi-block chained sequences, making it useful for diagnosing IV/state update bugs.

## FILE: `sources/security/openssl/test/recipes/30-test_evp_data/evpciph_camellia_cts.txt`
- **Purpose:** Camellia CBC-CTS (`CS3`) vectors based on RFC 6803 context, with pre-derived encryption keys and confounder-prefixed plaintexts.
- **Important symbols/config:** `Cipher = CAMELLIA-*-CBC-CTS`, `CTSMode = CS3`, fixed zero IV, varying plaintext lengths including empty payload (confounder-only).
- **Dependencies:** EVP CTS support, specifically CS3 behavior and exact tail-block handling.
- **Integration role:** Verifies non-block-multiple encryption correctness and Kerberos-style framing assumptions noted in comments.
- **Risks/gaps:** Keys were manually derived offline and hardcoded; only 128/256 CTS vectors shown (no 192 in this set).
- **Study notes:** Comments document KBKDF/CMAC derivation context and errata linkage, which is important when reconciling these vectors with RFC text.

