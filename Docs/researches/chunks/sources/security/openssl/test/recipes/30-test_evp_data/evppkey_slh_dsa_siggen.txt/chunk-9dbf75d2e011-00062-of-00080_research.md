### CHUNK Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt`

- **Purpose**
  - This chunk is test-vector data for EVP signature-generation tests (`siggen`) targeting **SLH-DSA SHAKE-192f**.  
  - It defines known-answer style cases where signing inputs are expected to produce exact hex `Output` signatures.

- **Important symbols / config in this chunk**
  - `PrivateKeyRaw = <label>:SLH-DSA-SHAKE-192f:<hex>`: embeds raw private keys with per-case labels (`..._458`, `..._459`, `..._460`).
  - `Sign-Message = SLH-DSA-SHAKE-192f:<label>`: binds a test action to one key entry.
  - `FIPSversion = >=3.5.0`: gates these vectors to FIPS-capable builds/version path.
  - `Extended-Test = 1`: marks these as extended/heavier vectors.
  - `Input` / `Output`: message bytes and expected signature bytes (hex).
  - `Ctrl = hextest-entropy:<hex>`, `Ctrl = deterministic:0`, `Ctrl = message-encoding:0`: control signing behavior and parser/test mode.

- **Observed structure in this partial chunk**
  - Starts mid-stream with a large hex block (tail of a previous case), then complete blocks for cases `458`, `459`, and start of `460`.
  - Mixes very large and very small messages (`Input = 9A` in one case) to vary coverage.
  - Signature outputs are very large, consistent with SLH-DSA/SPHINCS+-style signature sizes.

- **Dependencies / integration role**
  - Consumed by OpenSSL’s EVP test recipe runner (`30-test_evp_data`) via the EVP test data parser.
  - Depends on provider/algorithm support for `SLH-DSA-SHAKE-192f`, raw key import, and signature generation paths.
  - `Ctrl` directives imply harness support for entropy injection and non-deterministic signing normalization in tests.

- **Risks / maintenance concerns**
  - Extremely large vectors increase I/O and test runtime; easy to introduce truncation or copy errors.
  - Formatting is strict; a single hex typo or misplaced separator can break parsing or cause false failures.
  - `FIPSversion` gating can hide regressions outside qualifying builds if coverage isn’t mirrored elsewhere.
  - Since `deterministic:0`, correctness relies on harness controls (`hextest-entropy`) to stabilize expected outputs.

- **Study notes**
  - For understanding behavior, focus on one full case pattern: `PrivateKeyRaw -> Ctrl/FIPS/Extended -> Sign-Message -> Input -> Output`.
  - Verify parser semantics of `message-encoding:0` and `hextest-entropy` in the EVP test framework when tracing failures.
  - This chunk alone is data-only; algorithm logic and validation flow live in the EVP/provider and test harness code, not here.
