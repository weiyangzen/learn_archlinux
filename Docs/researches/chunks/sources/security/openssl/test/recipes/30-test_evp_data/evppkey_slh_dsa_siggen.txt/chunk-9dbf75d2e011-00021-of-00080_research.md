### Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk-00021)

**Purpose**
- This chunk is a dense set of EVP test vectors for **SLH-DSA signature generation** using SHAKE parameter sets.
- It encodes known-answer tests (fixed private key + input message + expected output signature) for regression/FIPS validation.

**Important Symbols / Configuration**
- `Ctrl = deterministic:1`  
  Forces deterministic signing behavior for reproducible vectors.
- `Ctrl = message-encoding:0`  
  Explicitly sets message handling mode used by the signer.
- `PrivateKeyRaw = <test-id>:<algorithm>:<hex>`  
  Raw key material per vector instance (e.g., `SLH_DSA_SHAKE_128f_139`).
- `FIPSversion = >=3.5.0`  
  Gates these vectors to FIPS-capable builds at/after 3.5.0.
- `Sign-Message = <algorithm>:<key-id>`  
  Binds operation to a specific algorithm/key entry.
- `Extended-Test = 1`  
  Marks vectors as extended/long-form tests.
- `Input = <hex>` / `Output = <hex>`  
  Message and expected signature bytes.

**Algorithms Seen in This Chunk**
- `SLH-DSA-SHAKE-128f` (multiple sequential cases, IDs around `_139` to `_142`)
- `SLH-DSA-SHAKE-192f` (cases beginning around `_143`, `_144`)

**Dependencies / Harness Assumptions**
- Depends on OpenSSL EVP test-data parser conventions (`key = value`, hex blobs).
- Consumed by the EVP data recipe test flow (`30-test_evp_data`) rather than standalone code.
- Requires SLH-DSA implementation availability plus matching control options in provider/FIPS paths.

**Integration Role**
- Serves as authoritative test corpus to verify:
  - deterministic SLH-DSA signature generation
  - algorithm/parameter-set routing (`128f`, `192f`)
  - compatibility of output bytes against fixed vectors
  - FIPS-version-conditional behavior

**Risks / Maintenance Concerns**
- Extremely large inline hex blocks are fragile: one-character corruption invalidates vectors.
- Chunk begins/ends inside long data regions; boundary context can hide whether a case is complete.
- Manual edits are high-risk due to strict parser formatting and massive literal payloads.
- FIPS gate (`>=3.5.0`) can silently skip vectors in older environments, masking failures.

**Study Notes**
- Verify vector completeness across chunk boundaries (especially around `Output` tails/next `Ctrl` headers).
- Cross-check whether all `PrivateKeyRaw` IDs referenced by `Sign-Message` are unique and contiguous.
- Confirm whether any non-deterministic or `message-encoding:1` cases exist elsewhere in the file for contrast coverage.
