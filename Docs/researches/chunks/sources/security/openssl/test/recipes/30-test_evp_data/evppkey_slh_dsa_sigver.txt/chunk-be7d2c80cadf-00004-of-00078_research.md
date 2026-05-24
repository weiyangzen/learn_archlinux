### Chunk Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (bytes `786432-1048576`)

- **Purpose (in this chunk):** Data-driven EVP verification vectors for `SLH-DSA-SHA2-192f`, mixing expected-failure and expected-success signature verification cases.
- **What’s visible structurally:**
  - Large hex blobs under `Input` and `Output` (message/signature material in test-vector form).
  - Key binding lines like `PublicKeyRaw = SLH_DSA_SHA2_192f_32/..._33/..._34`.
  - Operation selector: `Verify-Message-Public = SLH-DSA-SHA2-192f:<key-id>`.
  - Policy gate: `FIPSversion = >=3.5.0`.
  - Controls: `Ctrl = hextest-entropy:...`, `Ctrl = message-encoding:1`, `Ctrl = hexcontext-string:...`.
  - Expected outcome markers such as `Result = VERIFY_ERROR`.
  - Case comments: `# invalid signature - too small`, `# valid signature and message - signature should verify successfully`, `# modified signature - R`.

- **Important symbols/configuration to track:**
  - `message-encoding:1` and `hexcontext-string` suggest context-aware message formatting is part of verification behavior.
  - `hextest-entropy` indicates deterministic entropy injection for repeatable test behavior.
  - `FIPSversion` gate means these vectors are intended only where SLH-DSA support is present in that version range.

- **Dependencies and integration role:**
  - Depends on OpenSSL’s EVP data-file parser/test harness for recipe `30-test_evp_data`.
  - Exercises SLH-DSA verify path via provider-backed EVP PKEY implementation.
  - Acts as regression coverage for:
    - malformed signature rejection,
    - modified-signature rejection,
    - known-good signature acceptance.

- **Risks / maintenance concerns:**
  - Extremely long hex vectors are brittle; one-byte edits can silently invalidate intent.
  - Chunk starts/ends mid-stream, so some case boundaries or final `Result` lines may be outside view.
  - Version-gated tests can be skipped in unsupported environments, reducing practical coverage.

- **Study notes:**
  - When reviewing full file, confirm per-case delimiter boundaries and explicit expected result for each case.
  - Compare the “valid” case against adjacent “modified signature - R” to identify exactly which field mutation drives failure.
  - Verify how `Ctrl` fields map to SLH-DSA verify internals in the EVP test harness/parser.
