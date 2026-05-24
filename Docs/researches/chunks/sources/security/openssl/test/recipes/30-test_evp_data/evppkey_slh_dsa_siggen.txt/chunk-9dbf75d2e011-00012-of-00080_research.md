### CHUNK Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (partial)

**Purpose**
- This chunk is part of OpenSSL’s data-driven EVP_PKEY signature-generation tests for **SLH-DSA-SHAKE-256f**.
- It defines very large deterministic sign test vectors (`Input` -> expected `Output`) tied to raw private keys.

**Important symbols / config seen**
- `PrivateKeyRaw = SLH_DSA_SHAKE_256f_98:SLH-DSA-SHAKE-256f:<hex>`
- `PrivateKeyRaw = SLH_DSA_SHAKE_256f_99:SLH-DSA-SHAKE-256f:<hex>`
- `FIPSversion = >=3.5.0`
- `Sign-Message = SLH-DSA-SHAKE-256f:<key-id>`
- `Extended-Test = 1`
- `Ctrl = deterministic:1`
- `Ctrl = message-encoding:1`
- `Ctrl = hexcontext-string:<hex>`
- `Input = <very large hex message>`
- `Output = <very large expected signature>`

**Dependencies**
- OpenSSL EVP test framework (`evp_test`) parsing this recipe format.
- Provider/algorithm support for `SLH-DSA-SHAKE-256f`.
- FIPS-capable build/version where SLH-DSA tests are enabled (`>=3.5.0` gate in data).

**Integration role**
- Feeds known-answer vectors into recipe `30-test_evp_data`, validating that EVP signing for SLH-DSA produces exact signatures under deterministic mode and given message/context controls.
- Acts as regression coverage for provider behavior and encoding/context handling.

**Risks / fragility**
- Extremely long hex lines are hard to review and easy to corrupt with whitespace/wrapping edits.
- Deterministic expectations are strict; any provider behavioral drift breaks vectors.
- Version gate can hide failures on older environments (tests skipped rather than failed).
- Chunk starts/ends mid-file; partial view can obscure nearby metadata or grouping assumptions.

**Study notes**
- Record pattern in this chunk is: key declaration -> version gate -> sign command -> controls -> input/output KAT.
- `hexcontext-string` + `message-encoding:1` likely targets domain/context-bound signing behavior.
- The very large `Input`/`Output` sizes suggest stress coverage in addition to correctness.
