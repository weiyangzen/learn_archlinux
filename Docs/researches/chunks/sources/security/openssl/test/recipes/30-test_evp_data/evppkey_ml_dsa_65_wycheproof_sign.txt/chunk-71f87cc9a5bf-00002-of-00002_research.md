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
