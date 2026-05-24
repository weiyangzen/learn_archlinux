### CHUNK Notes: `evppkey_slh_dsa_siggen.txt` (partial)

**Purpose**
- This chunk is test-vector data for EVP PKEY SLH-DSA signature generation in OpenSSL’s `evp_test` recipe set.
- It defines many `Sign-Message` cases with fixed keys, controls, inputs, and expected signature outputs.

**Important symbols / configuration observed**
- `PrivateKeyRaw = <case-id>:<alg-name>:<hex-key>`
- `FIPSversion = >=3.5.0` (feature/version gate per case)
- `Sign-Message = <alg-name>:<case-id>`
- `Extended-Test = 1`
- `Input = <hex-message>`
- `Output = <hex-signature>`
- `Ctrl = hextest-entropy:<hex>` (injects deterministic entropy source for reproducible non-deterministic signing)
- `Ctrl = deterministic:0` (explicitly non-deterministic mode)
- `Ctrl = message-encoding:1`
- `Ctrl = hexcontext-string:<hex>` (context-bound signing input option)

**What this chunk specifically covers**
- Multiple `SLH-DSA-SHA2-192s` cases (`..._489` through at least `..._494` visible).
- A visible transition into `SLH-DSA-SHA2-256s` (`..._507` visible), indicating cross-parameter-set coverage in the same file.
- Very large signature outputs and dense case volume, consistent with KAT/regression-style vector testing.

**Dependencies / execution context**
- Consumed by OpenSSL EVP test harness parser (recipe-driven `evp_test` flow).
- Depends on SLH-DSA implementation/provider availability and FIPS/provider version behavior.
- Depends on control-command handling (`Ctrl`) in the signing path.

**Integration role**
- Acts as golden reference data for signature generation correctness, control handling, and provider/FIPS gating.
- Helps ensure behavior stability across algorithm parameter sets and context/encoding options.

**Risks / maintenance concerns**
- Extremely large static vectors are hard to review manually and easy to corrupt with formatting/edit mistakes.
- `FIPSversion` gating can silently skip coverage on older builds.
- Non-deterministic mode with injected entropy is sensitive to parser/control semantics; subtle harness changes can invalidate many vectors at once.
- Because this is a chunked partial view, the opening/closing lines may be mid-record boundaries and should be interpreted with full-file context.
