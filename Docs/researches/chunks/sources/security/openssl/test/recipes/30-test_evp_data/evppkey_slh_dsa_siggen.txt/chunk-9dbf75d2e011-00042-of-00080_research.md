## Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk-9dbf75d2e011-00042-of-00080)

### Purpose
This chunk is test-vector data for EVP signature generation with SLH-DSA (post-quantum). It provides known-answer style sign cases: private key + message + controls + expected signature output.

### Key Symbols / Configuration Seen
- `PrivateKeyRaw = <label>:<algorithm>:<hex>`  
- `Sign-Message = <algorithm>:<label>`
- `Input = <hex message>`
- `Output = <hex signature>`
- `Ctrl = hextest-entropy:<hex>`  
- `Ctrl = deterministic:0`
- `Ctrl = message-encoding:1`
- `Ctrl = hexcontext-string:<hex or empty>`
- `FIPSversion = >=3.5.0`
- `Extended-Test = 1` (present on many entries)

### What This Chunk Covers
- Multiple sequential vectors for `SLH-DSA-SHA2-128f` (`..._316` to `..._319` visible).
- Then vectors for `SLH-DSA-SHA2-192f` (`..._332`, `..._333` visible).
- Very large `Input` and `Output` blobs, consistent with large SLH-DSA signatures/messages.
- Chunk begins/ends mid-stream, so some case boundaries are split across chunks.

### Dependencies / Integration Role
- Depends on EVP test-file parser understanding these directives.
- Depends on SLH-DSA algorithm availability in the tested OpenSSL build/provider stack.
- `FIPSversion >=3.5.0` gates these vectors to suitable FIPS-capable versions.
- `hextest-entropy` + `deterministic:0` indicates randomized signing path is exercised with injected deterministic entropy for reproducible expected outputs.

### Risks / Fragility
- Extremely large hex literals are hard to review and easy to corrupt by accidental edits.
- Parser/format sensitivity: missing delimiter/newline/field order issues can invalidate a case.
- Any behavioral changes in entropy injection, message encoding, or context handling can break many vectors.
- Because this is a partial chunk, local correctness checks can miss cross-boundary structural issues.

### Study Notes
- `hexcontext-string` varies and is sometimes empty, likely to exercise context-bound and no-context signing paths.
- Security-level transition is visible (`128f` to `192f`), useful for comparing expected size/performance implications across parameter sets.
- `Extended-Test` suggests these cases may be optional/heavier-path vectors in the broader test run.
