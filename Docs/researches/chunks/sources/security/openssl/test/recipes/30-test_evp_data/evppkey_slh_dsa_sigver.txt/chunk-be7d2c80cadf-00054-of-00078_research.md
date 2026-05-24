### `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (chunk `be7d2c80cadf-00054-of-00078`)

- **Purpose**
  - Provides EVP KAT-style vectors for **SLH-DSA SHA2-256s** signature verification, including both pass and fail cases.
  - This chunk is a **partial view**: it starts/ends inside long hex records.

- **Important symbols / config in this chunk**
  - `Verify-Message-Public = SLH-DSA-SHA2-256s:<key-id>` selects verify operation with a named public key.
  - `PublicKeyRaw = <id>:SLH-DSA-SHA2-256s:<hex>` defines raw public keys (`..._310` to `..._313` shown).
  - `FIPSversion = >=3.5.0` gates these vectors to newer FIPS-capable builds.
  - `Ctrl = hextest-entropy:<hex>` fixes deterministic randomness source for reproducible vectors.
  - `Ctrl = message-encoding:1` indicates hex/binary interpretation mode in EVP test parser.
  - `Ctrl = hexcontext-string:<hex>` exercises SLH-DSA context-string handling.
  - `Result = VERIFY_ERROR` marks expected negative outcomes.
  - Case labels present:
    - `invalid signature - too small`
    - `valid signature and message - signature should verify successfully`
    - `invalid signature - too large`
    - `modified signature - SIGFORS`

- **Dependencies**
  - Consumed by OpenSSL’s EVP test framework (`30-test_evp_data` recipe).
  - Depends on SLH-DSA implementation being available in provider stack (and FIPS gating behavior).
  - Depends on parser correctness for very large hex `Input`/`Output` blobs.

- **Integration role**
  - Regression coverage for verification correctness and strict input validation.
  - Validates not just happy-path verification but size checks and tamper detection (including internal component mutation like `SIGFORS`).

- **Risks / fragility**
  - Extremely large inline hex data is error-prone (truncation, single-nibble corruption, accidental wrapping).
  - Because this chunk is partial, record boundary mistakes are hard to spot without full-file validation.
  - Version gate (`>=3.5.0`) can silently skip vectors on older environments, masking regressions.

- **Study notes**
  - Treat this file as **data-driven security tests**, not algorithm code.
  - Key thing to verify when reading full file: each negative label maps to `Result = VERIFY_ERROR`, and the explicitly valid case has no error expectation.
  - If debugging failures, first check parser interpretation of `message-encoding` and `hexcontext-string`, then key/vector pairing IDs (`..._310`, `..._311`, etc.).
