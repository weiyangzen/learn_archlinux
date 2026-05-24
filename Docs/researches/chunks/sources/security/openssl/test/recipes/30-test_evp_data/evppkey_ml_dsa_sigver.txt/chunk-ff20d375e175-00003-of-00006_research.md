## `evppkey_ml_dsa_sigver.txt` (chunk `524288–786432`) — ML-DSA verify negative/edge vectors

**Purpose**
- This chunk is a dense set of EVP test vectors for **ML-DSA signature verification** (post-quantum signatures), focused on **tamper detection** and verification failure behavior.
- Most cases are intentionally malformed and end with `Result = VERIFY_ERROR`.

**Important symbols / config fields**
- `FIPSversion = >=3.5.0`: gates these vectors to FIPS-capable builds/version behavior.
- `Verify-Message-Public = <alg>:<key-id>`: selects verify operation with a named public key.
- `PublicKeyRaw = <key-id>:<alg>:<hex...>`: inline raw public key material.
- `Input = <hex...>` / `Output = <hex...>`: message/signature payloads (hex-encoded test data).
- `Ctrl = message-encoding:1`: tells parser how to interpret message bytes.
- `Ctrl = hexcontext-string:<hex...>`: context string passed into ML-DSA verification.
- `Ctrl = mu:0` appears in some blocks (algorithm-specific control path).
- Comments like `# modified signature - commitment|hint|z|message` label corruption type being tested.

**Dependencies**
- Consumed by OpenSSL’s EVP test framework (`evp_test` style recipe parser).
- Depends on ML-DSA implementation in EVP/PKEY provider paths and FIPS gating logic.
- Depends on strict parser handling of very large hex blobs and control directives.

**Integration role**
- Acts as regression coverage for **signature integrity checks**:
  - modified commitment/hint/z/message components must fail.
  - wrong/altered signatures with valid key/context must fail.
- Also includes “valid signature” annotations (e.g., ML_DSA_87_65, ML_DSA_87_70) intended to assert successful verification; in this chunk view, success `Result` lines appear truncated or outside boundary.

**Risks / fragility**
- Extremely large inline hex makes this file hard to review and easy to accidentally corrupt.
- Chunk-boundary truncation can hide whether expected success/failure assertions are fully present.
- Test semantics rely heavily on exact `Ctrl` values; small parser/provider behavior changes can cause broad failures.
- Name/key-id consistency (`ML_DSA_87_66`, etc.) is critical; typo risk is high.

**Study notes**
- This portion is mostly a **negative-test matrix** for ML-DSA-65 and ML-DSA-87.
- Useful way to reason about it: each block varies one signature subcomponent while keeping key/context plumbing explicit.
- For follow-up review, verify around chunk boundaries that “valid signature” cases include explicit success `Result` entries and are not accidentally stranded between blocks.
