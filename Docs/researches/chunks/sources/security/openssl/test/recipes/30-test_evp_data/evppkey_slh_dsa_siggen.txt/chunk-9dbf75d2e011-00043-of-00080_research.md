### Chunk Notes: `evppkey_slh_dsa_siggen.txt` (bytes 11010048–11272192)

- **Purpose**
  - This chunk is test-vector data for OpenSSL EVP signature generation using `SLH-DSA-SHA2-192f`.
  - It encodes expected signer outputs (`Output`) for fixed inputs, keys, and control parameters.

- **Important symbols/configuration observed**
  - `PrivateKeyRaw = SLH_DSA_SHA2_192f_334/335/336:SLH-DSA-SHA2-192f:<hex>`
  - `Sign-Message = SLH-DSA-SHA2-192f:<key-id>`
  - `FIPSversion = >=3.5.0` (test gating by FIPS/provider capability version)
  - `Extended-Test = 1`
  - `Input = <hex message>`
  - `Output = <hex signature>`
  - `Ctrl` fields:
    - `hextest-entropy:<hex>` (fixed entropy to make non-deterministic signing reproducible)
    - `deterministic:0`
    - `message-encoding:1`
    - `hexcontext-string:<hex>` (explicit context/domain-separation input)

- **Dependencies**
  - Consumed by OpenSSL’s EVP data-driven test harness (recipe under `test/recipes/30-test_evp_data`).
  - Requires provider support for `SLH-DSA-SHA2-192f` and FIPS version condition satisfaction.
  - Relies on parser conventions for stanza boundaries and field names.

- **Integration role**
  - Serves as regression/compatibility vectors to verify exact signature bytes under controlled entropy and context.
  - Helps ensure stable behavior for SLH-DSA integration in EVP and provider layers, including FIPS-gated paths.

- **Risks / fragility**
  - Extremely large hex blobs are easy to corrupt via whitespace, truncation, or copy/edit mistakes.
  - `deterministic:0` plus fixed entropy can be misunderstood; removing/changing entropy will break expected outputs.
  - Version gate (`>=3.5.0`) can cause silent skips/mismatched expectations across environments.

- **Study notes**
  - This chunk includes at least three clear test stanzas (`..._334`, `..._335`, `..._336`) and likely the tail of a previous one.
  - To understand failures, first confirm stanza parsing, then verify entropy/context controls before investigating algorithm/provider bugs.
