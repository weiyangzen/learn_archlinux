## Chunk Analysis — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk-9dbf75d2e011-00064-of-00080)

### Purpose
This chunk is a **test-vector segment** for EVP PKEY signature generation, specifically **SLH-DSA SHAKE-256f**. It defines known-answer cases used to verify that signing produces exact expected outputs under configured conditions.

### Key Symbols / Configuration Seen
- `Ctrl = hextest-entropy:<hex>`: injects fixed entropy into the test harness.
- `Ctrl = deterministic:0`: explicitly tests non-deterministic signing path (with controlled entropy for reproducibility).
- `Ctrl = message-encoding:0`: raw message-hex handling mode in this vector format.
- `PrivateKeyRaw = SLH_DSA_SHAKE_256f_<id>:SLH-DSA-SHAKE-256f:<hex>`: raw private key material plus per-case alias.
- `FIPSversion = >=3.5.0`: version gate; vectors apply only when that FIPS/provider capability level is available.
- `Sign-Message = SLH-DSA-SHAKE-256f:<alias>`: operation under test, bound to the alias declared in `PrivateKeyRaw`.
- `Extended-Test = 1`: marks this as heavy/extended coverage data.
- `Input = <hex>` and `Output = <hex>`: message and expected signature KAT pair.

### What This Chunk Contains
- Tail of a previous long hex value (likely prior case output).
- Full visible cases for:
  - `SLH_DSA_SHAKE_256f_464` (with `Input` and `Output`)
  - `SLH_DSA_SHAKE_256f_465` (with `Input` and `Output`)
- Start of case `SLH_DSA_SHAKE_256f_466` with `Input`, but this chunk ends before its `Output` appears.

### Dependencies
- OpenSSL EVP test parser/harness (`evp_test`) that interprets these directives.
- Provider/algorithm implementation for `SLH-DSA-SHAKE-256f`.
- FIPS/provider version logic honoring `FIPSversion` constraints.

### Integration Role
This file feeds recipe `30-test_evp_data`, giving regression/KAT coverage for post-quantum SLH-DSA signing. It helps detect:
- encoding/decoding regressions for raw keys and message hex,
- randomness/entropy plumbing issues,
- provider behavior changes across FIPS-gated versions.

### Risks / Fragility
- Extremely large hex blobs are easy to corrupt with whitespace or truncation.
- Alias mismatches (`Sign-Message` vs `PrivateKeyRaw`) can silently invalidate case intent.
- `deterministic:0` requires harness entropy control; missing/changed entropy semantics can cause false failures.
- Chunk boundaries can hide context (as with `_466`), so partial review may miss case completeness.

### Study Notes
- Treat each block as: controls → key alias → version gate → sign op → input/output pair.
- For debugging failures, first verify alias linkage and `hextest-entropy` parsing before algorithm internals.
- Because `Extended-Test = 1` and huge vectors are present, this section is likely intended for deep PQC conformance/regression rather than quick smoke tests.
