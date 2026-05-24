## CHUNK Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (partial)

### Purpose
- ACVP-derived conformance vectors for **SLH-DSA SHA2-128f** signature generation in OpenSSL EVP tests.
- Verifies deterministic `Sign-Message` behavior against fixed known-answer outputs, including FIPS-version-gated behavior.

### Important Symbols / Configuration
- `PrivateKeyRaw = <id>:SLH-DSA-SHA2-128f:<hex>`  
  - Defines named raw private keys (seen: `SLH_DSA_SHA2_128f_1` through `_5` in this chunk).
- `FIPSversion = >=3.5.0` / `>=3.6.0`  
  - Gates vector applicability by FIPS provider version.
- `Sign-Message = SLH-DSA-SHA2-128f:<key-id>`  
  - Test operation and key binding.
- `Extended-Test = 1`  
  - Marks larger/extended vectors.
- `Input = <hex>`, `Output = <hex>`  
  - Message and expected signature KAT values (very large for this algorithm family).
- `Ctrl = deterministic:1`  
  - Forces deterministic signature generation.
- `Ctrl = message-encoding:1`  
  - Enables message-encoding mode used by these vectors.
- `Ctrl = hexcontext-string:<hex>`  
  - Context string input (empty in one case, non-empty in others).
- `Security-Category = 1`  
  - Appears with `>=3.6.0` case; adds explicit parameterization for that provider behavior.

### Dependencies
- OpenSSL EVP test harness/parser for `30-test_evp_data` recipe files.
- Provider implementation for SLH-DSA (default/FIPS), including control handling (`deterministic`, `message-encoding`, context string, security category).
- ACVP/NIST projection source noted in header (`internalProjection.json`, version 53).

### Integration Role
- Acts as regression/KAT corpus for SLH-DSA sigGen path.
- Ensures compatibility with ACVP expectations and captures version-specific FIPS semantics (notably 3.5 vs 3.6 gating and extra fields).

### Risks / Fragility
- Extremely large hex vectors are hard to review and easy to corrupt with minor edits.
- Duplicated long cases across version gates increase maintenance and merge-conflict risk.
- Misordered or misplaced `Ctrl`/parameter lines can silently alter test meaning.
- Parser/provider changes around context/security-category handling may cause subtle failures.

### Study Notes
- File follows EVP test stanza pattern: key definitions + operation blocks with controls and expected outputs.
- For SLH-DSA-128f, very large signature blobs are expected; do not infer corruption from size alone.
- The `>=3.6.0` block appears to codify newer parameter requirements while retaining same core KAT style.
