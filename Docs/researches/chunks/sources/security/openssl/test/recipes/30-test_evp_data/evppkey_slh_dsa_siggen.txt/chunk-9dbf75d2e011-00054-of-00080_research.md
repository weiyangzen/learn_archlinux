## `evppkey_slh_dsa_siggen.txt` (chunk `00054/00080`)

### Purpose
This chunk is part of OpenSSL EVP test-vector data for **SLH-DSA signature generation** (`SLH-DSA-SHA2-128f`). It defines deterministic test fixtures for a normally randomized signer by pinning entropy and checking exact signature bytes.

### Important symbols / configuration seen
- `PrivateKeyRaw = <alias>:SLH-DSA-SHA2-128f:<hex>`
- `Sign-Message = SLH-DSA-SHA2-128f:<alias>`
- `Input = <hex message>`
- `Output = <hex signature>`
- `Ctrl = hextest-entropy:<hex>`: fixed entropy injection for reproducible randomized signing.
- `Ctrl = deterministic:0`: explicitly tests non-deterministic signing mode.
- `Ctrl = message-encoding:0`: raw/normal message handling path (non-prehash/alt encoding path in this format).
- `Extended-Test = 1`: long/heavy vectors enabled.
- `FIPSversion = >=3.5.0`: version-gated behavior for FIPS-capable runs.

### Structure observations in this chunk
- Repeated cases with key aliases `SLH_DSA_SHA2_128f_428` through at least `_433`.
- Very large `Input` and `Output` blobs dominate; one edge-style short input appears (`Input = 0F`).
- Chunk begins mid-stream (starts with unlabeled hex), indicating this is a partial continuation of a prior vector.

### Dependencies and integration role
- Depends on OpenSSL EVP test harness parsing this recipe format (the `30-test_evp_data` path).
- Depends on provider support for `SLH-DSA-SHA2-128f` and raw key import via `PrivateKeyRaw`.
- Serves as regression/conformance coverage for:
  - PQ signature generation correctness,
  - randomness plumbing under fixed entropy,
  - FIPS-gated algorithm availability/behavior.

### Risks / maintenance concerns
- Extremely large vectors can increase test I/O and runtime.
- Format is brittle: any parser/token change (`Ctrl`, alias mapping, key labels) can break many cases.
- Because randomness is artificially pinned, tests may miss issues that only appear with real entropy behavior.
- Version gating (`>=3.5.0`) can hide failures in mixed-version CI if expectations are unclear.

### Study notes
- This file is data-only; behavior is defined by the EVP data-test engine and provider implementation.
- To understand failures, map one failing alias (`_428`, etc.) to:
  1. key import path,
  2. entropy control handling,
  3. signature encoding/verification of the expected `Output`.
- The tiny-message case (`0F`) is useful for checking boundary handling separate from huge-message stress vectors.
