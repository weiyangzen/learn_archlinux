## Chunk `chunk-ff20d375e175-00001-of-00006` — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_sigver.txt`

- **Purpose**
  - ACVP-derived ML-DSA signature-verification vector file for OpenSSL EVP data tests.
  - Exercises ML-DSA verify behavior (mostly `ML-DSA-44` in this chunk, then start of `ML-DSA-65`) with both expected failures and expected successes.

- **Important symbols / config**
  - `PublicKeyRaw = <id>:<alg>:<hex>` defines reusable public keys (`ML_DSA_44_1` … `_15`, then `ML_DSA_65_31` begins).
  - `FIPSversion = >=3.5.0` gates vectors to OpenSSL versions with ML-DSA support.
  - `Verify-Message-Public = <alg>:<key-id>` binds each case to algorithm + key.
  - `Input` / `Output` are large hex payloads (message/signature pair in EVP test grammar usage).
  - `Ctrl = message-encoding:1`, `Ctrl = hexcontext-string:<hex>`, optional `Ctrl = mu:0` configure verification mode/context.
  - `Result = VERIFY_ERROR` marks negative tests; “valid signature … should verify successfully” cases omit explicit error and are intended to pass.

- **Dependencies**
  - Consumed by OpenSSL’s EVP test harness in recipe `30-test_evp_data`.
  - Depends on ML-DSA EVP/PKEY implementation and FIPS/provider capability in OpenSSL 3.5+.
  - Data provenance is explicitly ACVP server projection (`FIPS204`, internal projection version 42).

- **Integration role**
  - Regression/compatibility corpus for ML-DSA verification parsing and cryptographic checks.
  - Validates handling of altered signature components (`hint`, `z`, `commitment`) and altered messages/context.

- **Risks / maintenance concerns**
  - Extremely large inline hex vectors are brittle (easy to corrupt via wrap/whitespace edits).
  - Subtle semantics (`Input` vs `Output`, default pass when `Result` absent) can cause mistaken edits/reviews.
  - Version gate can silently skip coverage on older builds.
  - Chunk is partial; some records start near boundary and may complete in later chunks, so conclusions on completeness must wait for full file.

- **Study notes**
  - Confirm exact EVP test-field semantics (`Input`/`Output` roles) against parser docs when doing refactors.
  - Track negative-test taxonomy (`modified signature - hint/z/commitment`, `modified message`) as coverage map.
  - After processing remaining chunks, build a quick matrix: algorithm (`44/65`), control flags used, expected pass/fail counts.
