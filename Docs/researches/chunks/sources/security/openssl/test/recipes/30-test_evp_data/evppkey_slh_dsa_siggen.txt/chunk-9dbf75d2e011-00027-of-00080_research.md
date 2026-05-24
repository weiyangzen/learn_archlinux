## CHUNK: `evppkey_slh_dsa_siggen.txt` (partial, bytes `6815744-7077888`)

### Purpose
This chunk is a dense block of **EVP signature-generation test vectors** for **SLH-DSA** variants in OpenSSL test data.  
It defines fixed key/message/control inputs and expected `Output` signatures for deterministic verification.

### Important symbols/configuration
- `PrivateKeyRaw = <case-id>:<algorithm>:<hex>`
  - Case IDs like `SLH_DSA_SHA2_128s_160` … `_163`, then `SLH_DSA_SHA2_192s_176` … `_178`.
- `Sign-Message = <algorithm>:<case-id>`
  - Binds a test operation to a specific vector case.
- `Input = <hex>`
  - Message payload to sign (sizes vary from tiny like `1B` to very large).
- `Output = <hex>`
  - Expected signature bytes.
- `Ctrl = deterministic:1`
  - Enforces deterministic signing behavior for reproducible vectors.
- `Ctrl = message-encoding:1`
  - Enables a message-encoding mode expected by SLH-DSA implementation.
- `Ctrl = hexcontext-string:<hex>`
  - Supplies explicit context string in hex for domain/context separation.
- `FIPSversion = >=3.5.0` and one case `>=3.6.0`
  - Version-gates vectors by FIPS provider capabilities.
- `Extended-Test = 1`
  - Marks heavier/extended vector coverage.
- `Security-Category = 3`
  - Present for a 192s case, asserting security category metadata.

### Dependencies and integration role
- Consumed by OpenSSL’s EVP test parser in recipe `30-test_evp_data`.
- Depends on SLH-DSA EVP_PKEY/provider support (including FIPS behavior and version checks).
- Acts as regression coverage for:
  - deterministic output stability,
  - context-string handling,
  - algorithm/profile-specific signing paths.

### Risks
- Very large hex blobs are error-prone (copy/truncation/line-break issues).
- Deterministic expected outputs may break if provider semantics/options change.
- FIPS version guards can cause silent coverage gaps if version parsing/conditions drift.
- Context-string and message-encoding controls are easy to mis-handle across codepaths.

### Study notes
- This chunk is vector-heavy and mostly declarative; behavior understanding comes from mapping these fields to EVP test harness control parsing.
- Useful next read: EVP test parser/control handling and SLH-DSA provider sign implementation to confirm how `deterministic`, `message-encoding`, and `hexcontext-string` map to runtime parameters.
