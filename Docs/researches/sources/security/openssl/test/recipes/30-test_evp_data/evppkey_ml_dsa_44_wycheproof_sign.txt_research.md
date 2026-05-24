# Research: sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_44_wycheproof_sign.txt

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_44_wycheproof_sign.txt`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_44_wycheproof_sign.txt/chunk-01239ad16e86-00001-of-00002_research.md` |
| 2 | 262144-383332 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_44_wycheproof_sign.txt/chunk-01239ad16e86-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-01239ad16e86-00001-of-00002`

## `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_44_wycheproof_sign.txt` (CHUNK notes)

**Purpose**
- Data-driven EVP test vector file for ML-DSA-44 signing, derived from Wycheproof (`MlDsaSign`), focused on deterministic signature behavior and boundary/error handling.
- Exercises both valid signatures and expected failures (`Result = PKEY_CTRL_ERROR`, `Result = KEY_FROMDATA_ERROR`).

**Important symbols / configuration**
- `PrivateKeyRaw = ML_DSA_44_1:ML-DSA-44:<hex>` defines a reusable raw private key fixture.
- `FIPSversion = >=3.5.0` gates tests to supported OpenSSL/FIPS versions.
- `Sign-Message = ML-DSA-44:ML_DSA_44_1` selects algorithm + key alias for signing operation.
- `Input` / `Output` pairs are fixed-message deterministic signature vectors.
- `Ctrl` directives drive per-test options:
  - `message-encoding:1`
  - `deterministic:1`
  - `hexcontext-string:<hex>` (including empty, non-empty, max-ish, and too-long context cases)
  - `hexpriv:<hex>` for key-import negative tests.
- `KeyFromData = ML-DSA-44` + `Result = KEY_FROMDATA_ERROR` validate key decoding length/range checks.
- Labeled scenarios include baseline, context length behavior, iteration-count-triggering inputs, and edge conditions (`z_max`, `r0_max`, `h_ones`, `high_bits`, `low_bits`).

**Dependencies**
- Depends on OpenSSL EVP test harness parsing this `.txt` grammar (recipes/evp_data framework).
- Depends on ML-DSA implementation and provider controls for context handling and deterministic mode.
- Depends on Wycheproof vector semantics (version noted in header).

**Integration role**
- Serves as conformance/regression corpus in the OpenSSL test recipe pipeline for post-quantum signature handling.
- Verifies deterministic reproducibility and strict control validation across normal and adversarial parameter sets.

**Risks / fragility**
- Very large inline hex blobs are hard to review manually and easy to corrupt via formatting/whitespace edits.
- Repeated long `Output` values can hide accidental duplicate/misaligned vectors.
- Version gating (`>=3.5.0`) may silently skip coverage in older CI environments.
- Context-length boundary intent is encoded implicitly in data; brittle if control semantics change.

**Study notes**
- Read this as a declarative test DSL: each numbered block is an independent test case.
- Prioritize understanding `Ctrl` semantics; most negative tests are control-plane validation, not pure crypto mismatch.
- For maintainability checks, diff by case labels (`# N ...`) and verify expected `Result` transitions around boundary cases.
- This chunk appears to include broad mid-file coverage; confirm whether additional tail cases exist beyond this chunk in the full source.

### Chunk 2: `chunk-01239ad16e86-00002-of-00002`

### CHUNK Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_44_wycheproof_sign.txt` (chunk `00002/00002`)

**Purpose**
- This chunk is a late segment of OpenSSL EVP data-driven tests for `ML-DSA-44` signing (Wycheproof-derived file).
- It focuses on malformed-key rejection plus algorithmic edge-case signing vectors expected to be deterministic and byte-exact.

**Important symbols / configuration in this chunk**
- `FIPSversion = >=3.5.0`: gates all listed cases to newer FIPS/provider behavior.
- `KeyFromData = ML-DSA-44` + `Ctrl = hexpriv:...` + `Result = KEY_FROMDATA_ERROR`:
  - negative tests for invalid private-key material (example comment: `s2 vector out of range`).
- `PrivateKeyRaw = ML_DSA_44_<id>:ML-DSA-44:<hex>`:
  - defines named raw keys reused by later `Sign-Message` cases.
- `Sign-Message = ML-DSA-44:ML_DSA_44_<id>` + `Input` + `Output`:
  - deterministic signature KATs; very long expected outputs must match exactly.
- `Ctrl = message-encoding:1` and `Ctrl = deterministic:1`:
  - explicit signing mode controls in each signing case.
- Case comments `#54`..`#65` indicate targeted internal boundaries:
  - `rej_ntt_poly`, `expand_a`, `rej_bounded_poly`, `expand_s`
  - `power_2_round` remainder at `4096` / `-4095`
  - `ct0_max` below/above limit.

**Dependencies / integration role**
- Consumed by OpenSSL’s `evp_test` recipe framework (`30-test_evp_data`).
- Exercises EVP PKEY ML-DSA import/sign paths, including:
  - key parsing/validation (`KEY_FROMDATA_ERROR`)
  - deterministic signing internals and rejection-sampling boundary handling.
- Integrates with provider/FIPS-specific behavior via `FIPSversion` constraints.

**Risks and fragility**
- High brittleness: byte-for-byte expected signatures can fail from subtle encoding/provider behavior changes.
- Parser/load stress: extremely long hex lines increase risk of truncation or formatting mistakes in edits.
- Coverage skew: this chunk is FIPS-gated; non-FIPS runs may miss these regressions.
- Boundary cases are precise; implementation changes around sampling/rounding limits can break vectors unexpectedly.

**Study notes**
- This chunk appears to be the “deep edge-case” tail of the file, moving from invalid key ingestion to deterministic internal-boundary KATs.
- Several cases reuse the same message (`48656c6c6f20776f726c64`) to isolate algorithm-path differences to key/vector construction.
- The `ct0_max` pair (`below` vs `above`) is useful for checking strict inequality handling in verifier/signer logic.
