### `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_87_wycheproof_sign.txt` (chunk 1/3)

**Purpose**
- EVP test-vector file for ML-DSA-87 signing, generated from Wycheproof `mldsa_*_standard_*_test.json` vectors.
- Validates OpenSSL’s `Sign-Message` behavior with deterministic signing, context controls, and expected error handling.

**Important symbols / configuration**
- `PrivateKeyRaw = ML_DSA_87_1:ML-DSA-87:<hex...>` defines one raw private key fixture used by subsequent cases.
- `FIPSversion = >=3.5.0` gates all shown tests to newer FIPS-capable implementations.
- `Sign-Message = ML-DSA-87:ML_DSA_87_1` selects algorithm + key alias.
- `Input = <hex>` is the message bytes.
- `Output = <hex>` is the expected deterministic signature.
- `Ctrl = message-encoding:1` enables encoded-message mode expected by this test set.
- `Ctrl = deterministic:1` forces reproducible signatures (required for fixed expected outputs).
- `Ctrl = hexcontext-string:<hex>` passes explicit context strings; includes empty, normal, long, and too-long cases.
- `Result = PKEY_CTRL_ERROR` is expected for invalid control input (shown for overlong context).

**What this chunk tests**
- Baseline deterministic signature with no explicit context.
- Empty provided context vs non-empty context behavior.
- Long context accepted; too-long context rejected.
- Many crafted `Input` values labeled “signature that takes N iteration(s)” (N=1..23 shown), likely stressing rejection-sampling/loop-count paths while still expecting exact deterministic outputs.

**Dependencies**
- OpenSSL `evp_test` recipe parser/executor (this file is data, not code).
- ML-DSA-87 implementation in the active provider(s), including deterministic signing and context control support.
- FIPS/provider version logic honoring `FIPSversion` guards.
- Wycheproof-derived vector consistency.

**Integration role**
- Acts as conformance/regression coverage for PQ signature behavior in EVP test recipes.
- Serves as a bridge between external Wycheproof semantics and OpenSSL’s internal control API behavior.

**Risks / maintenance concerns**
- Extremely large inline hex vectors are hard to review and easy to corrupt via formatting edits.
- Tests are brittle by design: any change in deterministic encoding/signing internals can invalidate many outputs.
- Version gating may hide regressions on non-`>=3.5.0` paths.
- Context-length boundary expectations (`PKEY_CTRL_ERROR`) may need updates if API error mapping changes.

**Study notes**
- File format is declarative and block-oriented; comments (`# n description`) label test intent.
- The “iteration count” cases are especially valuable for deep-path coverage, not just basic sign correctness.
- Since this is chunk 1/3, additional vectors/cases may extend this pattern (possibly more edge/error conditions) in later chunks.
