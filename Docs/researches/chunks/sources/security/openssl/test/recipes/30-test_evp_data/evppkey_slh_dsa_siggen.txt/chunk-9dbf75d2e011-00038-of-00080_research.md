### Chunk: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (`chunk-9dbf75d2e011-00038-of-00080`)

**Purpose**
- This chunk is a dense set of **SLH-DSA signature-generation test vectors** in OpenSSL EVP test-data format.
- It validates that signing produces exact expected `Output` signatures for fixed private keys and messages.

**Key symbols / configuration in this chunk**
- `Ctrl = deterministic:1`
  - Forces deterministic signing behavior (no entropy variance in expected output).
- `Ctrl = message-encoding:0`
  - Explicitly pins message processing mode for vector reproducibility.
- `PrivateKeyRaw = <alias>:<algorithm>:<hex>`
  - Raw private key fixture definitions, e.g. `SLH_DSA_SHAKE_128s_294`, `..._295`, ... up through `SLH_DSA_SHAKE_192s_301`.
- `FIPSversion = >=3.5.0`
  - Gating condition: vectors are intended for FIPS provider versions at or above 3.5.0.
- `Sign-Message = <algorithm>:<key-alias>`
  - Test action binding algorithm + key fixture.
- `Extended-Test = 1`
  - Marks these as extended/large-vector tests.
- `Input = <hex>` / `Output = <hex>`
  - Message bytes and expected signature bytes (very large hex payloads).

**What this chunk specifically covers**
- Multiple sequential SLH-DSA SHAKE parameter sets:
  - `SLH-DSA-SHAKE-128s` vectors (`..._294` to `..._298`).
  - Transition into `SLH-DSA-SHAKE-192s` vectors (`..._299` onward).
- Includes both large-message cases and very short input case (`Input = 03`) for edge coverage.

**Dependencies / integration role**
- Depends on OpenSSL EVP test harness parsing key-value vector files in `30-test_evp_data`.
- Exercises SLH-DSA provider implementation (including FIPS-conditional paths).
- Acts as a regression anchor: detects behavioral drift in deterministic signing, encoding handling, and parameter-set-specific outputs.

**Risks / fragility**
- Extremely large hex blocks are corruption-prone (single-character error breaks expected results).
- Deterministic vectors can fail after legitimate algorithm/provider behavior changes unless vectors are updated in lockstep.
- `FIPSversion` gating may hide failures in environments not matching `>=3.5.0`.
- Mixed parameter sets in one long file increase maintenance/debug cost when a single vector fails.

**Study notes**
- Vector naming is sequential and useful for bisecting failures (`..._294`, `..._295`, etc.).
- The `Ctrl` fields are critical context; signature mismatches should first check deterministic and encoding controls before cryptographic internals.
- Useful follow-up is mapping each alias to expected key/signature sizes per SLH-DSA parameter set to quickly spot truncation/format errors.
