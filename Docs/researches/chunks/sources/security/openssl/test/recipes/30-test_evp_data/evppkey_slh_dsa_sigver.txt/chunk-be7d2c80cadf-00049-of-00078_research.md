### CHUNK Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (partial)

**Purpose**
- This chunk is a data-driven EVP test vector segment for **SLH-DSA signature verification**.
- It is focused on **negative verification cases** (`Result = VERIFY_ERROR`), not successful signatures.

**Key Symbols / Configuration Seen**
- `FIPSversion = >=3.5.0`: gates these vectors to FIPS-capable builds/versions.
- `Verify-Message-Public = SLH-DSA-SHAKE-256f:...`: declares verify operation + key alias.
- `PublicKeyRaw = <alias>:SLH-DSA-SHAKE-256f:<hex>`: raw public key material bound to alias.
- `Input = <hex>` and `Output = <hex>`: message/signature payload fields used by EVP test harness.
- `Ctrl = hextest-entropy:<hex>` and `Ctrl = message-encoding:0`: per-test controls affecting data handling.
- Inline case comments indicate failure class, e.g.:
  - `# invalid signature - too small`
  - `# modified signature - R`
  - `# invalid signature - too large`

**Dependencies / Integration Role**
- Consumed by OpenSSL’s EVP recipe-driven test framework (`30-test_evp_data` flow).
- Exercises SLH-DSA verify paths (including FIPS-conditioned behavior) via parser-driven fixtures.
- Acts as regression coverage for malformed signature handling and boundary validation.

**Risks / Observations**
- Extremely large hex fixtures reduce readability and manual auditability.
- Format is strict; minor field/order/parser changes can silently break many cases.
- Heavy blob-driven tests can hide semantic intent unless comments remain precise.

**Study Notes**
- Treat this as a **conformance/robustness corpus** for reject-path behavior.
- To understand failures, map each comment to exact malformed property (size, component mutation).
- Cross-check how `Ctrl` flags alter interpretation in EVP test parsing when debugging unexpected outcomes.
