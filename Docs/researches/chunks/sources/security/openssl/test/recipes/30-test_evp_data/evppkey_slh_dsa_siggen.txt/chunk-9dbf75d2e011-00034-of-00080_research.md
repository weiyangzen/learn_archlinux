## `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk-9dbf75d2e011-00034-of-00080)

### Purpose
This chunk is test-vector data for EVP_PKEY SLH-DSA signature generation (`siggen`) in OpenSSL’s EVP data-driven test framework.  
It encodes deterministic known-answer cases for multiple SLH-DSA parameter sets.

### Important symbols/configuration seen in this chunk
- `Ctrl = deterministic:1`: forces deterministic signing behavior for reproducible expected outputs.
- `Ctrl = message-encoding:{0|1}`: toggles message-encoding mode across cases.
- `Ctrl = hexcontext-string:<hex>`: per-test context/domain-separation input (present in some cases).
- `PrivateKeyRaw = <case-id>:<alg-name>:<hex>`: raw private key material bound to a named vector ID.
- `FIPSversion = >=3.5.0`: gates these vectors to FIPS/provider versions at or above 3.5.0.
- `Sign-Message = <alg-name>:<case-id>`: links operation to the declared key/vector.
- `Extended-Test = 1`: marks extended/long-form test vectors.
- `Input = <hex>` and `Output = <hex>`: message and expected signature.
- Parameter sets visible: `SLH-DSA-SHAKE-256s`, `SLH-DSA-SHA2-128s` (vector IDs like `_258`, `_271`…`_277`).

### Dependencies
- OpenSSL EVP test harness parser for `evp_test`-style recipe files.
- SLH-DSA implementation in providers (including FIPS provider path due to `FIPSversion` constraints).
- Deterministic signing controls and message-encoding controls supported by the SLH-DSA EVP_PKEY layer.

### Integration role
This file acts as regression/KAT coverage for post-quantum SLH-DSA signature generation in recipe `30-test_evp_data`, validating that EVP signing outputs exactly match fixed vectors under specific controls and algorithm variants.

### Risks / maintenance concerns
- Very high fragility: a single hex typo invalidates vectors.
- Low readability: massive inline hex blobs make review/debug difficult.
- Parsing/perf overhead from extremely large vectors.
- Chunk shows mixed modes (`message-encoding` 0 and 1); mode/key/vector mismatches are easy to introduce.

### Study notes
- Treat each block as an independent vector: `Ctrl*` + `PrivateKeyRaw` + `Sign-Message` + `Input` => expected `Output`.
- Case IDs (`SLH_DSA_SHA2_128s_27x`, etc.) are the stable handles for debugging failures.
- For failures, first verify control flags (`deterministic`, `message-encoding`, `hexcontext-string`) before suspecting key/signature bytes.
