### `evppkey_slh_dsa_sigver.txt` (chunk `be7d2c80cadf-00046`)
**Purpose**
- This chunk is raw EVP test-vector data for **SLH-DSA SHAKE-256f signature verification** in OpenSSL’s `30-test_evp_data` suite.
- It encodes long hex `Input`/`Output` pairs plus expected verdicts (`Result = VERIFY_ERROR`), including negative tests and at least one positive test setup.

**Important symbols / configuration seen**
- `PublicKeyRaw = <id>:SLH-DSA-SHAKE-256f:<hex>` defines named raw public keys (e.g., `SLH_DSA_SHAKE_256f_243`, `_244`).
- `Verify-Message-Public = SLH-DSA-SHAKE-256f:<key-id>` selects verify operation + key alias.
- `FIPSversion = >=3.5.0` gates execution to FIPS builds at/after 3.5.0.
- `Ctrl = hextest-entropy:<hex>` and `Ctrl = message-encoding:0` control deterministic parsing/encoding behavior in the EVP test harness.
- `Result = VERIFY_ERROR` marks expected failure for malformed/invalid signatures.
- Inline comments classify intent (e.g., `# invalid signature - too small`).

**Dependencies**
- OpenSSL EVP test parser and recipe runner (`test/recipes/30-test_evp*` flow).
- Provider support for `SLH-DSA-SHAKE-256f` and FIPS-version conditional handling.
- Correct hex decoding/path through EVP_PKEY verify logic for SLH-DSA.

**Integration role**
- Feeds regression coverage for SLH-DSA verify paths: rejects malformed/undersized signatures and validates known-good vectors.
- Helps ensure provider + FIPS behavior stays stable across releases.

**Risks / fragility**
- Extremely large hex blobs are error-prone (copy/paste truncation, single-nybble corruption).
- Chunk boundary cuts semantic units; final “valid signature” case appears to start here but likely completes in another chunk.
- Readability is low; debugging failures requires tooling rather than manual inspection.

**Study notes**
- Treat this as a declarative mini-language: operation line, key binding, message/signature blobs, expected result.
- For review, focus on directive consistency (`Verify-Message-Public`, `PublicKeyRaw`, `Result`) and vector completeness rather than blob contents.
- Useful sanity check pattern: each negative case should end with explicit `VERIFY_ERROR`; positive cases should have an explicit success result (possibly outside this chunk).
