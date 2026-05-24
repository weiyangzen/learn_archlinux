## CHUNK Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (partial)

**Purpose**
- This chunk is test-vector data for EVP PKEY SLH-DSA signature verification (`sigver`), not implementation code.
- The visible cases are negative-path checks expecting verification failure (`Result = VERIFY_ERROR`) for `SLH-DSA-SHAKE-192f`.

**Important symbols / configuration in this chunk**
- `FIPSversion = >=3.5.0` gates these vectors to OpenSSL versions where SLH-DSA support exists.
- `Verify-Message-Public = SLH-DSA-SHAKE-192f:<key-id>` binds algorithm + named public key record.
- `PublicKeyRaw = <key-id>:SLH-DSA-SHAKE-192f:<hex>` defines raw public keys used by each case.
- `Input = <hex>` and `Output = <hex>` carry large message/signature blobs for verification tests.
- `Ctrl = hextest-entropy:<hex>`, `Ctrl = message-encoding:1`, `Ctrl = hexcontext-string:<hex>` are harness controls affecting test interpretation.
- Comments mark mutation class, e.g.:
  - `# invalid signature - too small`
  - `# modified message`
  - `# modified signature - SIGHT`

**Dependencies**
- Parsed by OpenSSL EVP data-test harness in `test/recipes/30-test_evp_data`.
- Depends on SLH-DSA provider support and EVP verify-message path for `SLH-DSA-SHAKE-192f`.
- Depends on parser semantics for `Ctrl` fields and algorithm/key labels.

**Integration role**
- Supplies regression coverage for malformed/tampered SLH-DSA verify inputs in FIPS-gated runs.
- Confirms verifier rejects:
  - structurally invalid signatures,
  - message/signature tampering,
  - context/encoding-linked mismatches.

**Risks / fragility**
- Extremely large inline hex blobs are hard to review manually and easy to corrupt with minor edits.
- Label coupling is strict (`<key-id>` reuse across `PublicKeyRaw` and `Verify-Message-Public`); mismatch can invalidate cases.
- `Ctrl` fields are non-obvious; accidental removal/reordering can change semantics without obvious diff intent.
- This chunk starts/ends mid-stream, so a full-case boundary check against adjacent chunks is needed before editing.

**Study notes**
- Treat this as declarative test corpus; verify behavior through harness execution rather than visual inspection.
- For maintenance, focus on record structure consistency (labels, key IDs, result expectation, controls) more than hex content itself.
- Given repeated `VERIFY_ERROR` outcomes, this segment is primarily negative verification conformance coverage.
