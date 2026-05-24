## CHUNK: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (bytes 0–262144)

### Purpose
This chunk is data-driven negative test material for OpenSSL EVP PKEY verification of **SLH-DSA-SHA2-128f** (FIPS 205 style vectors), sourced from NIST ACVP projection data (`version 53`).  
It validates that malformed or tampered signatures/messages are rejected (`Result = VERIFY_ERROR`).

### Important symbols / configuration
- `PublicKeyRaw = <alias>:SLH-DSA-SHA2-128f:<hex>` defines named public keys reused by later cases.
- `FIPSversion = >=3.5.0` gates all shown cases to FIPS-capable builds/new enough OpenSSL.
- `Verify-Message-Public = SLH-DSA-SHA2-128f:<alias>` selects algorithm + key for verify op.
- `Input` / `Output` are very large hex blobs from ACVP vectors.
- `Ctrl` directives seen here:
  - `hextest-entropy:<hex>`
  - `message-encoding:1`
  - `hexcontext-string:<hex>`
- `Result = VERIFY_ERROR` is expected for each shown malformed case.
- Comments label mutation classes, including:
  - `invalid signature - too small`
  - `modified message`
  - `invalid signature - too large`
  - `modified signature - SIGFORS`
  - `modified signature - SIGHT` (starts near chunk end)

### Dependencies
- OpenSSL EVP test recipe/parser infrastructure that consumes this key/value format.
- SLH-DSA implementation/provider support for `SLH-DSA-SHA2-128f`.
- FIPS gating logic (version conditional execution).

### Integration role
This file is part of `30-test_evp_data` regression coverage: it checks verify-path robustness against boundary-size and field-level tampering across large ACVP-derived vectors, ensuring failures are deterministic and standards-aligned.

### Risks / fragility
- Extremely large hex payloads are easy to corrupt via wrapping/whitespace/edit mistakes.
- Any parser behavior change for `Ctrl` fields or key names can silently break case semantics.
- Version gating (`>=3.5.0`) can cause perceived coverage gaps on older CI/runtime targets.
- This chunk ends mid-record (`SLH_DSA_SHA2_128f_7` case), so full case completeness cannot be verified from this slice alone.

### Study notes
- Treat this as **structured test vectors**, not algorithm logic.
- Focus review on field semantics and expected failure mode mapping, not hex contents.
- Cross-check with neighboring chunks for full case boundaries and whether any positive-verify cases exist later in file.
