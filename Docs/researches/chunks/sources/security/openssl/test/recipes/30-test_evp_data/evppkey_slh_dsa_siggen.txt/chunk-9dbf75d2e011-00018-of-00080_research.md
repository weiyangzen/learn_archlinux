## Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (partial)

### Purpose
This chunk is test-vector data for EVP_PKEY SLH-DSA signature generation, specifically `SLH-DSA-SHA2-256f`.  
It defines deterministic sign inputs and expected outputs for numbered key/vector variants (`..._130`, `..._131`, `..._132`).

### Important Symbols / Configuration Seen
- `Ctrl = deterministic:1`
- `Ctrl = message-encoding:0`
- `PrivateKeyRaw = <test-id>:SLH-DSA-SHA2-256f:<hex>`
- `FIPSversion = >=3.5.0`
- `Sign-Message = SLH-DSA-SHA2-256f:<test-id>`
- `Extended-Test = 1`
- `Input = <hex message>`
- `Output = <expected signature hex>`

Observed pattern: each block binds one raw private key + one message to one expected signature.

### Dependencies / Integration Role
- Consumed by OpenSSL’s EVP data-driven test harness under `30-test_evp_data`.
- Depends on:
  - SLH-DSA algorithm support in EVP/provider path.
  - Control handling for deterministic mode and message-encoding toggle.
  - FIPS capability/version gate (`>= 3.5.0`) for these vectors.
- Integration role: regression oracle ensuring byte-for-byte stable signature generation for these known vectors.

### Risks / Maintenance Concerns
- Very large hex vectors are error-prone (copy/edit corruption, truncation, accidental whitespace/newline issues).
- Strict deterministic expected outputs can fail if implementation details or encoding behavior change.
- FIPS version gating can mask failures on older/non-FIPS paths.
- Chunk is partial; boundary context may be needed to confirm block completeness around edges.

### Study Notes
- This excerpt includes at least three sequential cases (`_130`, `_131`, `_132`).
- Case `_132` includes very short `Input = 1F`, suggesting an edge-case message-length check alongside very large expected signature output.
- The data density implies this file is primarily a vector corpus rather than executable logic.
