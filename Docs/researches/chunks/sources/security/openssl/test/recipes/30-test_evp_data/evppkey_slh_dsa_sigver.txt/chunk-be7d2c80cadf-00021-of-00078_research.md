## File: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (chunk `00021/00078`)

### Purpose
This chunk is a **data-driven EVP verification test block** for `SLH-DSA-SHAKE-256f`, focused on **negative verification cases** (expected failure).

### Important symbols / configuration
- `FIPSversion = >=3.5.0`: gates these vectors to FIPS-capable builds at/after 3.5.0.
- `Verify-Message-Public = SLH-DSA-SHAKE-256f:<key-id>`: invokes message verification using a referenced public key.
- `PublicKeyRaw = <key-id>:SLH-DSA-SHAKE-256f:<hex>`: declares raw public keys used by the verify steps.
- `Input` / `Output`: very large hex blobs used as test payload/signature material in verify operations.
- `Ctrl = hextest-entropy:...`, `Ctrl = message-encoding:1`, `Ctrl = hexcontext-string:...`: per-case controls affecting how inputs are interpreted.
- `Result = VERIFY_ERROR`: expected outcome for these cases.
- Case labels in comments:
  - `# modified signature - SIGHT`
  - `# invalid signature - too large`

### Dependencies
- OpenSSL EVP test harness parser/executor (`evp_test`-style recipe processing).
- SLH-DSA implementation in provider layer (likely FIPS/provider-backed path for this gate).
- Correct handling of raw key import and context-string/message-encoding controls.

### Integration role
This chunk acts as regression coverage for **signature rejection behavior**:
- rejects altered signatures,
- rejects structurally invalid/oversized signatures,
- validates behavior under explicit context-string and encoding controls.

### Risks / fragility
- Extremely large inline hex data is hard to review and easy to corrupt with minor edits.
- Formatting sensitivity (line breaks/field boundaries) can silently break parsing.
- Version gating (`>=3.5.0`) can hide failures in other build matrices.
- Large vectors may increase test runtime and failure triage cost.

### Study notes
- Confirm exact semantics of `Input` vs `Output` in `Verify-Message-Public` records in this recipe format.
- Trace how `hextest-entropy` is consumed for verify-only negative vectors.
- Map suffixes like `_144`, `_145` to vector IDs for easier debugging automation.

