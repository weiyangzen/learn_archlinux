## `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_768_encap.txt` (chunk 4/4)

### Purpose
This chunk is a dense set of **ML-KEM-768 encapsulation test vectors** for OpenSSL EVP/KEM tests.  
It focuses on edge-case public keys (`EncodedPublicKey`) and verifies deterministic outputs when `Entropy` is fixed.

### Important symbols / configuration
- `FIPSversion = >=3.5.0`: gates these vectors to newer FIPS-capable builds.
- `Kem = ML-KEM-768`: algorithm under test.
- `Entropy = ...`: deterministic randomness input for encapsulation.
- `EncodedPublicKey = ...`: test public key bytes (many pathological constructions).
- `Ciphertext = ...`: expected encapsulation ciphertext.
- `Output = ...`: expected shared secret.
- Comment labels define scenario classes:
  - `# Zero error`
  - `# Zero secret`
  - `# Rho leads to frequent rejection on matrix expansion`
  - `# Rho leads to matrix containing zeroes`
  - `# Rho leads to non invertable matrix`
  - `# Rho leads to a matrix with unusually large entries`

### Dependencies
- Relies on OpenSSL EVP test-data parser format (`key = value` blocks + comments).
- Consumed by the `30-test_evp_data` recipe/harness for KEM verification.
- Depends on ML-KEM-768 implementation behavior being deterministic under supplied entropy.

### Integration role
- Provides **regression coverage for difficult internal sampling/matrix-generation paths** in ML-KEM.
- Ensures encapsulation remains correct even when internal `rho`-derived structures are adversarial/pathological.
- Enforces expected ciphertext/shared-secret outputs for known vectors in FIPS-gated environments.

### Risks / maintenance concerns
- Very large hex vectors are hard to review and easy to corrupt with tiny edits.
- If parser or field-size validation changes, failures may be noisy and hard to diagnose.
- `FIPSversion` gating can hide regressions on older configurations (tests may skip).
- Labels imply specific internal conditions, but data file alone does not encode step-level diagnostics.

### Study notes
- All cases in this chunk are **success vectors** (expected `Ciphertext` and `Output` are provided), even for hostile `rho` scenarios.
- Repeated entropy with varying keys appears intentional to isolate public-key/pathology effects.
- Good follow-up: cross-check field sizes against ML-KEM-768 spec expectations and inspect harness-side interpretation of these scenario comments.
