## `sources/security/openssl/test/recipes/30-test_evp_data/evpciph_aes_ccm_cavs.txt` (chunk `00003/00004`)

- **Purpose**
  - This chunk is a large corpus of AES-CCM known-answer test vectors (NIST CAVS style) used by OpenSSL EVP test recipes.
  - It validates authenticated encryption/decryption behavior across AES-128/192/256 CCM, including nonce-size variation and plaintext-size variation.

- **Important symbols / configuration in this chunk**
  - Record fields are structured as: `Cipher`, `Key`, `IV`, `AAD`, `Tag`, `Plaintext`, `Ciphertext`.
  - Section headers include:
    - `Title = NIST CCM 192 Variable Nonce Tests`
    - `Title = NIST CCM 256 Variable Nonce Tests`
    - `Title = NIST CCM 128 Variable Plaintext Tests`
    - Later starts of `...192 Variable Plaintext Tests` and `...256 Variable Plaintext Tests`.
  - `Tag` values are consistently 16 bytes (32 hex chars) in shown data.
  - `Plaintext`/`Ciphertext` length pairing is consistent; empty plaintext cases are explicitly present (`Plaintext =` / `Ciphertext =`).

- **Dependencies**
  - Data-only fixture consumed by OpenSSL’s EVP test framework/parser for recipe-driven crypto validation.
  - Indirectly depends on AES-CCM implementation correctness in EVP/provider layers; this file itself contains no executable logic.

- **Integration role**
  - Serves as regression/compatibility coverage for CCM parameter handling:
    - Key size changes (128/192/256)
    - Nonce length changes (CCM-valid range)
    - Plaintext length changes (including zero-length and very short inputs)
    - AAD sensitivity
    - Tag verification determinism

- **Risks / maintenance concerns**
  - High fragility to formatting errors (missing separators, malformed hex, accidental whitespace edits).
  - Large repetitive fixtures are hard to review manually; accidental truncation/corruption can silently drop coverage.
  - This chunk is a partial file view: it starts and ends mid-stream, so full-section completeness cannot be verified from this chunk alone.

- **Study notes**
  - Treat this as authoritative vector data, not generated test logic.
  - For debugging CCM failures, map failing case by nearby `Title` block and exact tuple (`Key`,`IV`,`AAD`,`Plaintext`,`Tag`).
  - Empty-plaintext vectors are important: they validate authentication-only behavior, not just encryption of payload bytes.
