### Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk `...00047-of-00080`)

**Purpose**
- This chunk is test-vector data for EVP_PKEY signature generation of **SLH-DSA** (SPHINCS+-family) in OpenSSL’s `evp_test` recipe format.
- It validates that signing outputs match fixed known-answer vectors across parameter sets (seen here: `SLH-DSA-SHA2-256f`, `SLH-DSA-SHAKE-128f`).

**Important symbols/configuration seen**
- `PrivateKeyRaw = <id>:<alg-name>:<hex>`: raw private key material for a named test case.
- `Sign-Message = <alg-name>:<id>`: execute signing using that key/algorithm.
- `Input = <hex>` / `Output = <hex>`: message and expected signature bytes.
- `Ctrl = hextest-entropy:<hex>`: inject fixed entropy for randomized signing paths.
- `Ctrl = deterministic:0`: explicitly non-deterministic mode; entropy control is required for reproducible KATs.
- `Ctrl = message-encoding:1` and `Ctrl = hexcontext-string:<hex>`: enable encoded-message/context behavior for SLH-DSA tests.
- `FIPSversion = >=3.5.0`: gate these vectors to FIPS/provider versions that support this behavior.
- `Extended-Test = 1` appears on some cases, likely enabling extra checks for that vector set.

**Dependencies / integration role**
- Consumed by OpenSSL’s `evp_test` parser and SLH-DSA EVP_PKEY implementation.
- Depends on provider support for these algorithm names and key import/sign paths (default/FIPS provider behavior).
- This file acts as regression/KAT coverage in the OpenSSL test suite (`recipes/30-test_evp_data`).

**Risks / fragility**
- Very large inline hex vectors are hard to review and easy to corrupt with whitespace/line edits.
- Parser-format sensitivity (`Ctrl`, colon-delimited fields, ordering) can cause silent mis-tests or parse failures.
- Version gating (`FIPSversion`) can mask regressions if not kept aligned with provider feature rollout.
- Non-deterministic mode without proper `hextest-entropy` would make tests flaky.

**Study notes**
- This chunk starts/ends mid-stream; the leading giant hex block is likely continuation of a prior vector record.
- For deeper understanding, cross-check:
  - `evp_test` control handling for `hextest-entropy`, `message-encoding`, and context string fields.
  - SLH-DSA signing path in provider code to see exactly how `deterministic:0` + injected entropy affects signature generation.
