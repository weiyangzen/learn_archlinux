### `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk `9dbf75d2e011-00059-of-00080`)

**Purpose**
- Data-driven EVP_PKEY signature-generation test vectors for `SLH-DSA-SHA2-256f`.
- Verifies that OpenSSL produces exact expected signatures under controlled RNG/entropy inputs.

**What this chunk contains**
- Very large hex payloads (likely `Output` signatures and/or continuation from previous case at chunk start).
- Two full test records keyed as:
  - `PrivateKeyRaw = SLH_DSA_SHA2_256f_446:SLH-DSA-SHA2-256f:...`
  - `PrivateKeyRaw = SLH_DSA_SHA2_256f_447:SLH-DSA-SHA2-256f:...`
- Per-record controls and metadata:
  - `Ctrl = hextest-entropy:<hex>`
  - `Ctrl = deterministic:0`
  - `Ctrl = message-encoding:0`
  - `FIPSversion = >=3.5.0`
  - `Sign-Message = SLH-DSA-SHA2-256f:<key-id>`
  - `Extended-Test = 1`
  - `Input = <hex message>`
  - `Output = <hex signature>`

**Important symbols/configuration**
- `hextest-entropy`: injects fixed entropy so randomized signing can still be reproducible.
- `deterministic:0`: explicitly tests non-deterministic mode (randomized signing path).
- `message-encoding:0`: raw hex message handling mode in the EVP test harness.
- `FIPSversion >=3.5.0`: gates vectors to environments/providers meeting that version floor.

**Dependencies and integration role**
- Consumed by OpenSSL’s EVP test harness (recipe `30-test_evp_data`) and parser for key-value/vector test files.
- Depends on availability of `SLH-DSA-SHA2-256f` support in provider/EVP layers and the FIPS-version-gated path.
- Acts as regression coverage for SLH-DSA sign generation interoperability and exact-byte outputs.

**Risks / maintenance concerns**
- Chunk starts mid-hex stream, so record boundaries are easy to misread during manual edits.
- Extremely long hex lines are brittle (copy/paste truncation, whitespace/newline corruption).
- If `hextest-entropy` handling regresses, `deterministic:0` tests may become flaky or mismatched.
- Version gating can mask failures on older/non-FIPS runs, reducing visibility unless matrix coverage is explicit.

**Study notes**
- Treat each block as a KAT-style stanza: controls → key/material → operation → input/output.
- For debugging failures, first verify parser alignment and exact hex length before crypto-layer analysis.
- Pay special attention to interaction between entropy override and randomized signing mode; that is the core test mechanism here.
