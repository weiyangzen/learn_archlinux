## Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk-9dbf75d2e011-00063-of-00080)

### Purpose
This chunk is a **known-answer test vector block** for SLH-DSA signature generation in OpenSSL EVP tests. It drives `Sign-Message` operations and checks exact signature bytes for specific keys/messages under controlled randomness.

### Important Symbols / Configuration
- `PrivateKeyRaw = <key-id>:<alg-name>:<hex>`  
  Defines raw private keys for parameter sets:
  - `SLH-DSA-SHAKE-192f` (`..._461`)
  - `SLH-DSA-SHAKE-256f` (`..._462`, `..._463`)
- `Sign-Message = <alg>:<key-id>`  
  Binds algorithm + key for each signing test case.
- `Input = <hex>` / `Output = <hex>`  
  Very large message and expected signature KAT values.
- `Ctrl = hextest-entropy:<hex>`  
  Injects deterministic entropy bytes into an otherwise randomized signing path.
- `Ctrl = deterministic:0`  
  Explicitly tests non-deterministic mode (with entropy override to make it reproducible).
- `Ctrl = message-encoding:0`  
  Uses one specific message-encoding mode (raw mode path, by convention in EVP data tests).
- `FIPSversion = >=3.5.0`  
  Gates execution to FIPS module/provider versions that include this support.
- `Extended-Test = 1`  
  Marks heavier cases (likely runtime-expensive) for extended test runs.

### Dependencies
- EVP test data parser (`evp_test` recipe format).
- EVP_PKEY SLH-DSA sign implementation in provider(s), including FIPS provider.
- Control-string handling for `hextest-entropy`, `deterministic`, `message-encoding`.
- Hex parsing and large-buffer handling in the test harness.

### Integration Role
This chunk validates that OpenSSL’s SLH-DSA signing path is stable across:
- parameter sets (`192f`, `256f`),
- controlled randomized signing behavior,
- FIPS-gated execution,
- large input/output handling.

It serves as regression coverage for provider dispatch + algorithm controls + signature byte-for-byte correctness.

### Risks / Fragility
- Extremely long hex blobs are easy to corrupt during edits.
- Any semantic change in control handling (`deterministic`, encoding, entropy injection) can cause widespread KAT failures.
- Version gating drift (`>=3.5.0`) can hide failures or cause unexpected skips/fails across environments.
- Heavy vectors may increase CI runtime/memory pressure.

### Study Notes
- Treat each `PrivateKeyRaw`/`Sign-Message`/`Input`/`Output` cluster as an atomic case; partial edits are unsafe.
- Compare neighboring chunks for matching verify/KAT coverage and whether all SLH-DSA parameter families are represented consistently.
- If failures occur, first check control interpretation before suspecting core math implementation.
