### `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_sigver.txt` (chunk `ff20d375e175-00006-of-00006`)

**Purpose**
- This tail chunk is a large ML-DSA signature-verification test vector set (mostly `ML-DSA-87`) for OpenSSL EVP data-driven tests.
- It mixes positive and negative verify cases to confirm verifier correctness under FIPS-gated behavior.

**Important symbols / configuration in this chunk**
- `FIPSversion = >=3.5.0`: gates these vectors to FIPS-capable versions.
- `Verify-Message-Public = ML-DSA-87:<key-id>`: selects verify operation + public key label.
- `PublicKeyRaw = <key-id>:ML-DSA-87:<hex>`: embeds raw public key material.
- `Input = <hex>`: message bytes.
- `Output = <hex>`: signature bytes.
- `Ctrl = message-encoding:1` and `Ctrl = mu:1`: verification controls applied to the EVP test context.
- `Result = VERIFY_ERROR`: expected failure for tampered cases.
- Comment markers classify mutation type: `modified message`, `modified signature - hint/commitment/z`, and `valid signature and message`.

**Dependencies**
- Consumed by OpenSSL’s EVP test harness (the recipe-based parser/executor for `.txt` vector files).
- Depends on ML-DSA support and FIPS/provider behavior matching these controls and vector encodings.

**Integration role**
- Acts as conformance/regression coverage for ML-DSA-87 verification paths:
  - Accept valid `(public key, message, signature)` tuples.
  - Reject altered messages or altered signature components.
- Strengthens negative-path assurance around structured signature internals (e.g., hint/commitment/z mutation buckets).

**Risks / maintenance concerns**
- Extremely large hex payloads are fragile: single-character corruption can silently invalidate intent.
- Chunk begins mid-stream (partial view), so case boundaries/context from earlier chunks may be required for full traceability.
- Readability is low; reviewing semantic intent without helper tooling is difficult.

**Study notes**
- Case pattern is consistent and script-friendly: key declaration -> vector -> controls -> optional explicit expected result.
- In this chunk, negative tests explicitly declare `VERIFY_ERROR`; “valid signature and message” blocks appear to represent expected success paths.
- Good follow-up for maintainers: map each mutation label (`message`, `hint`, `commitment`, `z`) to the corresponding ML-DSA verification stage in implementation code.
