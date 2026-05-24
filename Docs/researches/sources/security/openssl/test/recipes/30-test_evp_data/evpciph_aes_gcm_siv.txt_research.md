# Research: sources/security/openssl/test/recipes/30-test_evp_data/evpciph_aes_gcm_siv.txt

Source group: `group-027159-243ef096a405`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## [evpciph_aes_common.txt](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/30-test_evp_data/evpciph_aes_common.txt)
- **Purpose:** Master AES EVP data-vector corpus covering ECB/CBC/CFB/OFB/CTR/CCM/GCM/XTS plus policy/negative cases; used for broad correctness and regression checks.
- **Important symbols/config:** `Cipher`, `Key`, `IV`, `Operation`, `Plaintext`, `Ciphertext`, `AAD`, `Tag`, `NextIV`, `Result`, `Availablein`, `SetTagLate`. Titles map to standards (FIPS-197, NIST SP800-38A, RFC3686, RFC GCM refs, IEEE 1619, BoringSSL vectors).
- **Dependencies:** OpenSSL EVP test recipe parser (`30-test_evp_data`) and provider cipher implementations (default/FIPS); mode availability and provider policy affect pass/fail.
- **Integration role:** Validates algorithm outputs, streaming state (`NextIV`), auth-failure handling (`CIPHERFINAL_ERROR`/`CIPHERUPDATE_ERROR`), XTS key-policy behavior (`KEY_SET_ERROR`), and case-insensitive cipher-name parsing.
- **Risks:** Very large hand-maintained vector file is error-prone; provider-policy drift (especially XTS/FIPS) can break expected results; endian/counter-edge tests are subtle and easy to regress.
- **Study notes:** Includes deliberate edge coverage: long-input repeats, CTR carry test for big-endian false-carry bug class, GCM GHASH/length/counter-boundary add-ons, and tag-mismatch negatives.

## [evpciph_aes_cts.txt](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/30-test_evp_data/evpciph_aes_cts.txt)
- **Purpose:** Focused AES-CBC-CTS validation for CTS variants `CS1`, `CS2`, `CS3`, with plain CBC baselines.
- **Important symbols/config:** `Cipher = AES-*-CBC-CTS`, `CTSMode`, `IV`, `NextIV`, `Result`. Vectors are from RFC3962 (CS3) plus manually derived CS1/CS2 forms.
- **Dependencies:** EVP CTS implementation and parser support for `CTSMode`; relies on correct block-boundary behavior and final-block handling.
- **Integration role:** Confirms per-mode ciphertext-stealing semantics across partial/full lengths (17/31/32/47/48/64/127/129 bytes), and cross-checks with CBC equivalence where expected.
- **Risks:** CTS mode differences are easy to mis-implement (especially CS3 full-block swap behavior); off-by-one length bugs around 15/16/17-byte thresholds are common.
- **Study notes:** Negative tests enforce minimum-length requirements (`15` bytes => `CIPHERUPDATE_ERROR`), and full-block tests verify when CTS should or should not match CBC.

## [evpciph_aes_gcm_siv.txt](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/30-test_evp_data/evpciph_aes_gcm_siv.txt)
- **Purpose:** AES-GCM-SIV AEAD conformance vectors (RFC8452 plus counter-wrap-focused cases) for both 128-bit and 256-bit keys.
- **Important symbols/config:** `FIPSversion = >=3.2.0` gates execution; fields emphasize AEAD flow (`AAD`, `Tag`, `Plaintext`, `Ciphertext`, `IV`).
- **Dependencies:** Provider support for `aes-128-gcm-siv`/`aes-256-gcm-siv` and FIPS version gating logic in the EVP test framework.
- **Integration role:** Verifies deterministic authenticated encryption outputs for diverse AAD/plaintext sizes, including empty inputs and crafted wraparound scenarios.
- **Risks:** If gating changes, tests may silently skip or fail unexpectedly; AEAD empty-field parsing and long hex vectors are brittle points; counter-wrap vectors are high-value regression guards.
- **Study notes:** Final section explicitly targets block-counter wrapping correctness in `AEAD_AES_256_GCM_SIV`, which is a critical implementation edge case.

