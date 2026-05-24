### Chunk Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk-9dbf75d2e011-00008-of-00080)

**Purpose**
- This chunk is a large set of deterministic SLH-DSA signature-generation test vectors for OpenSSL’s EVP test harness.
- It encodes known-answer tests: given a fixed private key + controls + input message, output must match an exact signature blob.

**Important symbols / configuration in this chunk**
- `PrivateKeyRaw = <id>:<algorithm>:<hex>`  
  Example ids include `SLH_DSA_SHAKE_128f_62`, `_63`, `_64`, and `SLH_DSA_SHAKE_192f_77`.
- `Sign-Message = <algorithm>:<key-id>` ties signing operation to a defined raw key.
- `Ctrl = deterministic:1` forces reproducible signatures (critical for KAT-style comparisons).
- `Ctrl = message-encoding:1` and `Ctrl = hexcontext-string:<hex>` add explicit signing controls (context/encoding path exercise).
- `FIPSversion = >=3.5.0` and later `>=3.6.0` gate vectors by FIPS provider version.
- `Extended-Test = 1` appears on some cases (extra-path coverage flag in EVP recipe format).
- `Input` / `Output` are very large hex payloads; output size is consistent with SLH-DSA’s large signature format.

**Dependencies**
- OpenSSL `evp_test` recipe parser and `Sign-Message` operation support.
- EVP_PKEY SLH-DSA implementation (`SLH-DSA-SHAKE-128f` / `192f`) in the active provider.
- FIPS provider version-selection logic honoring `FIPSversion` guards.

**Integration role**
- Acts as regression protection for SLH-DSA siggen behavior in EVP tests.
- Verifies byte-exact determinism and control handling (`deterministic`, context-string, message-encoding).
- Version-gated entries help keep expected outputs aligned with provider/FIPS evolution.

**Risks / maintenance concerns**
- Extremely long hex vectors are fragile to truncation, formatting, or copy errors.
- Deterministic KATs are intentionally strict; legitimate internal encoding changes can break tests.
- Version-gated duplicated cases can drift if one branch is updated and another is not.
- This chunk mostly exercises deterministic paths; non-deterministic/randomized behavior is not visible here.

**Study notes**
- Compare these siggen vectors with corresponding sigver recipe(s) to confirm round-trip coverage.
- Trace exact semantics of `message-encoding` and `hexcontext-string` in EVP test parser/provider code.
- Check whether the repeated `SLH_DSA_SHAKE_192f_77` case under `>=3.5.0` and `>=3.6.0` is intentional compatibility locking or version-specific branching.
