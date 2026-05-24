## `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk `9dbf75d2e011-00030-of-00080`, partial)

**Purpose**
- This chunk is a deterministic signature-generation vector corpus for SLH-DSA in OpenSSL EVP data tests.
- It encodes known-answer test cases (KAT-style) for multiple SLH-DSA parameter sets.

**Important symbols / configuration fields**
- `Ctrl = deterministic:1`: forces deterministic behavior for reproducible signatures.
- `Ctrl = message-encoding:1`: message is interpreted as encoded bytes (hex input in this file).
- `Ctrl = hexcontext-string:<hex>`: optional signing context/domain-separation input.
- `PrivateKeyRaw = <case-id>:<alg-name>:<hexkey>`: raw private key fixture plus symbolic test id.
- `FIPSversion = >=3.5.0`: gate test execution to FIPS provider/version support.
- `Sign-Message = <alg-name>:<case-id>`: operation selector tying algorithm to key id.
- `Extended-Test = 1`: marks heavier/extended vectors.
- `Input = <hex>` and `Output = <hex>`: message bytes and expected signature bytes.

**Dependencies**
- EVP test recipe parser/executor (OpenSSL test harness).
- EVP_PKEY SLH-DSA implementation for `SLH-DSA-SHA2-256s` and `SLH-DSA-SHAKE-128s`.
- FIPS/provider feature gating (`FIPSversion`) for conditional execution.

**Integration role**
- Acts as regression and conformance coverage for SLH-DSA siggen paths.
- Verifies exact signature bytes under deterministic controls, including context-string handling.
- Provides cross-parameter-set coverage (visible transition from `...SHA2_256s_199/200/201` to `...SHAKE_128s_214/215`).

**Risks / fragility**
- Chunk starts/ends mid-record with giant hex blobs, so stanza boundary/copy corruption is easy.
- Deterministic vectors validate reproducibility but do not exercise randomness-dependent behavior.
- `FIPSversion` gating can silently reduce coverage on unsupported builds.
- Extremely large hex fixtures increase maintenance burden and make diffs/reviews error-prone.

**Study notes**
- Record format is stanza-based key/value blocks separated by blank lines.
- Test IDs embedded in `PrivateKeyRaw` and reused by `Sign-Message` are the linkage mechanism.
- Input sizes vary widely (including very short input like `5A`), which helps cover edge-length behavior.
