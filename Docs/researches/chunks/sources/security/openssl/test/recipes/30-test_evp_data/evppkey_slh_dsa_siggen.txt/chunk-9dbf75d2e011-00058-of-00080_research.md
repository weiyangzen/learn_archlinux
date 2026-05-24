### Chunk Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (`chunk-9dbf75d2e011-00058-of-00080`)

**Purpose**
- This chunk is a Known-Answer-Test dataset for **EVP signature generation** using **SLH-DSA-SHA2-256f**.
- It records fixed inputs and expected signature outputs for multiple test vectors (visible IDs include `_444` and `_445`), plus an earlier stanza that appears to start mid-record due to chunking.

**Important symbols / configuration**
- `PrivateKeyRaw = <id>:SLH-DSA-SHA2-256f:<hex>` defines raw private key material and a reusable key alias.
- `Sign-Message = SLH-DSA-SHA2-256f:<key-id>` selects the operation and key alias.
- `Input = <hex>` is the message bytes to sign.
- `Output = <hex>` is the expected signature blob.
- `Ctrl = hextest-entropy:<hex>` injects fixed entropy so randomized signing is reproducible.
- `Ctrl = deterministic:0` keeps deterministic mode off; reproducibility is achieved via injected entropy instead.
- `Ctrl = message-encoding:0` sets signing input handling mode (no alternate encoding path).
- `Extended-Test = 1` marks extended/large vectors.
- `FIPSversion = >=3.5.0` gates these vectors to OpenSSL builds with that FIPS/provider capability level.

**Dependencies**
- Depends on OpenSSL EVP test harness parsing this recipe format.
- Depends on provider support for `SLH-DSA-SHA2-256f` and control parameters (`hextest-entropy`, `deterministic`, `message-encoding`).
- Depends on FIPS/provider version behavior matching the `>=3.5.0` expectation.

**Integration role**
- Acts as regression coverage for SLH-DSA signature generation path in EVP/provider layers.
- Verifies that RNG-control plumbing and message handling produce exact expected signatures under fixed entropy.
- Serves as compatibility guard for FIPS-gated behavior and algorithm parameter handling.

**Risks / maintenance concerns**
- Very large hex payloads are fragile: one-character corruption silently invalidates vectors.
- Chunk begins mid-stream, so stanza boundaries are easy to misread when reviewing partial extracts.
- Misinterpreting `deterministic:0` with fixed entropy can cause false assumptions about runtime behavior.
- Version gating (`FIPSversion`) can hide failures on older/newer provider combinations if not tested across matrix.

**Study notes**
- Treat each stanza as: controls -> key binding -> operation -> input -> expected output.
- Focus on how reproducibility is achieved for a randomized PQ signature algorithm (entropy injection rather than deterministic mode).
- `_444` and `_445` indicate sequential vector IDs for the same parameter set (`SLH-DSA-SHA2-256f`), useful for diffing parser/provider behavior across cases.
