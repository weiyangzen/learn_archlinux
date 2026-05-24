## `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_kem_512_decap.txt` (chunk-05b8defe8071-00002-of-00002)

- **Purpose**
  - This chunk is a large set of ML-KEM-512 **decapsulation known-answer test vectors** used by OpenSSL EVP data tests.
  - It validates that decapsulation from an encoded private key and input ciphertext yields an exact expected shared-secret output.

- **Observed structure / key fields**
  - Repeating stanza format:
    - `# Official test vector <n>, seed: "..."`
    - `FIPSversion = >=3.5.0`
    - `Kem = ML-KEM-512`
    - `EncodedPrivateKey = <very long hex>`
    - `Input = <hex>`
    - `Output = <32-byte hex>`
  - The chunk begins mid-hex (continuation from prior stanza), confirming this is a partial view boundary from chunking.
  - This segment contains many vectors (visible range includes vector IDs in the 50s through 90s, ending at 99).

- **Important configuration / symbols**
  - `FIPSversion = >=3.5.0` gates execution to environments with the required FIPS/provider support level.
  - `Kem = ML-KEM-512` pins the algorithm parameter set for all stanzas in this file.
  - `Output` length is consistently 32 bytes (shared secret size for these KATs).

- **Dependencies**
  - Depends on OpenSSL’s EVP test recipe parser (`key = value` KAT format used by `30-test_evp_data` tests).
  - Depends on ML-KEM decapsulation implementation and provider wiring (default/FIPS provider paths).
  - Depends on version-gating behavior honoring `FIPSversion`.

- **Integration role**
  - Acts as conformance/regression coverage for deterministic ML-KEM decapsulation behavior.
  - Helps catch breakage in key decoding, KEM dispatch, provider selection, or decapsulation math.
  - Provides broad vector diversity (many independent seeds/cases), improving confidence versus single-vector smoke tests.

- **Risks / maintenance concerns**
  - High risk of silent breakage from tiny data edits (hex typo, truncation, newline/wrapping changes).
  - Chunk/file is very large; merge conflicts and accidental partial edits are likely.
  - Version gating can reduce effective coverage if CI runtime/provider doesn’t satisfy `>=3.5.0`.
  - Because the chunk starts mid-entry, manual review/editing without full-file context is error-prone.

- **Study notes**
  - Treat this file as **authoritative static test data**, not generated runtime logic.
  - If debugging failures, first verify stanza integrity (hex length/evenness, field ordering, blank-line separation).
  - For compatibility audits, compare KEM label/version gating and output sizes across adjacent ML-KEM recipe files.
