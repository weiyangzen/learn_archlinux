## Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk-9dbf75d2e011-00040-of-00080)

### Purpose
This chunk is test-vector data (not executable code) for EVP_PKEY signature-generation tests of **SLH-DSA-SHAKE-256s** in OpenSSL’s `evp_test` framework. It validates that signing produces exact expected outputs for fixed inputs/keys.

### Important symbols/configuration seen
- `Ctrl = deterministic:1`
- `Ctrl = message-encoding:0`
- `PrivateKeyRaw = <case-id>:SLH-DSA-SHAKE-256s:<hex>`
- `FIPSversion = >=3.5.0`
- `Sign-Message = SLH-DSA-SHAKE-256s:<case-id>`
- `Extended-Test = 1`
- `Input = <very large hex message>`
- `Output = <very large hex signature>`

This chunk includes multiple sequential cases, notably `SLH_DSA_SHAKE_256s_308`, `_309`, and start of `_310`.

### Dependencies and integration role
- Depends on OpenSSL EVP test parser/runner accepting this key-value stanza format.
- Depends on provider support for `SLH-DSA-SHAKE-256s` and raw private-key import.
- `FIPSversion` gate ties execution to FIPS provider/version behavior.
- Integrated into the `30-test_evp_data` recipe suite as regression/KAT-style coverage for post-quantum signature paths.

### Risks
- Extremely long hex payloads are fragile: a single character error breaks vector validity.
- Chunk begins/ends mid-stream, so stanza boundary damage is possible if edited manually.
- Deterministic/signing control semantics must match implementation; parser/control drift could cause false failures.
- Version-gated tests may silently skip in mismatched FIPS environments, hiding regressions.

### Study notes
- This is primarily conformance data; review value comes from field semantics and case coverage, not algorithm logic.
- For deeper verification, compare adjacent chunks to confirm full stanza boundaries and continuity of `_310`.
- Useful follow-up: confirm expected signature sizes and whether `message-encoding:0` maps to raw-message mode in current EVP test docs.
