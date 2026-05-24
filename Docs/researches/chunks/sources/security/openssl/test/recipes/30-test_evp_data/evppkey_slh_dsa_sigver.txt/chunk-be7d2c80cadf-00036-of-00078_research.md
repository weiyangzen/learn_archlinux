## `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (chunk `be7d2c80cadf-00036-of-00078`)

**Purpose**
- This chunk is test-vector data for SLH-DSA signature verification negative-path testing in OpenSSL EVP tests.
- It encodes cases expected to fail (`Result = VERIFY_ERROR`) rather than pass.

**Important symbols / configuration seen**
- `FIPSversion = >=3.5.0`: gates these vectors to FIPS-capable versions.
- `Verify-Message-Public = SLH-DSA-SHA2-256f:<key-id>`: selects algorithm and referenced public key.
- `PublicKeyRaw = <id>:SLH-DSA-SHA2-256f:<hex>`: defines raw public keys (`..._207`, `..._208`).
- `Ctrl = hextest-entropy:<hex>` and `Ctrl = message-encoding:0`: per-test controls for deterministic parsing/encoding behavior.
- Massive hex fields in `Input`/`Output` and unlabeled leading hex (chunk starts mid-record), consistent with large signature/message payloads.
- Explicit negative cases in comments:
  - `# modified signature - SIGFORS`
  - `# invalid signature - too large`

**Dependencies**
- OpenSSL EVP test harness/parser (the `evp_test` recipe format and control directives).
- SLH-DSA implementation/provider availability for `SLH-DSA-SHA2-256f`.
- FIPS gating behavior for version checks.

**Integration role**
- Feeds `30-test_evp_data` recipe execution for regression/security checks.
- Verifies verifier rejects malformed/modified signatures for SLH-DSA, including structure-specific corruption and size-invalid inputs.

**Risks / fragility**
- Very large opaque hex blobs are hard to audit manually and easy to corrupt with whitespace or truncation edits.
- Chunk boundary starts/ends mid-vector, so local review can miss stanza integrity.
- If parser semantics or algorithm naming change, vectors may fail for non-cryptographic reasons.
- FIPS gating may cause partial coverage in non-matching environments.

**Study notes**
- Treat records as stanza-based key/value blocks plus comments; validate full-record boundaries in adjacent chunks.
- Correlate `Ctrl` keys and `Verify-Message-Public` handling with EVP test parser implementation when debugging failures.
- For maintenance, prefer regenerating vectors via known tooling over hand-editing long hex fields.
