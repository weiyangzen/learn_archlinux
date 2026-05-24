### CHUNK Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (partial)

**Purpose**
- This chunk is part of OpenSSL EVP test-vector data for **SLH-DSA signature verification** (ACVP-derived, FIPS 205 context).
- The visible records are **negative verification cases**: mutated signatures are expected to fail with `Result = VERIFY_ERROR`.

**Important symbols / configuration in this chunk**
- `FIPSversion = >=3.5.0`
  - Gates these vectors to OpenSSL versions with SLH-DSA/FIPS support.
- `PublicKeyRaw = <id>:SLH-DSA-SHA2-192f:<hex>`
  - Declares raw public keys and symbolic IDs (`SLH_DSA_SHA2_192f_190`, `_191`, `_192`).
- `Verify-Message-Public = SLH-DSA-SHA2-192f:<key-id>`
  - Binds verify operation to algorithm and key alias.
- `Input = <hex>`
  - Message or message-representation payload for verify path.
- `Output = <hex>`
  - Signature bytes under test.
- `Ctrl = hextest-entropy:<hex>`
  - Extra control metadata for deterministic test harness behavior.
- `Ctrl = message-encoding:0`
  - Uses encoding mode `0` in this section.
- `# modified signature - SIGFORS` / `# modified signature - SIGHT`
  - Mutation category labels for corrupted signature components.
- `Result = VERIFY_ERROR`
  - Required expected outcome for all shown cases.

**Dependencies**
- OpenSSL test harness (`evp_test`) parser/executor for recipe data files.
- SLH-DSA implementation in OpenSSL EVP/PKEY verify path.
- FIPS-conditioned feature availability (`>=3.5.0`).

**Integration role**
- Serves as regression/robustness coverage for SLH-DSA verify-reject behavior.
- Confirms that structurally valid-looking but internally altered signatures (`SIGFORS`, `SIGHT`) are rejected.
- Contributes to FIPS-oriented algorithm validation by proving failure handling, not only success paths.

**Risks / pitfalls**
- Very large hex payloads make manual review brittle; accidental truncation/format drift can silently invalidate vectors.
- Semantics of `Input`/`Output` and mutation labels are harness-defined; misreading field meaning can produce wrong tooling or migration scripts.
- If parser rules for `Ctrl` fields change, these vectors may fail for harness reasons rather than crypto reasons.

**Study notes**
- Treat this file as **data-driven tests**, not executable logic: behavior is encoded by field grammar + expected result.
- In this chunk, `_190`, `_191`, `_192` are all `SLH-DSA-SHA2-192f` + `message-encoding:0` + `VERIFY_ERROR`, differing mainly by key/material and mutation tag.
- For deeper root-cause study, pair these vectors with:
  - `evp_test` format handling code,
  - SLH-DSA verify implementation,
  - documentation for mutation labels (`SIGFORS`, `SIGHT`) in ACVP/NIST context.
