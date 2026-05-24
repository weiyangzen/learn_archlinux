### Chunk Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk-9dbf75d2e011-00041-of-00080)

**Purpose**
- This chunk is a large block of **SLH-DSA signature-generation test vectors** used by OpenSSL EVP data-driven tests.
- It defines multiple named test cases (e.g., `SLH_DSA_SHAKE_256s_311`, `_312`, `SLH_DSA_SHA2_128f_313`, `_314`, `_315`) with fixed private keys, inputs, controls, and expected outputs.

**Important Symbols / Configuration**
- `PrivateKeyRaw = <case-id>:<alg-name>:<hexkey>`  
  - Binds a test alias to algorithm + raw private key bytes.
- `FIPSversion = >=3.5.0`  
  - Gating: these tests are intended to run only when FIPS version condition is met.
- `Sign-Message = <alg-name>:<case-id>`  
  - Executes signing using the referenced key/algorithm entry.
- `Extended-Test = 1`  
  - Marks some vectors as extended/heavier.
- `Input = <hex>` / `Output = <hex>`  
  - Message bytes and expected signature bytes.
- `Ctrl = ...` controls seen here:
  - `deterministic:1` and `deterministic:0`
  - `message-encoding:0` and `message-encoding:1`
  - `hextest-entropy:<hex>`
  - `hexcontext-string:<hex>`

**Dependencies**
- Depends on EVP test recipe parser accepting this key/value vector format.
- Depends on SLH-DSA implementations/providers for:
  - `SLH-DSA-SHAKE-256s`
  - `SLH-DSA-SHA2-128f`
- Depends on support for control-channel options (`Ctrl`) in signing path.

**Integration Role**
- Serves as **golden-answer regression coverage** for SLH-DSA signing behavior across:
  - deterministic vs randomized signing,
  - message-encoding modes,
  - explicit entropy/context inputs,
  - multiple parameter sets.
- Helps ensure algorithm/provider/FIPS path changes do not alter expected signatures for fixed vectors.

**Risks / Fragility**
- Extremely large hex blobs are format-fragile (single-character corruption breaks tests).
- Algorithm-name or case-id mismatch between `PrivateKeyRaw` and `Sign-Message` would silently invalidate intent.
- Conditional execution (`FIPSversion`) can hide failures if environment/version gating is misunderstood.
- Randomized-mode vectors (`deterministic:0`) rely on explicit entropy/context controls; parser/control handling bugs could cause non-reproducible failures.

**Study Notes**
- Track each test case as a block boundary: `PrivateKeyRaw` → optional `Ctrl`/`Extended-Test` → `Sign-Message` → `Input` → `Output`.
- For debugging failures, first verify:
  1. control values applied (`deterministic`, `message-encoding`, entropy/context),
  2. algorithm string exactness,
  3. expected signature length vs selected SLH-DSA parameter set.
- This chunk appears deep in a very large vector file and is likely one of many sequential SLH-DSA siggen cases.
