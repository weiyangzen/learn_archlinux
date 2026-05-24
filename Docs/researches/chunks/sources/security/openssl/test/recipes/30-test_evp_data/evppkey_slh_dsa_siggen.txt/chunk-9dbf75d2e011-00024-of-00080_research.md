## `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk `00024/00080`)

This chunk is a **data-only segment** of OpenSSL EVP test vectors for **SLH-DSA signature generation** (SHAKE-256f parameter set), likely consumed by the generic EVP test runner.

- **Purpose**
  - Supplies deterministic, reproducible sign-generation vectors (very large hex `Input`/`Output` blobs and raw private keys).
  - Exercises EVP_PKEY/SLH-DSA behavior under fixed controls and FIPS gating.

- **Important symbols / config in this chunk**
  - `Ctrl = deterministic:1`
  - `Ctrl = message-encoding:0`
  - `PrivateKeyRaw = SLH_DSA_SHAKE_256f_151:SLH-DSA-SHAKE-256f:<hex>`
  - `PrivateKeyRaw = SLH_DSA_SHAKE_256f_152:SLH-DSA-SHAKE-256f:<hex>`
  - `FIPSversion = >=3.5.0`
  - `Sign-Message = SLH-DSA-SHAKE-256f:<key-label>`
  - `Extended-Test = 1`
  - Per-case `Input = <hex>` and `Output = <hex>`.

- **Dependencies**
  - OpenSSL EVP test framework/parser for recipe data files.
  - SLH-DSA implementation/provider support (and likely OQS-backed path depending build config).
  - FIPS-capable build/provider version checks (`>=3.5.0`).

- **Integration role**
  - Acts as regression/KAT-like fixture data in recipe `30-test_evp_data`, validating that generated signatures exactly match expected outputs for named keys/messages when deterministic mode is enabled.

- **Risks / maintenance concerns**
  - Extremely large inline hex vectors are fragile to accidental whitespace/newline edits.
  - Mid-chunk starts/ends inside huge blobs; manual editing/review is error-prone.
  - `deterministic:1` is test-specific behavior; mismatches with provider/control handling can cause broad failures.
  - `FIPSversion` gating can hide failures on older/non-FIPS environments.

- **Study notes**
  - Treat each block as a structured test case keyed by `PrivateKeyRaw` label + `Sign-Message`.
  - For debugging failures: verify control parsing first (`deterministic`, `message-encoding`), then key import, then exact hex normalization of `Input`/`Output`.
  - First giant hex region before the shown `Ctrl` lines appears to be trailing data from a previous case due to chunk boundary.
