### `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (CHUNK `00072/00080`)

- **Purpose**
  - This chunk is a large set of **SLH-DSA SHAKE-256s signature-generation test vectors** for OpenSSL EVP data tests.
  - It encodes known inputs and expected signatures to validate signing behavior for non-deterministic SLH-DSA mode under controlled entropy/context.

- **Important symbols / configuration seen**
  - `PrivateKeyRaw = SLH_DSA_SHAKE_256s_<id>:SLH-DSA-SHAKE-256s:<hex...>`
  - `Sign-Message = SLH-DSA-SHAKE-256s:SLH_DSA_SHAKE_256s_<id>`
  - `Input = <hex...>` and `Output = <hex...>` (expected signature bytes)
  - `Ctrl = hextest-entropy:<hex...>` (forces RNG input for reproducible randomized signing)
  - `Ctrl = deterministic:0` (explicitly randomized signature mode)
  - `Ctrl = message-encoding:1`
  - `Ctrl = hexcontext-string:<hex...>` (context/domain-separation style input)
  - `Extended-Test = 1`
  - `FIPSversion = >=3.5.0` (test gating by FIPS/OpenSSL version capability)

- **Dependencies**
  - OpenSSL EVP test recipe parser (`30-test_evp_data` format and `key = value`/`Ctrl` directives).
  - SLH-DSA provider implementation for parameter set `SLH-DSA-SHAKE-256s`.
  - FIPS-capable build/runtime honoring `FIPSversion` constraints.

- **Integration role**
  - Acts as conformance/regression data feeding automated EVP tests.
  - Verifies that signature generation matches fixed vectors when entropy and controls are pinned.
  - Provides coverage across multiple key IDs (`..._567`, `..._568`, `..._569` visible here), indicating many-case sweep.

- **Risks / maintenance concerns**
  - Very high-volume hex payload is fragile: small edit/corruption breaks vectors and is hard to review.
  - Merge conflicts likely in monolithic vector files.
  - Semantics are implicit (minimal inline explanation), increasing onboarding/debug time.
  - Chunk is mid-file; parser correctness depends on strict formatting continuity.

- **Study notes**
  - Treat each block as a test case template: `PrivateKeyRaw` + controls + `Input` => expected `Output`.
  - `deterministic:0` + `hextest-entropy` is key: randomized algorithm made reproducible for CI.
  - When debugging failures, first verify control fields and exact hex lengths before crypto-level analysis.
