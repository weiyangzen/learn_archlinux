### `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (chunk `...00048-of-00078`)

**Purpose (from this chunk)**
- This chunk is test-vector data for **SLH-DSA signature verification** in OpenSSL’s EVP data-driven tests.
- It focuses on **negative verification cases** (`Result = VERIFY_ERROR`), including:
  - `# invalid signature - too large`
  - `# modified signature - SIGFORS`

**Important symbols / configuration seen**
- `Ctrl = hextest-entropy:<hex>`: per-test deterministic entropy/control input.
- `Ctrl = message-encoding:0`: explicit message encoding mode.
- `Result = VERIFY_ERROR`: expected failure outcome.
- `PublicKeyRaw = <alias>:SLH-DSA-SHAKE-256f:<hex>`: raw key material registration.
- `FIPSversion = >=3.5.0`: version gate for FIPS-provider execution.
- `Verify-Message-Public = SLH-DSA-SHAKE-256f:<alias>`: operation + key binding.
- `Input = <hex>` and `Output = <hex>`: message and signature bytes under test.

**Dependencies / coupling**
- OpenSSL EVP test recipe parser (`key = value` format and `Ctrl` directives).
- SLH-DSA implementation (`SLH-DSA-SHAKE-256f`) in active providers.
- FIPS test gating logic (`FIPSversion` conditional handling).

**Integration role**
- Feeds `30-test_evp_data` recipe-driven verification runs.
- Acts as regression coverage for rejecting malformed/invalid SLH-DSA signatures under EVP, including FIPS-conditioned behavior.

**Risks / maintenance concerns**
- Extremely large hex payloads are fragile: easy to truncate/corrupt during edits.
- This chunk begins/contains long opaque hex blocks; boundary mistakes can desynchronize test parsing.
- Version-gated cases may be silently skipped on older FIPS versions, reducing effective coverage if not monitored.

**Study notes**
- Treat each block as an independent test case keyed by `Result`.
- Track alias flow: `PublicKeyRaw` defines labels later consumed by `Verify-Message-Public`.
- Negative-case taxonomy is encoded in comments (`too large`, `SIGFORS`); useful anchors when mapping failures to algorithm subcomponents.
