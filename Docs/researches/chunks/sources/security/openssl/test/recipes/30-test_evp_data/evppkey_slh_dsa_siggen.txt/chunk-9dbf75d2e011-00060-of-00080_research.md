## CHUNK Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (partial)

- **Purpose**
  - This chunk is a dense set of **EVP signing test vectors** for `SLH-DSA-SHAKE-128f` in OpenSSL’s EVP data-driven test format.
  - It validates `Sign-Message` behavior using raw private keys, explicit inputs, and expected signature outputs.

- **Important symbols / configuration seen**
  - `Ctrl = hextest-entropy:<hex>`: fixed entropy input for reproducible randomized signing.
  - `Ctrl = deterministic:0`: explicitly exercises non-deterministic signing path.
  - `Ctrl = message-encoding:0`: raw hex message mode (no alternate encoding transform).
  - `PrivateKeyRaw = SLH_DSA_SHAKE_128f_<id>:SLH-DSA-SHAKE-128f:<hex>`
  - `FIPSversion = >=3.5.0`: vector is gated to newer FIPS-capable behavior.
  - `Sign-Message = SLH-DSA-SHAKE-128f:SLH_DSA_SHAKE_128f_<id>`
  - `Extended-Test = 1` appears in later cases with very large `Input`/`Output` blobs.
  - Case IDs visible in this chunk include `_448` through at least `_454`.

- **Dependencies**
  - Depends on OpenSSL EVP test parser/runtime that consumes recipe files under `test/recipes/30-test_evp_data/`.
  - Depends on provider/keymgmt/signature implementations for `SLH-DSA-SHAKE-128f`.
  - Depends on FIPS-version conditional execution support.

- **Integration role**
  - Serves as regression coverage for post-quantum SLH-DSA signature generation in the EVP layer.
  - Ensures signatures match expected vectors under controlled entropy and configuration flags, including extended/large-message scenarios.

- **Risks / maintenance concerns**
  - Chunk begins/ends mid-stream in huge hex blocks; accidental truncation or line corruption is easy and hard to spot.
  - Very large vector payloads can increase test runtime and parser memory pressure.
  - `deterministic:0` requires entropy controls; if control semantics change, expected outputs can break.
  - Version gating (`>=3.5.0`) can silently skip coverage on older build/test environments.

- **Study notes**
  - Record format is highly regular; each test case follows: controls → key → FIPS gate → sign op → input/output.
  - The `hextest-entropy` + expected output pairing is central for reproducibility of randomized signatures.
  - `Extended-Test = 1` likely marks stress vectors (large messages/signatures) rather than basic correctness only.
