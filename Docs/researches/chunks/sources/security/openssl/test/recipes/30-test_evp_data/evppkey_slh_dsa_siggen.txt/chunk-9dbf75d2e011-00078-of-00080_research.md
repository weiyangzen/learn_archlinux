### Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk-9dbf75d2e011-00078-of-00080)

**Purpose**
- This chunk is a data-driven signature-generation test vector block for SLH-DSA in OpenSSL EVP tests.
- It defines known-answer-style signing cases (private key + input + expected signature output), including very large vectors.

**Important symbols / configuration seen**
- `Ctrl = hextest-entropy:<hex>`: explicit entropy input for randomized signing tests.
- `Ctrl = deterministic:0`: marks non-deterministic signing mode.
- `Ctrl = message-encoding:0`: indicates raw hex message handling mode.
- `PrivateKeyRaw = <label>:<algorithm>:<hex>`: raw private key material with per-case ID (e.g., `..._614` to `..._619`).
- `FIPSversion = >=3.5.0`: case is gated to FIPS provider/version support.
- `Sign-Message = <algorithm>:<key-id>`: operation to run using the named key.
- `Extended-Test = 1`: marks extended/large test vectors.
- `Input = <hex>` and `Output = <hex>`: message and expected signature bytes.

**Algorithms / cases visible in this chunk**
- `SLH-DSA-SHAKE-192s` cases (`..._614` to `..._617`).
- `SLH-DSA-SHAKE-256s` cases (`..._618`, `..._619`).
- Inputs vary from tiny (`ED`, `EB`) to very large hex payloads.

**Dependencies and integration role**
- This file is consumed by OpenSSL’s EVP test harness under recipe `30-test_evp_data`.
- These vectors validate provider-backed SLH-DSA signing behavior, including FIPS-gated behavior and randomness handling via injected entropy.
- The `Sign-Message`/`PrivateKeyRaw` linkage is the key binding mechanism in each stanza.

**Risks / fragility**
- Extremely large hex blobs are error-prone (truncation, accidental edits, whitespace/newline damage).
- Randomized-signing cases are brittle if entropy plumbing or provider RNG behavior changes.
- `FIPSversion` gating can silently skip/fail cases across version/provider differences.
- Chunk starts/ends mid-stream relative to full file context, so stanza boundary mistakes are easy when editing.

**Study notes**
- Treat each stanza as atomic: `Ctrl*` + `PrivateKeyRaw` + `FIPSversion` + `Sign-Message` + `Input/Output`.
- For debugging failures, first verify: key ID match, algorithm tag match, deterministic flag, and entropy value.
- Because `deterministic:0` is used, expected signatures are reproducible only when entropy injection is honored exactly.
