### Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk-9dbf75d2e011-00019-of-00080)

- **Purpose**
  - This chunk is part of OpenSSL EVP-data KAT vectors for **SLH-DSA signature generation** (`SLH-DSA-SHA2-256f`).
  - It defines deterministic sign test cases, including at least key IDs `SLH_DSA_SHA2_256f_133` and `_134`, with fixed message input and expected signature output.

- **Important symbols / configuration fields observed**
  - `PrivateKeyRaw = <test-id>:SLH-DSA-SHA2-256f:<hex>`: raw private key material plus internal test identifier.
  - `FIPSversion = >=3.5.0`: version gate for FIPS-capable execution.
  - `Sign-Message = SLH-DSA-SHA2-256f:<test-id>`: operation + key binding.
  - `Extended-Test = 1`: marks these as extended/heavier vectors.
  - `Input = <hex>`: message bytes to sign.
  - `Output = <hex>`: expected signature bytes.
  - `Ctrl = deterministic:1`: deterministic signing behavior expected.
  - `Ctrl = message-encoding:0`: raw/binary message handling mode.
  - The chunk starts with a very large hex block that appears to be tail content from the preceding case (partial-view boundary artifact).

- **Dependencies**
  - Consumed by OpenSSL’s EVP test recipe/parser framework (`30-test_evp_data` flow).
  - Relies on SLH-DSA implementation/provider support for `SLH-DSA-SHA2-256f`.
  - FIPS-gated execution depends on runtime/provider version and FIPS-capable build path.

- **Integration role**
  - Serves as a regression and conformance fixture: parser loads each record, applies controls, signs `Input`, and byte-compares against `Output`.
  - `Sign-Message` references the `PrivateKeyRaw` test ID, so naming consistency is part of test linkage.

- **Risks / fragility**
  - Extremely large hex payloads increase parse/runtime cost and make diff/review error-prone.
  - Format is strict; missing separators/newlines or malformed hex can silently break case loading.
  - Deterministic KAT assumptions can fail if implementation/provider behavior changes (e.g., randomness use, encoding behavior, or algorithm parameter interpretation).
  - `FIPSversion` thresholds can cause unexpected skips/failures across environments.

- **Study notes**
  - Record pattern here is consistent and repeatable: `PrivateKeyRaw` -> policy/operation fields -> `Input` -> expected `Output` -> `Ctrl`.
  - For debugging failures, check in order: key ID match, control flags, exact input hex, then output length/content.
  - Because this is a chunked partial, surrounding context (previous/next cases) should be read when validating parser boundary behavior.
