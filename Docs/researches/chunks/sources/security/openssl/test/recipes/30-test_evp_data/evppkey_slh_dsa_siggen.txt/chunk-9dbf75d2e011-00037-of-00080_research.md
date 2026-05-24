### `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk `chunk-9dbf75d2e011-00037-of-00080`)

**Purpose**
- This chunk is test-vector data for EVP_PKEY SLH-DSA signature generation tests.
- It defines deterministic sign cases with fixed private keys, messages (`Input`), and expected signatures (`Output`).

**Important symbols/config**
- `Ctrl = deterministic:1`: requests deterministic signing behavior for reproducible vectors.
- `Ctrl = message-encoding:0`: indicates raw/binary-style message handling in this vector format.
- `PrivateKeyRaw = <case-id>:<alg-name>:<hex>`: embeds raw private key material and algorithm mapping.
- `FIPSversion = >=3.5.0`: gates these vectors to environments with FIPS/provider support at or above 3.5.0.
- `Sign-Message = <alg-label>:<case-id>`: links operation to the keyed test case.
- `Extended-Test = 1`: marks extended/large test coverage mode.
- `Input` / `Output`: message bytes and expected signature bytes (hex).

**What appears in this specific chunk**
- Multiple sequential cases for `SLH-DSA-SHA2-256s` (`..._289`, `..._290`, `..._291`).
- Transition into `SLH-DSA-SHAKE-128s` (`..._292`, `..._293`).
- The chunk starts/ends mid-stream (very large hex blocks), so some records are partial from chunk boundaries.

**Dependencies and integration role**
- Consumed by OpenSSL EVP data-driven test harness (recipe-driven test execution under `30-test_evp_data`).
- Depends on provider-side SLH-DSA implementations and naming consistency between labels (`SLH_DSA_*` vs `SLH-DSA-*`).
- FIPS gating means behavior differs by build/provider configuration.

**Risks / maintenance notes**
- High fragility: a one-character hex edit breaks expected signature matching.
- Large vectors increase diff noise and merge-conflict risk.
- Deterministic/fixed-output expectations can fail if provider behavior, encoding rules, or algorithm identifiers change.
- Partial-chunk review risk: final case completeness (e.g., full `Input`/`Output`) must be confirmed from adjacent chunks.

**Study notes**
- Treat each block as an independent KAT-style sign test record.
- Verify parser assumptions on `Ctrl` directives and `Sign-Message` label resolution.
- When debugging failures, first check algorithm label mapping and FIPS-version gating before suspecting cryptographic core logic.
