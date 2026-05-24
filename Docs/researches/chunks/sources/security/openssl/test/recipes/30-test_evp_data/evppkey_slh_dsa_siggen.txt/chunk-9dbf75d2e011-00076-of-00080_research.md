### Chunk Notes: `evppkey_slh_dsa_siggen.txt` (partial view)

**Purpose**
- This chunk is a test-vector block for EVP PKEY signature generation of **SLH-DSA** in OpenSSL’s EVP data-driven tests.
- It records expected signatures (`Output`) for fixed inputs and fixed private keys, so the test harness can verify exact byte-for-byte results.

**Key symbols/configuration seen**
- `Ctrl = hextest-entropy:<hex>`: injects deterministic entropy bytes into the test RNG path.
- `Ctrl = deterministic:0`: marks these as randomized/non-deterministic mode signatures (with controlled entropy for reproducibility).
- `Ctrl = message-encoding:0`: raw message encoding mode.
- `PrivateKeyRaw = <label>:<alg-name>:<hex>`: inline raw private key material, labeled (e.g. `SLH_DSA_SHA2_256s_601`).
- `FIPSversion = >=3.5.0`: version gate; vectors only run in FIPS contexts at/after that version.
- `Sign-Message = <alg-name>:<key-label>`: operation under test (sign with selected key/algorithm).
- `Extended-Test = 1`: marks heavier/extended vectors.
- `Input = <hex message>` and `Output = <hex signature>`: expected test pair.

**Algorithms/coverage visible in this chunk**
- `SLH-DSA-SHA2-256s` vectors (`..._601`, `..._602`, `..._603`).
- Transition to `SLH-DSA-SHAKE-128s` vectors (`..._604`, `..._605`).
- Includes both very long and very short message inputs (e.g. single-byte `Input = 89`), which broadens edge-case coverage.

**Dependencies and integration role**
- Consumed by OpenSSL’s EVP test framework (recipe `30-test_evp_data`) via key-value parsing of this vector file format.
- Depends on SLH-DSA provider implementation, RNG control hooks used by `hextest-entropy`, and FIPS feature gating.
- Serves as regression protection for signature generation behavior across algorithm variants and provider/FIPS paths.

**Risks / maintenance concerns**
- Extremely large hex blobs are fragile: a one-byte edit can silently invalidate vectors and be hard to review.
- Format is strict; misplaced separators/labels can cause parse failures or wrong test binding.
- `FIPSversion` gating may hide failures on older/non-FIPS runs if not complemented by non-gated coverage.
- Because `deterministic:0` is used, reproducibility depends on correct entropy-control plumbing; RNG-path regressions can break tests.

**Study notes**
- Treat this as machine-generated or curated vector data, not hand-edited content.
- For debugging failures, first verify label linkage (`PrivateKeyRaw` label ↔ `Sign-Message`) and `Ctrl` settings before checking crypto code.
- This chunk appears to be mid-stream data (starts inside a large hex block), so full-case boundaries may exist outside the provided slice.
