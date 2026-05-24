### Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (bytes `19398656-19660800`)

**Purpose**
- Data-driven EVP test vectors for **SLH-DSA-SHAKE-256s** signature verification.
- This chunk is mostly negative verification coverage (`VERIFY_ERROR`) plus the start of a labeled valid-case block.

**Important symbols/configuration**
- `FIPSversion = >=3.5.0`: gate these vectors to FIPS-capable versions.
- `PublicKeyRaw = <alias>:SLH-DSA-SHAKE-256s:<hex>`: defines raw public keys (e.g., `_492`, `_493`, `_494`).
- `Verify-Message-Public = SLH-DSA-SHAKE-256s:<alias>`: selects algorithm + key alias for verify operation.
- `Input = <hex>` and `Output = <hex>`: message/signature payloads used by the verify test stanza.
- `Ctrl = hextest-entropy:<hex>`: deterministic entropy seed for reproducible behavior.
- `Ctrl = message-encoding:0`: raw message encoding mode.
- Explicit outcomes:
  - `# invalid signature - too large` → `Result = VERIFY_ERROR`
  - `# modified signature - R` → `Result = VERIFY_ERROR`
  - `# valid signature and message - signature should verify successfully` appears, but success/final result line is not visible in this chunk slice.

**Dependencies**
- Consumed by OpenSSL’s EVP test harness (recipe `30-test_evp_data` / `evp_test` parser).
- Depends on SLH-DSA provider support and FIPS-version conditional execution.
- Alias linking (`PublicKeyRaw` ↔ `Verify-Message-Public`) is required for each test block to resolve keys correctly.

**Integration role**
- Verifies verifier-side robustness for SLH-DSA:
  - boundary failure (`too large` signature),
  - tampering failure (`R` component modified),
  - and likely a positive control case (starts in this chunk).

**Risks**
- Extremely large inline hex vectors are fragile; accidental edits are hard to detect by review.
- Chunk starts/ends mid-stream, so case boundaries and final expected result for the “valid” block can be missed.
- FIPS gating can silently reduce coverage on non-matching test environments.

**Study notes**
- Treat each comment-delimited block as a test case unit and track: key alias, controls, expected result.
- For this file, automated linting (hex length/checksum/field presence) is valuable to catch corruption.
- Cross-check neighboring chunks to confirm the valid-case `Result` line and full block completeness.
