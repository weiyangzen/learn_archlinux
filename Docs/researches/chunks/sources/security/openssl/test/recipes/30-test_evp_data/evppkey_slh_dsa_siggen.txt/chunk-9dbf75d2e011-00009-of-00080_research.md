## CHUNK Notes — `evppkey_slh_dsa_siggen.txt` (chunk-9dbf75d2e011-00009-of-00080)

### Purpose
This chunk is a **large block of deterministic SLH-DSA signature-generation test vectors** for OpenSSL EVP test recipes.  
It includes multiple cases for `SLH-DSA-SHAKE-192f` (e.g., IDs `_78`, `_79`, `_80`) with fixed inputs and expected outputs.

### Important Symbols / Configuration Seen
- `Ctrl = deterministic:1`
- `Ctrl = message-encoding:1`
- `Ctrl = hexcontext-string:<hex...>`
- `Security-Category = 3`
- `PrivateKeyRaw = SLH_DSA_SHAKE_192f_<id>:SLH-DSA-SHAKE-192f:<hex key>`
- `FIPSversion = >=3.5.0`
- `Sign-Message = SLH-DSA-SHAKE-192f:SLH_DSA_SHAKE_192f_<id>`
- `Extended-Test = 1`
- `Input = <hex message>`
- `Output = <hex expected signature>`

The chunk begins/ends mid-record in places (because it is a byte-range slice), so some very long hex blobs are partial carry-over from adjacent vectors.

### Dependencies
- OpenSSL EVP test framework (recipe-driven parser/executor).
- SLH-DSA implementation with `SHAKE-192f` parameter set.
- FIPS capability/version gating via `FIPSversion >=3.5.0`.

### Integration Role
- Feeds known-answer tests into the `30-test_evp_data` pipeline.
- Validates that SLH-DSA signing behavior is reproducible under deterministic controls and context-string settings.
- Helps enforce conformance for algorithm/parameter-set handling in EVP_PKEY paths.

### Risks / Fragility
- Extremely long hex payloads are prone to truncation, line-wrap, or copy corruption.
- Chunk-boundary partial records can mislead manual inspection.
- `FIPSversion` gate can cause silent test exclusion on older builds, masking regressions.
- Deterministic mode + context controls are strict; parser/control mismatches could fail vectors even if core signing works.

### Study Notes
- The repeating field template indicates auto-generated vector blocks.
- For understanding behavior, focus on **field semantics** (`Ctrl`, `PrivateKeyRaw`, `Sign-Message`, `Input`, `Output`) rather than raw hex body.
- Verify in full-file context that each vector record is complete and properly delimited before drawing conclusions about failures.
