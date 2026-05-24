### `evppkey_slh_dsa_siggen.txt` (chunk `00077/00080`) — research notes

**Purpose**
- This chunk is a large section of **EVP_PKEY signature-generation test vectors** for **SLH-DSA (SHAKE variants)**.
- It defines expected signatures (`Output`) for given messages (`Input`) and raw private keys (`PrivateKeyRaw`) under controlled test settings.

**Important symbols/configuration seen in this chunk**
- `PrivateKeyRaw = <id>:<alg-name>:<hexkey>`
  - Examples include `SLH-DSA-SHAKE-128s` and later `SLH-DSA-SHAKE-192s`.
- `FIPSversion = >=3.5.0`
  - Gates these vectors to FIPS/provider versions that support this functionality.
- `Sign-Message = <alg-name>:<key-id>`
  - Binds signing operation to a named key record.
- `Extended-Test = 1`
  - Marks these as extended/heavier tests.
- `Input = <hex>`
  - Message bytes to sign.
- `Output = <very long hex>`
  - Expected signature bytes (large, consistent with SLH-DSA signature size).
- `Ctrl = hextest-entropy:<hex>`
  - Injects entropy/test randomness for reproducible expected output despite randomized signing.
- `Ctrl = deterministic:0`
  - Explicitly indicates non-deterministic signing mode.
- `Ctrl = message-encoding:0`
  - Harness control for message handling mode (raw/sign-message path).

**Dependencies**
- OpenSSL `evp_test` data parser and test runner (`30-test_evp_data` recipe path).
- EVP_PKEY/provider implementations for `SLH-DSA-SHAKE-*`.
- FIPS/provider version logic honoring `FIPSversion` constraints.

**Integration role**
- Acts as corpus data for regression/conformance tests in the EVP layer.
- Verifies that SLH-DSA signing (including entropy handling path) produces exact expected signatures under controlled entropy.
- The chunk shows continuation of many numbered cases (e.g., `_606` onward), then a parameter-set transition from `SHAKE-128s` to `SHAKE-192s`.

**Risks / maintenance concerns**
- Extremely large hex payloads are fragile: one-byte corruption breaks vectors and is hard to review manually.
- Mismatch between `PrivateKeyRaw` IDs and `Sign-Message` targets would silently invalidate test intent.
- Version-gating (`>=3.5.0`) can cause skips on older environments, reducing coverage if not monitored.
- Runtime/memory pressure from very large signatures and many extended vectors.

**Study notes**
- Treat each block as: configure controls → load key → sign input → compare exact output.
- The `hextest-entropy` + `deterministic:0` combination is key to reproducibility for randomized schemes.
- For future auditing, script checks for:
  - ID consistency (`PrivateKeyRaw` ID vs `Sign-Message` reference),
  - algorithm-name consistency across fields,
  - expected signature length per parameter set,
  - monotonic/vector index continuity across chunks.
