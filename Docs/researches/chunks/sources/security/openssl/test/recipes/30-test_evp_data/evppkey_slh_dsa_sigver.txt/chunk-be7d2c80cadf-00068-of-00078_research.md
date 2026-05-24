### Chunk `chunk-be7d2c80cadf-00068-of-00078`  
**Source:** `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (partial view)

**Purpose**
- This chunk is a negative-verification vector block for **SLH-DSA SHA2-256s** in OpenSSL EVP data tests.
- It exercises cases where verification must fail (`Result = VERIFY_ERROR`) after tampering.
- The start of the chunk is mid-record (hex blob continues from prior content), so context is partial.

**Important symbols/configuration observed**
- `FIPSversion = >=3.5.0`: these vectors are gated to newer FIPS-capable builds.
- `Verify-Message-Public = SLH-DSA-SHA2-256s:<key-id>`: selects verify operation and key alias.
- `PublicKeyRaw = <alias>:SLH-DSA-SHA2-256s:<hex>`: inline raw public keys for each case.
- `Input = <hex>` and `Output = <hex>`: message/signature payload fields used by EVP test harness.
- `Ctrl = hextest-entropy:<hex>` and `Ctrl = message-encoding:0`: control directives for harness behavior.
- Comments indicate mutation class:
  - `# modified message` (cases around `_450`, `_451`)
  - `# modified signature - SIGFORS` (`_452`)
  - `# invalid signature - too large` (`_453`)
- All shown cases end with `Result = VERIFY_ERROR`.

**Dependencies and integration role**
- Consumed by OpenSSL’s EVP test framework (`evp_test`) via recipe `30-test_evp_data`.
- Depends on:
  - EVP PKEY support for `SLH-DSA-SHA2-256s`
  - parser support for `PublicKeyRaw`, `Ctrl`, and verify directives
  - FIPS/provider version filtering (`>=3.5.0`).
- Integration role: regression guard that malformed or mismatched SLH-DSA signatures/messages are rejected.

**Risks / maintenance concerns**
- Extremely large hex vectors are hard to review and easy to corrupt accidentally.
- Because expected outcome is only `VERIFY_ERROR`, tests may not distinguish *why* failure occurs.
- Version gating can silently skip coverage on older environments.
- Mid-file chunking obscures record boundaries; edits here are error-prone without full-file validation.

**Study notes**
- This file uses a declarative mini-format: key setup + operation + controls + expected result.
- Mutation categories map to distinct failure modes (message mismatch, internal signature component corruption, size invalidity), useful for targeted negative testing.
