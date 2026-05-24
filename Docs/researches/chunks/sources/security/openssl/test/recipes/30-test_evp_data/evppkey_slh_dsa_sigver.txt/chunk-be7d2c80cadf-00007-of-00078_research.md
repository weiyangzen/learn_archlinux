### CHUNK Notes: [evppkey_slh_dsa_sigver.txt](/home/sansha/Github/learn_archlinux/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt) (bytes `1572864-1835008`)

**Purpose in this chunk**
- This segment is a dense set of SLH-DSA signature-verification test vectors for OpenSSL EVP test recipes, focused on **negative verification** (`Result = VERIFY_ERROR`).
- It includes multiple malformed/invalid signature scenarios (explicit comments include `# invalid signature - too small` and `# modified signature - R`).

**Important symbols / configuration seen**
- `PublicKeyRaw = <id>:<alg>:<hex>` defines named public keys and raw key material.
- `Verify-Message-Public = <alg>:<key-id>` binds algorithm + key for each verify case.
- `Input` is message bytes (hex); `Output` is signature bytes (hex).
- `Ctrl = hextest-entropy:<hex>`, `Ctrl = message-encoding:1`, `Ctrl = hexcontext-string:<hex>` configure deterministic test context / parser behavior.
- `FIPSversion = >=3.5.0` gates these cases to FIPS-capable versions/providers.

**Dependencies / integration role**
- Depends on OpenSSL’s EVP test-file parser and SLH-DSA verify implementation.
- Depends on provider/FIPS runtime behavior for version-gated execution.
- Acts as regression coverage to ensure invalid SLH-DSA signatures are rejected consistently, including structural and modified-component failures.

**Risks / fragility**
- Very high literal-volume hex data is easy to corrupt during edits (single-nibble mistakes can silently change case meaning).
- Because expected outcome is mostly generic `VERIFY_ERROR`, diagnostics may be coarse (harder to pinpoint *why* failure happened without deeper logs).
- FIPS gating can cause environment-dependent skips, masking failures if CI matrix is incomplete.
- As this is a partial chunk, record boundaries must be handled carefully when extracting/editing.

**Study notes**
- Treat each stanza as a mini test case with strict field ordering.
- Pay attention to comment labels (`too small`, `modified signature - R`) since they encode mutation intent not captured by `VERIFY_ERROR`.
- For maintenance, prefer scripted vector validation/checksums before committing large bulk updates.
