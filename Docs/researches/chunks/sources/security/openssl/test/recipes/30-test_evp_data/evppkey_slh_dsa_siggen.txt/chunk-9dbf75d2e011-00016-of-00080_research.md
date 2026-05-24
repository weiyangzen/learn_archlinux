## CHUNK Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk-9dbf75d2e011-00016-of-00080)

### Purpose
This chunk is part of OpenSSL EVP test-vector data for **SLH-DSA signature generation** (`siggen`). It encodes deterministic sign-message test cases used by the EVP test harness to verify exact expected signatures.

### Key Symbols / Configuration Seen
- `Ctrl = deterministic:1`  
  Forces deterministic behavior so `Output` can be matched exactly.
- `Ctrl = message-encoding:0`  
  Indicates raw/binary message interpretation mode in this vector format.
- `PrivateKeyRaw = <case_id>:SLH-DSA-SHA2-192f:<hex>`  
  Per-case private key material for signing.
- `FIPSversion = >=3.5.0`  
  Gates these vectors to environments/providers meeting this FIPS version condition.
- `Sign-Message = SLH-DSA-SHA2-192f:<case_id>`  
  Binds operation + algorithm + key reference.
- `Extended-Test = 1`  
  Marks expanded/heavy test vectors.
- `Input = <hex>` / `Output = <hex>`  
  Message bytes and expected signature bytes.

### Structure in This Chunk
- Starts mid-stream with a long hex block (likely tail of a prior `Output` from earlier chunk content).
- Contains full consecutive cases for:
  - `SLH_DSA_SHA2_192f_124`
  - `SLH_DSA_SHA2_192f_125` (notably `Input = 0A`, very short message)
  - `SLH_DSA_SHA2_192f_126`
  - `SLH_DSA_SHA2_192f_127` (ends mid-case at chunk boundary)

### Dependencies / Integration Role
- Consumed by OpenSSL EVP data-driven tests in `test/recipes/30-test_evp_data`.
- Relies on EVP parser/token handlers understanding these directives.
- Relies on SLH-DSA implementation/provider availability and FIPS version gating.
- Acts as regression oracle for byte-exact siggen output under deterministic mode.

### Risks / Fragility
- Very large hex payloads are error-prone to edit (single-byte corruption breaks vectors).
- Chunk/file boundary truncation can hide case starts/ends, complicating manual review.
- Deterministic vectors validate reproducibility, but may underrepresent production randomized behavior if that differs by mode/provider.
- Version gating (`>=3.5.0`) can silently skip coverage on older environments.

### Study Notes
- Treat each block as: controls → key → gating → operation → input/output.
- For review/debug, index by case IDs (`..._124` etc.) and verify parser resolves references correctly.
- The tiny-message case (`Input = 0A`) is useful to test edge behavior independent of message size.
