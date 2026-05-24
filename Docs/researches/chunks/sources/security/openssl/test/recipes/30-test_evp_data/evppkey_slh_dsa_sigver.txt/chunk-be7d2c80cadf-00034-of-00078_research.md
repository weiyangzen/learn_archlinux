### Chunk: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_sigver.txt` (partial)

**Purpose**
- This chunk is test-vector data for SLH-DSA signature verification in OpenSSL EVP tests.
- The shown cases are clearly **negative verification** scenarios (`Result = VERIFY_ERROR`) for tampered inputs.

**Important fields/symbols seen**
- `FIPSversion = >=3.5.0`: gates these vectors to FIPS-capable builds/version range.
- `Verify-Message-Public = SLH-DSA-SHA2-256f:<key-alias>`: selects verify operation + algorithm + named public key.
- `PublicKeyRaw = <alias>:SLH-DSA-SHA2-256f:<hex>`: inline raw public-key material tied to alias.
- `Input = <hex>` and `Output = <hex>`: very large payloads used by the EVP test harness for verify vectors (in this context, one is message and one is signature; mapping is harness-defined).
- `Ctrl = hextest-entropy:<hex>` and `Ctrl = message-encoding:0`: control directives to the test runner.
- Inline comments mark mutation intent:
  - `# modified message`
  - `# modified signature - R`

**Dependencies**
- OpenSSL EVP test framework/parser for `evp_test` recipe files.
- SLH-DSA implementation/provider support (specifically `SLH-DSA-SHA2-256f`).
- FIPS/provider version behavior due to `FIPSversion` constraint.

**Integration role**
- Acts as regression coverage ensuring verification fails when message/signature components are altered.
- Complements positive vectors elsewhere in the same file by hardening failure-path correctness.

**Risks / maintenance concerns**
- Extremely large hex blocks are brittle: copy/paste or truncation errors are easy to introduce.
- Semantics are hard to audit manually; mutation intent depends heavily on comments and expected `VERIFY_ERROR`.
- Version gating (`>=3.5.0`) can silently skip coverage on older test environments.

**Study notes**
- To fully interpret `Input`/`Output` semantics, cross-check the `evp_test` field mapping for `Verify-Message-Public`.
- For review, validate that each “modified” case has an unmodified counterpart elsewhere in the file.
- If debugging failures, first verify alias/key linkage (`PublicKeyRaw` alias matches `Verify-Message-Public`).
