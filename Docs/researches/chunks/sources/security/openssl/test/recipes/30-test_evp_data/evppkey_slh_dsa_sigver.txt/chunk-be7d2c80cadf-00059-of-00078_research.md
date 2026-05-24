## Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (chunk-be7d2c80cadf-00059-of-00078)

**Purpose**
- This chunk is test-vector data for SLH-DSA signature verification (`SLH-DSA-SHAKE-192s`) in OpenSSL EVP data tests.
- It focuses on negative verification cases plus at least one positive control (“valid signature and message”).

**Important Symbols / Configuration**
- `FIPSversion = >=3.5.0`: gates these vectors to FIPS-capable builds/version range.
- `Verify-Message-Public = SLH-DSA-SHAKE-192s:<key-id>`: selects verify operation and links to a specific key alias.
- `PublicKeyRaw = <alias>:SLH-DSA-SHAKE-192s:<hex>`: raw public key material per case (`..._367` through `..._373` visible here).
- `Ctrl = message-encoding:1`: message input is hex-encoded binary.
- `Ctrl = hexcontext-string:<hex|empty>`: explicit context binding input (including an empty-context case).
- `Ctrl = hextest-entropy:<hex>`: deterministic entropy control for reproducible vector behavior.
- `Result = VERIFY_ERROR`: expected failure for malformed/tampered cases.
- Comments label mutation type: `modified signature - SIGFORS`, `modified signature - SIGHT`, `modified message`, `invalid signature - too small`.

**Dependencies**
- Parsed by OpenSSL `evp_test` recipe machinery (`30-test_evp_data` suite).
- Depends on SLH-DSA implementation/provider availability and FIPS gating logic.
- Depends on exact parser semantics for `Input`, `Output`, and `Ctrl` fields.

**Integration Role**
- Extends regression/assurance coverage for post-quantum signature verification behavior.
- Validates that tampering in different signature substructures (FORS/SIGHT), message changes, and length/pathology errors are rejected consistently.
- Serves as known-answer style conformance data rather than executable algorithm code.

**Risks / Fragility**
- Extremely large hex blobs are easy to corrupt via truncation, wrapping, or copy/paste edits.
- Negative tests assert broad `VERIFY_ERROR`; they may not detect unintended shifts in specific error-path classification.
- Chunk begins/ends mid-stream, so case boundaries and one positive-case expectation may rely on surrounding file context not shown here.

**Study Notes**
- Case pattern is highly regular: define key, set controls/context, run verify, assert success/failure.
- The mutation taxonomy (SIGFORS vs SIGHT vs message vs size) is useful for mapping coverage to internal SLH-DSA verification stages.
- If extending this file, preserve field ordering/style to avoid parser-level false failures.
