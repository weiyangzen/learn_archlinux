### Chunk Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (partial)

**Purpose**
- This chunk is part of OpenSSL EVP data-driven signature-generation vectors for **SLH-DSA (SHA2-256f)**.
- It defines reproducible `Sign-Message` test cases with fixed entropy and expected signature output.

**Important symbols / configuration seen**
- `PrivateKeyRaw = SLH_DSA_SHA2_256f_354|355|356:SLH-DSA-SHA2-256f:<hex>`  
  - Declares named raw private keys plus algorithm binding.
- `FIPSversion = >=3.5.0`  
  - Gates these cases to FIPS/provider versions supporting this algorithm.
- `Sign-Message = SLH-DSA-SHA2-256f:<key-id>`  
  - Binds operation + algorithm + key fixture.
- `Extended-Test = 1`  
  - Marks these as extended/heavier vectors.
- `Ctrl` fields:
  - `hextest-entropy:<hex>`: deterministic entropy injection for reproducible randomized signing.
  - `deterministic:0`: signing path is non-deterministic by design, stabilized via test entropy.
  - `message-encoding:1`
  - `hexcontext-string:<hex or empty>`: context parameter coverage (empty and non-empty shown).
- `Input = <very long hex>` and `Output = <very long hex>`  
  - Message bytes and expected generated signature bytes.

**Dependencies**
- Consumed by OpenSSL EVP test harness for `30-test_evp_data` recipes.
- Depends on SLH-DSA implementation/provider availability (and FIPS-capable build for gated cases).
- Parser dependency on strict `key = value` formatting and contiguous hex payloads.

**Integration role**
- Acts as conformance/regression data for SLH-DSA signature generation in EVP.
- Ensures provider behavior (including context handling and entropy plumbing) matches expected vectors.
- Supports FIPS-path validation by conditionally enabling vectors per `FIPSversion`.

**Risks / fragility**
- Extremely large hex blobs are hard to review and easy to corrupt by whitespace/line-wrap edits.
- Mis-set `Ctrl` knobs (`deterministic`, entropy, context) can cause false failures that look crypto-related.
- Version gating (`>=3.5.0`) can silently skip coverage on older test environments.

**Study notes**
- This chunk appears to transition across adjacent cases (`_354` → `_355` → `_356`) and includes tail/head overlap of neighboring vectors.
- For debugging failures, first verify: algorithm label match, key-id linkage, `Ctrl` values, then exact `Input`/`Output` hex integrity.
- If failures are environment-specific, check whether tests were skipped by `FIPSversion` before investigating signature mismatch.
