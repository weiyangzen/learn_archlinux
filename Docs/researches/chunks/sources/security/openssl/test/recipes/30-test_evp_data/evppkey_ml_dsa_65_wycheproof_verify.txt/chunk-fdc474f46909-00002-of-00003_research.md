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
