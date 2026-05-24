### Chunk Notes: `evppkey_slh_dsa_sigver.txt` (partial)

- **Purpose:** This chunk is a negative-test segment for SLH-DSA signature verification in OpenSSL EVP data tests, specifically `SLH-DSA-SHAKE-192s`. Every shown case expects `Result = VERIFY_ERROR`.
- **Format/signals observed:** Repeated test records use:
  - `FIPSversion = >=3.5.0` (version gate)
  - `Verify-Message-Public = SLH-DSA-SHAKE-192s:<key-id>`
  - `Input = <hex message>`
  - `Output = <hex signature>`
  - `Ctrl = hextest-entropy:<hex>`, `Ctrl = message-encoding:0`
  - `PublicKeyRaw = <id>:SLH-DSA-SHAKE-192s:<hex>`
  - Comments classify fault type, e.g. `modified signature - SIGHT`, `modified signature - SIGFORS`, `invalid signature - too small`, `modified message`.
- **Important symbols/config:** Key IDs increment (`..._479` to `..._484` in this slice). Fault labels target internal SLH-DSA structures (e.g., `SIGHT`, `SIGFORS`) and message tampering/length violations.
- **Dependencies/integration role:** Parsed by OpenSSL’s EVP test framework in `test/recipes/30-test_evp_data`; validates provider/FIPS-capable SLH-DSA verify behavior and rejection paths in CI/regression runs.
- **Risks in this data region:** Extremely long hex blobs are fragile to truncation/transcription errors; this chunk begins/ends mid-stream, so individual records may be incomplete at boundaries. Version gating can hide failures on older builds.
- **Study notes:** Treat this as a corpus of malformed-signature classes for one parameter set (`SHAKE-192s`), useful for mapping how OpenSSL enforces signature structure checks versus message/key mismatch checks.
