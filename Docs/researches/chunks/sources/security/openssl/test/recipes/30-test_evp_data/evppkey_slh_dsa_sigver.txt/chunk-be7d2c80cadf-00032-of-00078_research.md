### CHUNK: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (partial)

**Purpose**
- This chunk is negative-test data for SLH-DSA signature verification in OpenSSL EVP test recipes.
- It encodes cases expected to fail (`Result = VERIFY_ERROR`), including:
  - `# modified signature - SIGHT`
  - `# invalid signature - too small`

**Important Symbols / Configuration**
- `FIPSversion = >=3.5.0`: gates these vectors to FIPS-capable builds/version range.
- `Verify-Message-Public = SLH-DSA-SHA2-256f:<key-id>`: declares verify operation and key alias.
- `PublicKeyRaw = <key-id>:SLH-DSA-SHA2-256f:<hex>`: binds alias to raw public key bytes.
- `Input = <hex>` and `Output = <hex>`: test payload fields used by the EVP data harness.
- `Ctrl = hextest-entropy:<hex>` and `Ctrl = message-encoding:0`: deterministic control metadata for test parsing/encoding behavior.
- `Result = VERIFY_ERROR`: expected outcome for each malformed/tampered signature scenario.

**Dependencies**
- Depends on OpenSSL’s EVP data-driven test parser/executor (`recipes/30-test_evp_data` flow).
- Depends on SLH-DSA algorithm support and provider wiring (notably FIPS-gated here).

**Integration Role**
- Acts as regression protection for signature-verification failure paths.
- Confirms verifier rejects altered/undersized signatures for `SLH-DSA-SHA2-256f` rather than accepting or misclassifying them.

**Risks / Fragility**
- Very large hex blobs are error-prone (copy/paste truncation, nibble corruption, line-wrap issues).
- Since this is a chunked partial view, record boundaries are easy to misread when editing.
- Version gating (`>=3.5.0`) can hide failures in environments not meeting the gate.

**Study Notes**
- Treat each block as a structured record: comment → gating/key binding → input/output → expected result.
- When debugging failures, first validate alias/key consistency (`PublicKeyRaw` key-id vs `Verify-Message-Public` key-id).
- For “too small” cases, distinguish parser-size rejection vs cryptographic verify rejection, since both can surface as verify errors in data-driven tests.
