## CHUNK Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (chunk 78/78)

**Purpose**
- This chunk is a large **test-vector data block** for EVP public-key signature verification tests.
- It focuses on **SLH-DSA SHAKE-256s** verification **negative cases** where verification is expected to fail (`Result = VERIFY_ERROR`).

**Important symbols / configuration in this chunk**
- `FIPSversion = >=3.5.0`: version gate for these vectors/cases.
- `Verify-Message-Public = SLH-DSA-SHAKE-256s:...`: selects algorithm + key label for verify operation.
- `PublicKeyRaw = <label>:SLH-DSA-SHAKE-256s:<hex>`: raw public key material tied to the test label.
- `Input = <very large hex>`: message/input payload used for verify.
- `Output = <very large hex>`: signature bytes used in verification.
- `Ctrl = hextest-entropy:<hex>` and `Ctrl = message-encoding:0`: control directives for deterministic parsing/execution context.
- Comment markers identify mutation targets:
  - `# modified signature - SIGHT`
  - `# modified signature - SIGFORS`
- Each mutated-signature case ends with `Result = VERIFY_ERROR`.

**Dependencies / integration role**
- This file is declarative test data consumed by OpenSSL’s EVP data-driven test recipe flow (`30-test_evp_data`).
- Integration depends on strict parser contracts for field names and hex formatting; this is not standalone logic.

**Risks / maintenance concerns**
- Extremely large hex blobs are fragile: one-character corruption can silently invalidate intent.
- Readability is low; review/debug of failures is expensive.
- Tight coupling to exact algorithm identifiers and label wiring (`SLH_DSA_SHAKE_256s_503`, `_504`) can break if naming conventions change.
- `FIPSversion` gating can mask behavior differences across build/version matrices.

**Study notes**
- This tail chunk is dominated by **tampered-signature regression vectors** for SLH-DSA.
- The explicit mutation comments (`SIGHT`, `SIGFORS`) indicate targeted corruption of internal signature components, with expected hard-fail verification behavior.
- If investigating failures, first verify field alignment/order and hex integrity before assuming crypto implementation defects.
