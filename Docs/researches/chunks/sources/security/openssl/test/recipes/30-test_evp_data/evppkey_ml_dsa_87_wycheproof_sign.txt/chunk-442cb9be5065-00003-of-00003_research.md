### Source Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_87_wycheproof_sign.txt` (chunk 3/3)

- **Purpose**
  - This chunk is a deterministic-signature test-vector section for `ML-DSA-87` in OpenSSL EVP data tests.
  - It validates exact `Sign-Message` outputs for fixed private keys and fixed input (`48656c6c6f20776f726c64`, “Hello world”).

- **Important symbols / configuration observed**
  - `Ctrl = message-encoding:1`
  - `Ctrl = deterministic:1`
  - `FIPSversion = >=3.5.0` (gates execution to newer FIPS/provider behavior)
  - `PrivateKeyRaw = ML_DSA_87_<n>:ML-DSA-87:<hex...>`
  - `Sign-Message = ML-DSA-87:ML_DSA_87_<n>`
  - `Input = ...`
  - `Output = ...` (very large expected signature/result blob)
  - Commented case labels include:
    - `#54 expand_a requires 43101 SHAKE bytes`
    - `#55 expand_s requires 30 SHAKE blocks`
    - `#56 rej_bounded_poly (sample_uniform_eta) requires 149 SHAKE bytes`
    - `#57 expand_s requires 2093 SHAKE bytes`
    - `#58 power_2_round returns a remainder of -4095`

- **Dependencies and coupling**
  - Depends on EVP test-file parser semantics for `Ctrl`, `PrivateKeyRaw`, `Sign-Message`, and `FIPSversion`.
  - Depends on OpenSSL ML-DSA-87 implementation and deterministic signing path.
  - Strongly coupled to SHAKE/XOF-driven internal behavior (explicit in case comments).

- **Integration role**
  - Acts as regression coverage for edge/internal ML-DSA paths by asserting exact deterministic outputs.
  - Helps detect behavior drift in signing, key decoding, and provider/FIPS-gated code paths.

- **Risks / maintenance concerns**
  - Extremely large inline hex vectors are hard to review and easy to corrupt via formatting or truncation.
  - Deterministic-output tests are brittle against intentional algorithm/provider-output changes.
  - Version gating (`>=3.5.0`) can silently skip coverage on older environments.

- **Study notes**
  - This chunk appears to be the file tail; it starts mid-hex (continuation from prior record) and includes cases 54–58 plus subsequent key material setup.
  - Key IDs in this segment progress through `ML_DSA_87_8` to `ML_DSA_87_12`.
  - Case comments are valuable breadcrumbs for mapping vectors to internal ML-DSA subroutines; keep them aligned with any future vector regeneration.
