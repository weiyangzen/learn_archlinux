### `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (chunk `00067/00078`)

**Purpose**
- This chunk is a negative-test segment for SLH-DSA signature verification in OpenSSL EVP data tests.
- It encodes malformed or tampered signature cases and expects `Result = VERIFY_ERROR`.

**Important symbols / configuration observed**
- `FIPSversion = >=3.5.0`: gates these vectors to newer FIPS-capable builds.
- `Verify-Message-Public = <alg>:<key-id>`: verify operation using a named public key entry.
- `PublicKeyRaw = <key-id>:<slh-dsa-variant>:<hex key>`: inline raw public key material per test case.
- `Input` / `Output`: large hex payloads (message/signature pair in EVP test format).
- `Ctrl = hextest-entropy:<hex>` and `Ctrl = message-encoding:0`: per-case controls for deterministic parsing/encoding behavior.
- Comments label failure classes, e.g.:
  - `# invalid signature - too large`
  - `# invalid signature - too small`
  - `# modified signature - SIGHT`
  - `# modified signature - R`

**Dependencies**
- Consumed by OpenSSL’s EVP test runner (`30-test_evp_data` recipe path indicates EVP vector-driven tests).
- Depends on SLH-DSA algorithm support (notably `SLH-DSA-SHA2-192s` and one `SLH-DSA-SHA2-256s` case in this chunk).
- Depends on FIPS/version gating logic honoring `FIPSversion`.

**Integration role**
- Acts as regression coverage for strict signature validation boundaries and component-integrity checks.
- Ensures malformed lengths and modified internal signature fields are rejected across SLH-DSA parameter sets.

**Risks / fragility**
- Extremely large inline hex blocks are brittle: easy to corrupt via formatting/wrapping edits.
- Manual review is hard; subtle data drift can be missed.
- Version gating (`>=3.5.0`) can reduce exercised coverage on older CI targets.

**Study notes**
- Treat each block as a record schema: metadata/comments -> key binding -> input/output -> controls -> expected result.
- Focus on how “too large/too small” and component-modification cases are represented for each key id (`..._444` to `..._449` in this slice).
- Verify parser assumptions around `Ctrl` directives and `message-encoding:0` when tracing failures.
