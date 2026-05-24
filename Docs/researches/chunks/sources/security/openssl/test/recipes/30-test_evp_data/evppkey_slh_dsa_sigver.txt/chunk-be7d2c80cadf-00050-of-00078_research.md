### Chunk: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (partial)

**Purpose**
- This chunk is a large SLH-DSA signature verification vector set for OpenSSL EVP tests, focused on `SLH-DSA-SHA2-128s`.
- It primarily exercises **negative verification paths** (`Result = VERIFY_ERROR`) plus at least one **positive/valid signature** case.

**Important symbols / configuration**
- `FIPSversion = >=3.5.0`: gates these vectors to newer/FIPS-capable versions.
- `Verify-Message-Public = SLH-DSA-SHA2-128s:<key-id>`: selects algorithm + referenced public key alias.
- `PublicKeyRaw = <alias>:SLH-DSA-SHA2-128s:<hex>`: defines raw key material used by alias.
- `Input = <hex>` and `Output = <hex>`: large message/signature payload fields (EVP test format semantics).
- `Ctrl = hextest-entropy:<hex>`: deterministic control input for test harness behavior.
- `Ctrl = message-encoding:{0|1}` and `Ctrl = hexcontext-string:<hex>`: encoding/context controls for verify input processing.
- `Result = VERIFY_ERROR`: expected failure outcome (present on many modified/invalid cases).

**What this chunk specifically covers**
- Cases labeled:
  - `# modified message`
  - `# modified signature - SIGFORS`
  - `# modified signature - SIGHT`
  - `# invalid signature - too large`
  - `# invalid signature - too small`
  - `# valid signature and message - signature should verify successfully`
- Key aliases in this slice progress through `SLH_DSA_SHA2_128s_253` to at least `_260`.

**Dependencies / integration role**
- Integrated into OpenSSL’s EVP data-driven test recipe suite (`30-test_evp_data`).
- Consumed by EVP test infrastructure that parses stanza fields (`Verify-Message-Public`, `Ctrl`, `Result`, etc.) and checks verifier behavior against expected pass/fail.

**Risks / fragility**
- Extremely large inline hex blobs are error-prone (copy/truncation/line-wrap damage).
- Boundary tests (`too small`/`too large`) depend on exact byte lengths; a single nibble change can invalidate intent.
- Mixed encoding/context controls (`message-encoding`, `hexcontext-string`) can cause subtle false failures if parser/harness expectations drift.
- Because this is a chunked view, the first record starts mid-stream; local interpretation must avoid assuming full-case completeness.

**Study notes**
- This is a good map of SLH-DSA verification hardening: tampering classes (message, internal signature components, size bounds) are explicitly represented.
- The pattern suggests OpenSSL is validating both algorithm correctness and parser/format robustness under FIPS-version constraints.
