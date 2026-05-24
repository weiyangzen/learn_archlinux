## `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk `00055/00080`)

**Purpose**
- This chunk is test-vector data for EVP signature generation using `SLH-DSA-SHA2-192f`.
- It encodes known-answer-style signing cases with fixed entropy so randomized signing becomes reproducible.

**Key symbols / config seen**
- `Ctrl = hextest-entropy:<hex>`: injects deterministic entropy into test RNG.
- `Ctrl = deterministic:0`: algorithm is in randomized signing mode.
- `Ctrl = message-encoding:0`: message handling mode flag for the test harness.
- `PrivateKeyRaw = <case-id>:SLH-DSA-SHA2-192f:<hex>`: raw private key bytes per case.
- `FIPSversion = >=3.5.0`: gate this case to FIPS/provider versions meeting that floor.
- `Sign-Message = SLH-DSA-SHA2-192f:<case-id>`: operation under test.
- `Extended-Test = 1`: enabled on later cases in this chunk (e.g., `_435+`).
- `Input` / `Output`: message and expected signature (very large hex payloads).

**Dependencies / execution path**
- Consumed by OpenSSL EVP test recipe runner (`30-test_evp_data`) via EVP test-file parser.
- Depends on SLH-DSA implementation support in the active provider/FIPS build and matching control-command semantics (`hextest-entropy`, message encoding, etc.).

**Integration role**
- Validates that EVP signing for SLH-DSA-192f matches canonical vectors under controlled entropy.
- Acts as regression coverage for provider behavior, parser handling of huge buffers, and FIPS-gated algorithm availability.

**Risks / maintenance concerns**
- Extremely large hex vectors are fragile to copy/edit errors and hard to review manually.
- Heavy I/O/parse cost can increase test runtime and memory pressure.
- Chunk starts/ends mid-stream, so case boundaries are easy to misread without full-file context.
- Primarily positive-vector matching; limited behavioral insight unless paired with negative/error tests elsewhere.

**Study notes**
- Treat each case as a block from `Ctrl...` through `Output`.
- For randomized algorithms here, reproducibility comes from `hextest-entropy`, not `deterministic:1`.
- In this chunk, visible case IDs include `SLH_DSA_SHA2_192f_434` through `_437` (with `_437` cut off at the end).
