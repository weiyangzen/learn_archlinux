## Chunk Notes: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (chunk-9dbf75d2e011-00065-of-00080)

### Purpose
This chunk is test-vector data for EVP PKEY SLH-DSA signature generation tests (not implementation code).  
It appears to provide known-answer-style cases for `SLH-DSA-SHAKE-256f` with fixed entropy/control settings.

### Important Symbols / Configuration Seen
- `Ctrl = hextest-entropy:<hex>`  
  - Injects fixed entropy bytes for reproducible randomized signing paths.
- `Ctrl = deterministic:0`  
  - Explicitly tests non-deterministic signing mode.
- `Ctrl = message-encoding:0`  
  - Uses one specific message encoding mode (exact semantics defined elsewhere in test framework/docs).
- `PrivateKeyRaw = SLH_DSA_SHAKE_256f_<id>:SLH-DSA-SHAKE-256f:<hex>`
  - Raw private key material tagged by vector id (`467`, `468` in this chunk).
- `FIPSversion = >=3.5.0`
  - Gates these vectors to FIPS provider/runtime versions at or above 3.5.0.
- `Sign-Message = SLH-DSA-SHAKE-256f:<vector-id>`
- `Extended-Test = 1`
  - Marks the case as part of extended/long-running coverage.
- `Input = <hex message>`
- `Output = <hex signature>`

### Dependencies
- OpenSSL EVP test harness that parses `evp_test`-style key/value vector files.
- SLH-DSA algorithm support in the provider under test (including FIPS path where enabled).
- Recipe wiring under `30-test_evp_data` that loads this vector file.

### Integration Role
- Provides regression and conformance coverage for SLH-DSA signature generation in EVP.
- Ensures that, given fixed entropy + key + input, generated signatures match expected output.
- Acts as a data-driven guardrail for provider changes, especially around new FIPS-version-gated behavior.

### Risks / Fragility
- Extremely large hex payloads are easy to corrupt (copy/paste truncation, single-char edits, newline issues).
- Because `deterministic:0`, correctness depends on proper entropy injection; test harness mis-handling can cause false failures.
- Version gating (`FIPSversion >=3.5.0`) can hide failures if environment/version selection is misconfigured.
- Large extended vectors can increase CI runtime and memory pressure.

### Study Notes
- This chunk is a partial view; it starts mid-stream in a large hex block, so full case boundaries before the first shown `Ctrl` are not visible.
- Two complete vector blocks are visible (`..._467`, `..._468`), with drastically different input sizes (`468` uses `Input = 06`).
- Useful follow-up is to inspect adjacent chunks for parser expectations and any comments defining `message-encoding` semantics.
