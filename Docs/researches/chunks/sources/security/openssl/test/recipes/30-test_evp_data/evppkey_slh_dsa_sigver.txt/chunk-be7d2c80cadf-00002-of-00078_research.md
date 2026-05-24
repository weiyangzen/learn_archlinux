## `evppkey_slh_dsa_sigver.txt` (chunk `...00002-of-00078`)
### Purpose
This chunk is test-vector data for EVP public-key **signature verification** of **SLH-DSA-SHA2-128f**. It encodes many verification cases (valid and intentionally invalid) for OpenSSL’s data-driven EVP test harness.

### Important symbols / configuration seen
- `FIPSversion = >=3.5.0`: gates these vectors to FIPS-capable builds/version range.
- `Verify-Message-Public = SLH-DSA-SHA2-128f:<key-id>`: test operation + key alias to use.
- `PublicKeyRaw = <alias>:SLH-DSA-SHA2-128f:<hex>`: raw public key material definitions.
- `Input = <hex>` and `Output = <hex>`: very large message/signature payload fields used by the harness for verification inputs.
- `Ctrl = hextest-entropy:<hex>` / `Ctrl = message-encoding:1` / `Ctrl = hexcontext-string:<hex>`: per-case control metadata for deterministic/context-aware verification behavior.
- `Result = VERIFY_ERROR`: expected failure for negative tests.
- Inline comments indicate mutation class, e.g. `# modified signature - R`, `# modified signature - SIGHT`, `# invalid signature - too small`, and one `# valid signature and message...`.

### Dependencies and integration role
- Depends on EVP test parser/executor used by OpenSSL recipe tests in `test/recipes/30-test_evp_data`.
- Depends on SLH-DSA verification support in the loaded provider(s), and on FIPS gating behavior.
- Serves as regression coverage for strict signature validation, malformed-size rejection, and mutation detection.

### Risks / fragility
- Extremely large hex blobs make manual review difficult; copy/paste or truncation errors are easy.
- This chunk starts mid-stream (partial file), so one or more vectors are context-incomplete in isolation.
- Field-format strictness is high; minor syntax/ordering mistakes can silently alter test meaning.
- Negative-case intent relies on comments + `Result`; drift between mutation comment and actual payload is possible.

### Study notes
- Treat this as a declarative DSL: each block is a standalone verification case.
- For triage, first classify by comment (`modified R`, `SIGHT`, `too small`, `valid`) then check expected `Result`.
- Validate whether successful cases omit `Result` intentionally (implicit success) while failures explicitly use `VERIFY_ERROR`.
- If debugging failures, focus on:
  1. key alias linkage (`Verify-Message-Public` ↔ `PublicKeyRaw`)
  2. control fields (`Ctrl`) consistency
  3. payload size/structure assumptions in the verifier.
