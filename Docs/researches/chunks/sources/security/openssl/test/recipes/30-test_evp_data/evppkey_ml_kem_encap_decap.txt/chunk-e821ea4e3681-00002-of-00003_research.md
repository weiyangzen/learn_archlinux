## Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_encap_decap.txt` (chunk 2/3)

### Purpose (from this chunk)
This chunk is a **KAT-heavy EVP test vector block** for ML-KEM encapsulation/decapsulation in OpenSSL tests, gated for `FIPSversion >=3.5.0`.  
It appears to validate deterministic behavior across parameter sets (`ML-KEM-1024`, later `ML-KEM-512`, `ML-KEM-768`).

### Important symbols / data fields
- `tcId`: test case identifier.
- `FIPSversion`: version gate (here consistently `>=3.5.0`).
- `Kem`: algorithm variant (`ML-KEM-512/768/1024`).
- Encapsulation-style records:
  - `Entropy`
  - `EncodedPublicKey`
  - `Ciphertext`
  - `Output` (shared secret result)
- Decapsulation-style records:
  - `EncodedPrivateKey`
  - `Input` (ciphertext)
  - `Output` (derived shared secret)
- Scenario labels visible in this chunk:
  - `# valid decapsulation`
  - `# modified ciphertext`

### Dependencies
- OpenSSL EVP test recipe parser and runner (`evp_test`-style key/value record processing).
- ML-KEM implementation in providers/FIPS module (for KEM op correctness).
- FIPS capability/version gating logic.

### Integration role
This file chunk functions as a **regression corpus**: fixed vectors ensure byte-for-byte stability for KEM outputs across provider/FIPS paths.  
The `modified ciphertext` cases likely test failure-path behavior (e.g., deterministic fallback/shared-secret handling) rather than parse or hard failure.

### Risks / maintenance concerns
- Very large hex payloads are error-prone (silent copy/paste corruption risk).
- Hard to audit manually; semantic intent is mostly implicit in field names.
- Parser strictness means minor formatting drift can break many cases.
- If algorithm/domain-separation details change, many vectors invalidate at once.

### Study notes
- Treat this as **data-driven conformance**, not algorithm explanation.
- For deeper understanding, correlate with:
  - the EVP test recipe that consumes this file,
  - ML-KEM provider implementation,
  - decapsulation failure-handling rules in FIPS/OpenSSL KEM logic.
- In this chunk, the transition from 1024-only vectors to 512/768 decapsulation blocks is a key structural marker.
