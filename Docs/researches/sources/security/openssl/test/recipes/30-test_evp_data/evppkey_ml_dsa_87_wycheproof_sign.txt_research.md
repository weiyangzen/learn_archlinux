# Research: sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_87_wycheproof_sign.txt

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_87_wycheproof_sign.txt`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_87_wycheproof_sign.txt/chunk-442cb9be5065-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_87_wycheproof_sign.txt/chunk-442cb9be5065-00002-of-00003_research.md` |
| 3 | 524288-622361 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_87_wycheproof_sign.txt/chunk-442cb9be5065-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-442cb9be5065-00001-of-00003`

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

### Chunk 2: `chunk-442cb9be5065-00002-of-00003`

## Chunk `evppkey_ml_dsa_87_wycheproof_sign.txt` (bytes 262144–524288)

### Purpose
This chunk is a **data-driven OpenSSL EVP test vector segment** for **ML-DSA-87 signing** (FIPS-gated).  
It validates:
- deterministic signing against fixed known outputs,
- edge/internal-path behavior (sampling/rejection and rounding boundaries),
- malformed private-key import failures.

### Important symbols / configuration seen
- `FIPSversion = >=3.5.0`  
  - Entire block is gated to OpenSSL/FIPS versions with ML-DSA support.
- `Ctrl = message-encoding:1` and `Ctrl = deterministic:1`  
  - Enforces deterministic signature generation and specific message encoding mode.
- `Sign-Message = ML-DSA-87:<key-id>`  
  - Uses named keys like `ML_DSA_87_1`, `ML_DSA_87_6`, `ML_DSA_87_7`.
- `Input = ...` / `Output = ...`  
  - Fixed test vectors; output signatures are expected byte-for-byte.
- `KeyFromData = ML-DSA-87` + `Ctrl = hexpriv:...` + `Result = KEY_FROMDATA_ERROR`  
  - Negative tests for invalid secret key encodings (short/long/range violations).
- `PrivateKeyRaw = ...`  
  - Raw key material labels used by later `Sign-Message` cases.
- Case comments indicate targeted internals, e.g.:
  - `sample_in_ball requires ... SHAKE blocks`
  - `z_max below/above the limit`
  - `r0_max below/above the limit`
  - `h_ones below/above the limit`
  - `high_bits/low_bits called on the edge case`
  - `power_2_round returns a remainder of 4096`

### Dependencies
- OpenSSL `evp_test` recipe parser (test-file DSL).
- ML-DSA implementation in OpenSSL providers (likely FIPS/provider path).
- Key aliases defined earlier/later in this same file are required for referenced IDs.
- SHAKE-based internals are implicitly depended on by these vectors (comments map to internals).

### Integration role
- This chunk is part of `test/recipes/30-test_evp_data`, so it feeds regression/known-answer coverage for post-quantum signature codepaths.
- It complements basic sign/verify by asserting:
  - deterministic reproducibility,
  - boundary handling in rejection-sampling/bit decomposition paths,
  - robust parser/key-decoding rejection (`KEY_FROMDATA_ERROR`).

### Risks / fragility
- Extremely large hex payloads are typo-prone; one-byte drift causes opaque failures.
- Tight coupling to deterministic/internal behavior can break on implementation refactors even if externally valid.
- FIPS-version gating can silently skip coverage on older builds.
- Repetitive long vectors increase copy/paste risk across adjacent cases.

### Study notes
- Test-case numbering in comments (`#29`, `#30`, …) provides a map to specific edge scenarios.
- Many inputs are short structured 32-byte values acting as deterministic triggers for targeted internal branches.
- Negative key-import tests here are especially important: they validate boundary/range checks, not just signature correctness.

### Chunk 3: `chunk-442cb9be5065-00003-of-00003`

### Source Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_87_wycheproof_sign.txt` (chunk 3/3)

- **Purpose**
  - This chunk is a deterministic-signature test-vector section for `ML-DSA-87` in OpenSSL EVP data tests.
  - It validates exact `Sign-Message` outputs for fixed private keys and fixed input (`48656c6c6f20776f726c64`, “Hello world”).

- **Important symbols / configuration observed**
  - `Ctrl = message-encoding:1`
  - `Ctrl = deterministic:1`
  - `FIPSversion = >=3.5.0` (gates execution to newer FIPS/provider behavior)
  - `PrivateKeyRaw = ML_DSA_87_<n>:ML-DSA-87:<hex...>`
  - `Sign-Message = ML-DSA-87:ML_DSA_87_<n>`
  - `Input = ...`
  - `Output = ...` (very large expected signature/result blob)
  - Commented case labels include:
    - `#54 expand_a requires 43101 SHAKE bytes`
    - `#55 expand_s requires 30 SHAKE blocks`
    - `#56 rej_bounded_poly (sample_uniform_eta) requires 149 SHAKE bytes`
    - `#57 expand_s requires 2093 SHAKE bytes`
    - `#58 power_2_round returns a remainder of -4095`

- **Dependencies and coupling**
  - Depends on EVP test-file parser semantics for `Ctrl`, `PrivateKeyRaw`, `Sign-Message`, and `FIPSversion`.
  - Depends on OpenSSL ML-DSA-87 implementation and deterministic signing path.
  - Strongly coupled to SHAKE/XOF-driven internal behavior (explicit in case comments).

- **Integration role**
  - Acts as regression coverage for edge/internal ML-DSA paths by asserting exact deterministic outputs.
  - Helps detect behavior drift in signing, key decoding, and provider/FIPS-gated code paths.

- **Risks / maintenance concerns**
  - Extremely large inline hex vectors are hard to review and easy to corrupt via formatting or truncation.
  - Deterministic-output tests are brittle against intentional algorithm/provider-output changes.
  - Version gating (`>=3.5.0`) can silently skip coverage on older environments.

- **Study notes**
  - This chunk appears to be the file tail; it starts mid-hex (continuation from prior record) and includes cases 54–58 plus subsequent key material setup.
  - Key IDs in this segment progress through `ML_DSA_87_8` to `ML_DSA_87_12`.
  - Case comments are valuable breadcrumbs for mapping vectors to internal ML-DSA subroutines; keep them aligned with any future vector regeneration.
