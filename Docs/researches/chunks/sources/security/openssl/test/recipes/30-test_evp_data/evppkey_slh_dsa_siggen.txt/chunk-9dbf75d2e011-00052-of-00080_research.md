## CHUNK Notes — `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (partial view)

### Purpose
- This chunk is test-vector data for **SLH-DSA signature generation** in OpenSSL’s EVP data test framework.
- It encodes large ACVP-style known-answer vectors for `SLH-DSA-SHAKE-256f`, including message input and expected signature output.

### Important Symbols / Configuration Seen
- `Ctrl = hextest-entropy:<hex>`: per-case entropy control for reproducible randomized signing behavior in test mode.
- `Ctrl = deterministic:0`: explicitly marks non-deterministic signing mode (with controlled entropy input).
- `Ctrl = message-encoding:1`: indicates how `Input` should be interpreted by the harness.
- `Ctrl = hexcontext-string:<hex>`: context/domain-separation input for the signature operation.
- `PrivateKeyRaw = <case_id>:SLH-DSA-SHAKE-256f:<hex>`: raw private key material per vector (`..._411`, `..._412` visible).
- `FIPSversion = >=3.5.0`: version gate for running these vectors.
- `Sign-Message = SLH-DSA-SHAKE-256f:<case_id>`
- `Extended-Test = 1`
- `Input = <very long hex message>`
- `Output = <very long expected signature>`

### Dependencies
- Depends on OpenSSL EVP test-data parser semantics (`Ctrl`, `Input`, `Output`, key labels).
- Depends on SLH-DSA implementation availability in the provider stack and FIPS version compatibility (`>=3.5.0`).
- Depends on test harness support for huge hex payloads and controlled entropy injection.

### Integration Role
- Serves as high-volume conformance vectors in the `30-test_evp_data` recipe path.
- Validates that OpenSSL’s SLH-DSA-SHAKE-256f signing path produces exact expected signatures under controlled randomness/context settings.

### Risks / Maintenance Concerns
- Extremely large hex blobs are fragile: single-character corruption will invalidate vectors.
- Partial/chunked handling is risky: this chunk starts/ends across record boundaries, so local edits can accidentally break adjacent cases.
- Multiple `Ctrl` fields must stay aligned to the intended test case; mis-ordering silently changes test meaning.
- Version gating can hide regressions if CI/runtime versions differ from vector expectations.

### Study Notes
- This slice includes transition from one prior vector tail into full records around `SLH_DSA_SHAKE_256f_411` and `..._412`, then onward.
- Record pattern is consistent and repeatable: `Ctrl* -> PrivateKeyRaw -> FIPSversion -> Sign-Message -> Extended-Test -> Input -> Output`.
- `Extended-Test = 1` and message/signature lengths here are stress-level vectors, not minimal sanity checks.
