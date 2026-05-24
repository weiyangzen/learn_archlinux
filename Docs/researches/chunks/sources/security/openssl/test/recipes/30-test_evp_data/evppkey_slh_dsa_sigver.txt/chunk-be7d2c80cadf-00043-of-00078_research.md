## CHUNK Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (`chunk-be7d2c80cadf-00043-of-00078`)

- **Scope caveat:** This chunk is a partial slice of one large test-vector file; it starts/ends inside long hex blobs, so some case boundaries are incomplete.

### Purpose
- Encodes **negative verification vectors** for SLH-DSA (`SLH-DSA-SHAKE-192f`) in OpenSSL EVP data-driven tests.
- Confirms verifier behavior for malformed/tampered inputs by expecting `Result = VERIFY_ERROR`.

### Important symbols / configuration
- `PublicKeyRaw = <alias>:SLH-DSA-SHAKE-192f:<hex>` defines raw public keys used by later verify operations.
- `Verify-Message-Public = SLH-DSA-SHAKE-192f:<key_alias>` selects algorithm + key for verification.
- `Input = ...` and `Output = ...` carry message/signature payloads (hex-encoded).
- `Result = VERIFY_ERROR` is the expected outcome for these invalid cases.
- `FIPSversion = >=3.5.0` gates these vectors to FIPS-capable builds/version range.
- `Ctrl = hextest-entropy:<hex>` and `Ctrl = message-encoding:0` set test harness controls (deterministic entropy + raw/binary message encoding mode).

### Cases visible in this chunk
- `# invalid signature - too small`
- `# modified message`
- `# modified signature - SIGFORS`

### Dependencies
- OpenSSL EVP test harness parser/executor for recipe files.
- SLH-DSA implementation and parameter set `SHAKE-192f`.
- FIPS-provider/version gating logic for conditional execution.

### Integration role
- Part of `30-test_evp_data` regression coverage: catches acceptance of malformed signatures or altered messages.
- Provides high-volume fixed vectors to ensure deterministic, reproducible failure expectations across builds.

### Risks / maintenance concerns
- Extremely large inline hex blobs are hard to review and prone to accidental truncation/edit corruption.
- Partial chunk boundaries make manual auditing of record completeness difficult.
- Alias-driven linkage (`PublicKeyRaw` + `Verify-Message-Public`) can fail silently if names drift during edits.

### Study notes
- Treat this file as a **structured vector script** rather than readable code; parser grammar understanding is key.
- For future maintenance, validate edits with strict hex-length/format checks and case-boundary sanity checks before running EVP tests.
