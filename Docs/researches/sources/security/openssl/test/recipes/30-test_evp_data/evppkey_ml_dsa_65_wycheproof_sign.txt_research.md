# Research: sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_65_wycheproof_sign.txt

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_65_wycheproof_sign.txt`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_65_wycheproof_sign.txt/chunk-71f87cc9a5bf-00001-of-00002_research.md` |
| 2 | 262144-523586 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_65_wycheproof_sign.txt/chunk-71f87cc9a5bf-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-71f87cc9a5bf-00001-of-00002`

## `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_65_wycheproof_sign.txt` (CHUNK 1/2)

### Purpose
- EVP data-driven test vectors for **ML-DSA-65 signing** in OpenSSL.
- Validates behavior against Wycheproof-derived vectors (header references C2SP/Wycheproof source and version 1).
- Focuses on deterministic signing outputs and context-handling edge cases.

### Important symbols/configuration
- `PrivateKeyRaw = ML_DSA_65_1:ML-DSA-65:<hex...>`
  - Defines a reusable raw private key fixture (`ML_DSA_65_1`) for all tests in this chunk.
- `FIPSversion = >=3.5.0`
  - Gates these tests to FIPS versions that support this algorithm/behavior.
- `Sign-Message = ML-DSA-65:ML_DSA_65_1`
  - Test operation: sign with ML-DSA-65 using the named key.
- `Input = <hex...>` / `Output = <hex...>`
  - Known-answer vectors for deterministic signatures.
- `Ctrl = message-encoding:1`
- `Ctrl = deterministic:1`
  - Enforces deterministic mode and a specific message-encoding mode.
- `Ctrl = hexcontext-string:<hex...>`
  - Supplies signing context for context-aware test cases.
- `Result = PKEY_CTRL_ERROR`
  - Explicit negative test expectation for oversized/invalid context control.

### Dependencies
- OpenSSL EVP test harness/parser for `evp_data` recipe files.
- ML-DSA implementation and provider wiring (including FIPS-provider behavior).
- Control-channel support for `hexcontext-string`, deterministic mode, and message-encoding mode.

### Integration role
- Sits in OpenSSL’s `30-test_evp_data` suite as conformance/regression coverage for post-quantum signing.
- Verifies:
  - baseline sign output,
  - empty/non-empty/long context behavior,
  - explicit failure on too-long context,
  - signatures requiring different internal iteration counts (labels like “takes N iteration(s)” from 1 up through at least 33 in this chunk).

### Risks / fragility
- Very large static vectors: easy to corrupt during merges/edits; hard to review manually.
- Deterministic-output tests are tightly coupled to implementation details; any encoding/control semantics drift will fail many vectors.
- FIPS gating may hide failures in non-matching environments if test matrix is incomplete.
- Chunk is partial (`00001-of-00002`), so full scenario coverage and file terminus are not visible here.

### Study notes
- File uses section headers (`# <id> <description>`) plus command/value pairs consumed by EVP test framework.
- Key semantic checkpoints in this chunk:
  - context handling (`empty`, `non-empty`, `longest`, `too long`),
  - negative control-path assertion (`PKEY_CTRL_ERROR`),
  - rejection/iteration-behavior probing via crafted `Input` values.
- For follow-up, inspect chunk 2 to confirm remaining cases and final completeness.

### Chunk 2: `chunk-71f87cc9a5bf-00002-of-00002`

### Chunk Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_65_wycheproof_sign.txt` (partial, bytes `262144-523586`)

**Purpose**
- This chunk is a large vector-driven EVP test segment for **ML-DSA-65 signing** behavior.
- It validates deterministic signing outputs, internal rejection-sampling edge behavior, and private-key decoding failure paths (`KeyFromData`).

**What’s in this chunk**
- Test cases mostly numbered **`#39` to `#67`** (plus a cut-in from the prior case).
- Repeated controls:
  - `Ctrl = message-encoding:1`
  - `Ctrl = deterministic:1`
  - `FIPSversion = >=3.5.0`
- Main operation types:
  - `Sign-Message = ML-DSA-65:<key-id>`
  - `KeyFromData = ML-DSA-65` with `Ctrl = hexpriv:<...>`
  - `PrivateKeyRaw = <name>:ML-DSA-65:<...>`

**Important symbols/configuration**
- **Algorithm/key selectors**
  - `ML-DSA-65`
  - key labels like `ML_DSA_65_1`, and derived raw-key labels `ML_DSA_65_6` … `ML_DSA_65_12`.
- **Deterministic signing mode**
  - Same input/key should map to exact expected `Output` bytes.
- **FIPS gating**
  - Entire section is conditionally active only for FIPS provider/version support `>=3.5.0`.
- **Negative parse/validation expectations**
  - `Result = KEY_FROMDATA_ERROR` for malformed key material:
    - short private key
    - long private key
    - out-of-range `s1` / `s2` vectors

**Coverage themes in this chunk**
- Iteration-count-sensitive signing cases (`signature that takes N iteration(s)`).
- Internal edge-condition probes:
  - `sample_in_ball requires ... SHAKE blocks/bytes`
  - `z_max below/above the limit`
  - `r0_max below/above the limit`
  - `h_ones below/above the limit`
  - `high_bits` / `low_bits` edge cases
  - `rej_ntt_poly`, `rej_bounded_poly`, `expand_a`, `expand_s`
  - `power_2_round` remainder edge values (`4096`, `-4095`)

**Dependencies / integration role**
- Depends on OpenSSL’s EVP test-data runner/parser semantics (`Ctrl`, `Sign-Message`, `KeyFromData`, `PrivateKeyRaw`, `Result`).
- Integrates with ML-DSA implementation/provider behavior (including FIPS path) by asserting exact byte-for-byte signatures and strict key import validation.

**Risks / maintenance concerns**
- Very large embedded hex vectors are fragile and hard to review manually.
- Deterministic mode is excellent for regression detection but may mask issues that only appear in non-deterministic/randomized flows.
- Heavy reliance on internal-edge-vector intent (iteration counts, SHAKE block counts) can become stale if implementation details change while behavior remains valid.

**Study notes**
- Map each numbered case to ML-DSA subroutine intent (sampling, decomposition, bounds checks) for easier failure triage.
- Track repeated identical input/output pairs across edge-case labels to distinguish “same signature, different internal path assertion” from true new vectors.
- Key IDs (`ML_DSA_65_6`+) are introduced via `PrivateKeyRaw` in this region; earlier-file definitions likely provide base keys referenced by `_1`.
