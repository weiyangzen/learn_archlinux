### Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (chunk-be7d2c80cadf-00047-of-00078)

**Purpose**
- This chunk is part of an EVP data-driven signature-verification test vector file for `SLH-DSA-SHAKE-256f`.
- It focuses on **negative verification cases** (`Result = VERIFY_ERROR`) using deliberately modified signatures (comments: `# modified signature - SIGHT`, `# modified signature - R`).

**Important symbols / configuration seen in this chunk**
- `PublicKeyRaw = <alias>:SLH-DSA-SHAKE-256f:<hex...>`
  - Defines named raw public keys (e.g., `SLH_DSA_SHAKE_256f_245`, `_246`, `_247`).
- `FIPSversion = >=3.5.0`
  - Gates these vectors to FIPS-capable builds/version scope.
- `Verify-Message-Public = SLH-DSA-SHAKE-256f:<alias>`
  - Declares verify operation and key reference.
- `Input = <hex...>` / `Output = <hex...>`
  - Payload fields used by the EVP vector parser for verify test material.
- `Ctrl = hextest-entropy:<hex...>` and `Ctrl = message-encoding:0`
  - Per-test controls; `message-encoding:0` indicates raw/explicit message encoding mode.
- `Result = VERIFY_ERROR`
  - Expected outcome for tampered-signature vectors.

**Dependencies**
- Depends on OpenSSL EVP test-vector parsing infrastructure used by recipe `30-test_evp_data`.
- Depends on SLH-DSA algorithm support (`SLH-DSA-SHAKE-256f`) and matching provider/FIPS availability.
- Depends on strict parser handling of very large hexadecimal blobs.

**Integration role**
- Acts as regression coverage to ensure verification fails for malformed/modified SLH-DSA signatures.
- Serves as conformance guardrail for provider behavior in FIPS-scoped runs (version-gated vectors).

**Risks / maintenance concerns**
- Extremely large inline hex makes manual review/error detection hard (copy/paste and truncation risks).
- Field semantics (`Input` vs `Output`) are format-specific and easy to mis-edit without parser knowledge.
- Version/FIPS gating can silently skip vectors if environment doesn’t match, reducing effective coverage.
- Mid-file chunking means local context (adjacent pass/fail pattern) is not fully visible here.

**Study notes**
- Treat this as declarative test data, not executable logic.
- To fully interpret semantics, cross-check EVP test format rules used by this recipe (especially verify field mapping).
- Compare with nearby non-modified vectors to confirm which bytes were intentionally altered (`SIGHT`, `R`) and expected failure class.
