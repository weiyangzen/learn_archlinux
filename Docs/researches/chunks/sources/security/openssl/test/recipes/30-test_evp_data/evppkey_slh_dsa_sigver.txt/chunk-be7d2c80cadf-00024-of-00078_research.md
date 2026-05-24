### Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (partial)

**Purpose**
- This chunk is negative verification test data for SLH-DSA (`SLH-DSA-SHAKE-256f`) in OpenSSL EVP test recipes.
- It encodes cases expected to fail signature verification (`Result = VERIFY_ERROR`).

**Important Symbols / Configuration**
- `FIPSversion = >=3.5.0`: gates these vectors to newer FIPS-capable builds.
- `Verify-Message-Public = SLH-DSA-SHAKE-256f:<key-id>`: selects algorithm and referenced public key entry.
- `PublicKeyRaw = <id>:SLH-DSA-SHAKE-256f:<hex>`: inline raw public keys for test linkage.
- `Input`, `Output`: hex payloads used by the EVP test harness for verify operations.
- `Ctrl = hextest-entropy`, `Ctrl = message-encoding:1`, `Ctrl = hexcontext-string`: per-case controls affecting deterministic/context-aware parsing and operation setup.
- Case comments indicate fault class, e.g. `# invalid signature - too small`, `# modified signature - SIGHT`, `# modified signature - R`.

**Dependencies**
- OpenSSL EVP test harness parser (recipe-format consumer).
- SLH-DSA implementation and provider wiring (default/FIPS provider paths).
- FIPS feature/version behavior (because of the explicit version gate).

**Integration Role**
- Acts as regression coverage for reject-path correctness: malformed/truncated/modified signatures must not verify.
- Helps ensure algorithm-specific checks (including structural fields like “R” or “SIGHT” mutations) are enforced under EVP verify flows.

**Risks / Maintenance Concerns**
- Very large hex vectors are hard to review and easy to corrupt by formatting/line edits.
- Semantics are implicit in data; a small accidental hex change can invalidate intent without obvious diff meaning.
- Version gating can silently skip coverage on older test environments.

**Study Notes**
- This chunk is data-heavy and appears to be in the middle of a long vector block; interpretation should be paired with neighboring chunks for full case boundaries.
- For deeper tracing, correlate these recipe entries with the EVP test parser and SLH-DSA verify path to map each mutation label to the exact rejection check.
