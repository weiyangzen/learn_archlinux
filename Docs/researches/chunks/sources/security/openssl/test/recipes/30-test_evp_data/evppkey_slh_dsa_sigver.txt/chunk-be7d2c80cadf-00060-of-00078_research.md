## Chunk Notes: `evppkey_slh_dsa_sigver.txt` (chunk-be7d2c80cadf-00060-of-00078)

### Purpose
This chunk is part of OpenSSL’s EVP data-driven **SLH-DSA signature verification** vectors. It exercises both reject and accept paths for `SLH-DSA-SHAKE-192s` and begins `SLH-DSA-SHAKE-256s`.

### Important symbols / configuration seen
- `PublicKeyRaw = <alias>:<algorithm>:<hex>` defines a public key fixture.
- `Verify-Message-Public = <algorithm>:<key-alias>` selects verify operation + key.
- `Input = <hex>` and `Output = <hex>` are the test payload pair (message/signature tuple for verify context).
- `Ctrl = message-encoding:1` sets message handling mode.
- `Ctrl = hexcontext-string:<hex>` sets SLH-DSA context string.
- `Ctrl = hextest-entropy:<hex>` injects deterministic entropy/control material for test reproducibility.
- `FIPSversion = >=3.5.0` gates these cases to newer FIPS-capable builds.
- `Result = VERIFY_ERROR` marks expected verification failure.

### Integration role
- Feeds the generic EVP test harness (recipe `30-test_evp_data`) to validate provider-level SLH-DSA verification behavior.
- Covers malformed signatures (`too small`, `too large`, `modified signature - R`) and valid vectors.
- Acts as regression protection for parameter-bound checks and tamper detection.

### Risks / caveats
- Very large hex vectors are fragile to copy/edit corruption.
- Chunk begins/ends mid-stream, so the first/last cases are partial in this view.
- Positive cases often rely on implicit “success” expectations (no explicit `Result`), which can be less obvious during manual review.
- FIPS gating can hide failures on older/non-FIPS runs, reducing effective coverage unless matrixed.

### Study notes
- Pattern is highly regular; scripting checks for field completeness and length sanity would help maintenance.
- Case IDs around `SLH_DSA_SHAKE_192s_374...378` show deliberate negative-boundary/mutation testing before/around valid vectors.
