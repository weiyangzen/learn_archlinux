### Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (chunk-be7d2c80cadf-00008-of-00078)

- **Purpose**
  - This chunk is a **negative verification-vector block** for SLH-DSA (`SLH-DSA-SHA2-256f`) in EVP data tests.
  - It defines cases expected to fail (`Result = VERIFY_ERROR`) such as:
    - `# invalid signature - too large`
    - `# modified signature - SIGHT`
    - `# modified message`

- **Important symbols / configuration seen**
  - `FIPSversion = >=3.5.0`: gates these vectors to FIPS-capable runs at/after that version.
  - `Verify-Message-Public = SLH-DSA-SHA2-256f:<key-id>`: selects verify operation + key alias.
  - `PublicKeyRaw = <alias>:SLH-DSA-SHA2-256f:<hex>`: inline public-key registry entries (`..._58`, `..._59`, `..._60`).
  - `Input = <hex>` and `Output = <hex>`: message/signature payload fields used by the verify recipe.
  - `Ctrl = ...` controls:
    - `hextest-entropy:<hex>`
    - `message-encoding:1`
    - `hexcontext-string:<hex>`
  - `Result = VERIFY_ERROR` is the expected assertion per case.

- **Dependencies**
  - Depends on EVP test recipe parsing in OpenSSL test infrastructure (`30-test_evp_data`).
  - Depends on provider-side SLH-DSA verify support for `SLH-DSA-SHA2-256f`.
  - Depends on FIPS-provider/version gating logic honoring `FIPSversion`.

- **Integration role**
  - Acts as robustness/regression coverage for rejection paths in post-quantum signature verification.
  - Confirms verifier correctly rejects malformed/tampered artifacts, not just valid signatures.

- **Risks / pitfalls**
  - Extremely large hex blobs increase risk of truncation, copy/edit mistakes, or accidental line corruption.
  - Chunk begins mid-stream (partial record context), so record-boundary mistakes are easy during manual edits.
  - Control fields (`Ctrl`) must stay paired with the intended case; misassociation can produce misleading failures.

- **Study notes**
  - Treat this file as structured test DSL: comments label intent, then key/value directives define one vector.
  - For debugging failures, first verify field pairing order: `PublicKeyRaw` alias ↔ `Verify-Message-Public` ↔ `Input/Output` ↔ `Result`.
  - In this chunk, all visible fully formed cases are negative tests; no positive `VERIFY_PASS` vectors are shown.
