### CHUNK Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (partial)

**Purpose**
- This chunk is a negative-test vector block for SLH-DSA signature verification (`SLH-DSA-SHAKE-128f`) in EVP recipe format.
- The visible cases are intentionally invalid and expect `Result = VERIFY_ERROR`.

**Important symbols / configuration**
- `FIPSversion = >=3.5.0`: gates these vectors to newer FIPS-capable runs.
- `PublicKeyRaw = <id>:SLH-DSA-SHAKE-128f:<hex>`: defines raw public keys by alias.
- `Verify-Message-Public = SLH-DSA-SHAKE-128f:<alias>`: selects verify operation + key.
- `Input = <hex>` and `Output = <hex>`: message/signature payload fields used by the test harness.
- `Ctrl = hextest-entropy:<hex>` and `Ctrl = message-encoding:0`: per-test controls (deterministic entropy/input encoding mode).
- Inline comments classify failure mode:
  - `# modified message`
  - `# modified signature - R`
  - `# invalid signature - too large`
  - `# modified signature - SIGFORS`

**Dependencies**
- OpenSSL EVP test recipe parser/executor (`30-test_evp_data` flow).
- SLH-DSA implementation/provider path (including FIPS behavior).
- Support for control directives like `hextest-entropy` and `message-encoding`.

**Integration role**
- Ensures verification rejects malformed/tampered inputs for SLH-DSA-SHAKE-128f.
- Acts as regression coverage for strict signature-format checks and mutation resistance.

**Risks**
- Extremely large hex blobs are hard to review and easy to corrupt during edits.
- Version gating can silently skip coverage on older test environments.
- Opaque vectors make root-cause debugging harder when one case starts failing unexpectedly.

**Study notes**
- Treat each `PublicKeyRaw` + `Verify-Message-Public` block as one isolated test case.
- The repeated expected `VERIFY_ERROR` indicates this segment is focused on reject-path correctness, not success-path verification.
