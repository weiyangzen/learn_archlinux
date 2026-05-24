# Research: sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_65_wycheproof_verify.txt

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_65_wycheproof_verify.txt`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_65_wycheproof_verify.txt/chunk-fdc474f46909-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_65_wycheproof_verify.txt/chunk-fdc474f46909-00002-of-00003_research.md` |
| 3 | 524288-607871 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_65_wycheproof_verify.txt/chunk-fdc474f46909-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-fdc474f46909-00001-of-00003`

## File: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_65_wycheproof_verify.txt` (chunk 1/3)

### Purpose
- Test-vector data file for OpenSSL EVP PKEY verify-path testing of **ML-DSA-65**.
- Declares it is generated from Wycheproof ML-DSA standard vectors (version 1), then adapted to OpenSSL’s `evp_test` data format.
- This chunk is a **partial view** (first ~256 KiB), containing the public key setup and many numbered verify cases.

### Important symbols / configuration seen
- `PublicKeyRaw = ML_DSA_65_1:ML-DSA-65:<hex...>`
  - Defines reusable raw public key fixture `ML_DSA_65_1`.
- Per-test common fields:
  - `FIPSversion = >=3.5.0` (gates these cases on FIPS/provider version support)
  - `Verify-Message-Public = ML-DSA-65:ML_DSA_65_1`
  - `Input = <hex message>`
  - `Output = <hex signature bytes>` (for verify tests, this is the signature to verify)
- Controls:
  - `Ctrl = message-encoding:1`
  - `Ctrl = deterministic:1`
  - Optional `Ctrl = hexcontext-string:<hex...>` for context-bound verification behavior.
- Expected outcomes:
  - No `Result` line appears to mean success expectation.
  - Explicit failures include `Result = VERIFY_ERROR` and `Result = PKEY_CTRL_ERROR`.

### Dependencies
- OpenSSL EVP test harness/parser (`evp_test` recipe framework) that interprets `Verify-Message-Public`, `Ctrl`, and `Result`.
- ML-DSA implementation + provider support (notably FIPS-gated at `>=3.5.0`).
- Wycheproof/C2SP upstream vectors as source material.

### Integration role
- Acts as negative/positive verification corpus for recipe-driven regression tests.
- Exercises:
  - Valid baseline verification.
  - Context handling (`hexcontext-string` empty/non-empty/long/too long).
  - Signature encoding/length/boundary checks.
  - Robust rejection of tampered internals (`c_tilde`, `z[i]`, hints, padding, repeated hints).
  - Error-path correctness (`VERIFY_ERROR` vs control-level `PKEY_CTRL_ERROR`).

### Risks / quality concerns
- Very large inline hex payloads are hard to audit manually and easy to damage during edits.
- Vector comments mention “buffer overflow” scenarios; correctness depends on strict parser/decoder bounds checking.
- Distinguishing semantic failures (`VERIFY_ERROR`) from control/config failures (`PKEY_CTRL_ERROR`) is critical; misclassification could mask bugs.
- FIPS version gate can silently skip coverage in mismatched environments.

### Study notes
- In this format, verify tests use `Output` for signature bytes.
- The numbered cases are structured as targeted adversarial mutations of an otherwise valid signature.
- “signature that takes N iteration(s)” cases are included as verify inputs; despite signer-side provenance, verify should accept exact provided signatures (unless `Result` says otherwise).

### Chunk 2: `chunk-fdc474f46909-00002-of-00003`

## `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_65_wycheproof_verify.txt` (chunk `00002/00003`)

**Purpose**
- This chunk is a large ML-DSA-65 verification corpus for OpenSSL `evp_test`, focused on Wycheproof-style edge/pathological cases.
- It exercises both successful verify paths and expected key-decoding failures.

**Important symbols / configuration**
- `FIPSversion = >=3.5.0`: gates these vectors to builds with ML-DSA support in that FIPS/version range.
- `Verify-Message-Public = ML-DSA-65:<key-id>`: main operation under test.
- `Input` + `Output`: message/signature pair data for verify tests (large hex payloads).
- `Ctrl = message-encoding:1`, `Ctrl = deterministic:1`: fixed encoding and deterministic behavior flags for stable replay.
- `KeyFromData = ML-DSA-65`, `Ctrl = hexpub:<...>`: explicit public-key import tests.
- `PublicKeyRaw = <name>:ML-DSA-65:<hex>`: inline raw key material for additional negative/edge cases.
- `Result = KEY_FROMDATA_ERROR`: expected failure on malformed key encodings.

**What this chunk specifically covers**
- Cases labeled `#39` onward with “signature that takes N iteration(s)” and similar labels validate hard-to-hit internal rejection/loop behavior.
- Boundary tests like:
  - `z_max below/above the limit`
  - `r0_max below/above the limit`
  - `h_ones below/above the limit`
  - edge calls for `high_bits` / `low_bits`
- Key parsing robustness:
  - short/long public key (`KEY_FROMDATA_ERROR`)
  - malformed private/public-key component scenarios (`s1`, `s2`, `t1`-related cases)
- XOF/rejection-sampling stress markers:
  - `sample_in_ball requires ... SHAKE ...`
  - `rej_ntt_poly (sample_uniform) requires ... SHAKE blocks`
  - `expand_a requires ... SHAKE blocks`

**Dependencies / integration role**
- Depends on OpenSSL EVP test recipe parser and ML-DSA-65 implementation paths (verify + key import).
- Integrates as deterministic regression coverage in recipe-based crypto tests, especially for FIPS/provider behavior and decoding strictness.

**Risks / maintenance concerns**
- Extremely large inline hex vectors are brittle to manual edits and hard to diff-review.
- Label-to-behavior coupling is implicit; accidental vector corruption may be hard to localize.
- Duplicate-looking blocks are easy to mis-edit; strict parser formatting is required (`Ctrl`, `Result`, key labels).

**Study notes**
- For understanding failures, group by label category first (iteration count, bounds, key parse) rather than by raw hex content.
- Track `Result`-annotated entries separately: they assert parser/import failure, not signature validity.
- This chunk is clearly mid-file and should be read with adjacent chunks for full key alias definitions and complete vector set.

### Chunk 3: `chunk-fdc474f46909-00003-of-00003`

## Chunk Notes: `evppkey_ml_dsa_65_wycheproof_verify.txt` (tail, tests `#76`–`#83`)

- **Purpose**
  - This chunk is a vector-driven verify test segment for `ML-DSA-65` in OpenSSL EVP test format.
  - It focuses on deterministic edge cases around rejection sampling and rounding behavior during signature verification.

- **Important symbols / configuration**
  - `FIPSversion = >=3.5.0`: gates these vectors to newer FIPS-capable builds.
  - `Verify-Message-Public = ML-DSA-65:<key-id>`: verifies signature `Output` for `Input` using the named raw public key.
  - `PublicKeyRaw = ML_DSA_65_<n>:ML-DSA-65:<hex>`: declares test key material.
  - `Ctrl = message-encoding:1` and `Ctrl = deterministic:1`: forces deterministic test-mode encoding/behavior.
  - Comment labels document targeted internals and edge conditions:
    - `rej_ntt_poly (sample_uniform)` with specific SHAKE-byte demand.
    - `expand_a` with very large SHAKE-byte demand.
    - `rej_bounded_poly (sample_uniform_eta)` with tiny/medium SHAKE consumption.
    - `expand_s` with SHAKE block/byte requirements.
    - `power_2_round` remainder boundaries `4096` and `-4095`.

- **Dependencies**
  - OpenSSL EVP test recipe parser (`evp_test`-style data file consumption).
  - ML-DSA-65 implementation paths (especially SHAKE-based expansion/rejection sampling and rounding logic).
  - FIPS/provider configuration that honors the `FIPSversion` gate.

- **Integration role**
  - Supplies regression vectors to ensure verify-path correctness for difficult deterministic cases, especially where internal sampling/rounding edge behavior could alter signatures or acceptance.

- **Risks / maintenance concerns**
  - Extremely large hex blobs are fragile to formatting edits; a single character change invalidates a vector.
  - Gated by `>=3.5.0`, so older CI matrices may silently skip this coverage.
  - Some outputs are intentionally identical across different labeled cases (`#78`/`#79`, `#82`/`#83`), which is useful for boundary testing but can obscure whether distinct internal branches are truly exercised unless instrumentation is used.

- **Study notes**
  - This is a partial tail chunk; full-file context (earlier key/vector setup and case numbering) is needed for complete coverage mapping.
  - To validate branch coverage claims, correlate these case IDs with ML-DSA implementation traces or coverage reports, not only pass/fail verification output.
