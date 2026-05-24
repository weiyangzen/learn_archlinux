### CHUNK: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk-00002)

**Purpose**
- This chunk is test-vector data for EVP_PKEY signing tests, specifically SLH-DSA parameter sets.
- It defines deterministic signature-generation cases with fixed keys, inputs, controls, and expected outputs.

**What appears in this chunk**
- Multiple case blocks with directives like:
  - `PrivateKeyRaw = <label>:<alg-name>:<hex>`
  - `FIPSversion = >=3.5.0`
  - `Sign-Message = <alg-name>:<key-label>`
  - `Input = <hex>`
  - `Output = <hex>`
  - `Ctrl = deterministic:1`
  - `Ctrl = message-encoding:1`
  - `Ctrl = hexcontext-string:<hex>`
  - Optional `Extended-Test = 1`
- Algorithms visible here include:
  - `SLH-DSA-SHA2-128f` (e.g., labels `_6`, `_7`)
  - `SLH-DSA-SHA2-192f` (e.g., labels `_20`, `_21`, `_22`)

**Important symbols/config behavior**
- `deterministic:1` suggests signatures are expected to be reproducible for vector matching.
- `message-encoding:1` and `hexcontext-string` indicate message/context handling is part of what’s being validated.
- `FIPSversion >=3.5.0` gates these vectors to builds/providers with the required FIPS capability/version.

**Dependencies**
- Depends on OpenSSL EVP test recipe infrastructure that parses these key-value directives.
- Depends on SLH-DSA support in the active provider(s), and on FIPS-capable builds for gated cases.

**Integration role**
- Serves as regression coverage for SLH-DSA signing behavior under deterministic and context-bound settings.
- Helps ensure provider and EVP-layer consistency for post-quantum signature paths.

**Risks / maintenance concerns**
- Very large hex blobs are fragile: a single character error invalidates vectors.
- Chunk begins/ends mid-stream, so record boundaries are easy to misread during manual edits.
- Version-gated tests may be silently skipped in some environments, reducing effective coverage.

**Study notes**
- Treat this file as structured data, not prose; verify by directive boundaries.
- When auditing failures, first check `Ctrl` fields and exact key-label/algorithm pairing before suspecting implementation bugs.
- Because this is a partial chunk, confirm neighboring chunks for full case start/end and any shared setup context.
