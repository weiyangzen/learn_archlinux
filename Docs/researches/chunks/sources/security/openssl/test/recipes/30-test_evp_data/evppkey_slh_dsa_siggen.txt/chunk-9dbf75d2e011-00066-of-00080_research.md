## CHUNK: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (partial view)

### Purpose
This chunk is a dense block of **SLH-DSA signature-generation test vectors** for OpenSSL EVP tests. It defines private keys, inputs, controls, and expected signatures (`Output`) for multiple parameter sets (mainly `SLH-DSA-SHA2-128s`, then `SLH-DSA-SHA2-192s` appears near the end).

### Important Symbols / Configuration Seen
- `PrivateKeyRaw = <case-id>:<alg-name>:<hex-key>`
- `Sign-Message = <alg-name>:<case-id>`
- `Input = <hex message>`
- `Output = <hex signature>`
- `Ctrl = hextest-entropy:<hex>`: fixed entropy injection for reproducible randomized signing.
- `Ctrl = deterministic:0`: explicitly non-deterministic signing mode.
- `Ctrl = message-encoding:{0|1}`: toggles message encoding behavior.
- `Ctrl = hexcontext-string:<hex or empty>`: optional context string used when encoding is enabled.
- `FIPSversion = >=3.5.0`: version-gated execution.
- `Extended-Test = 1`: marks these as extended vectors.

### Dependencies
- Depends on OpenSSL EVP test recipe parsing and sign operation plumbing (data-driven recipe execution).
- Depends on SLH-DSA implementation availability for named parameter sets.
- Depends on FIPS/provider version gating (`>=3.5.0`) to decide eligibility.
- Depends on test entropy control path (`hextest-entropy`) to stabilize randomized signatures.

### Integration Role
- Provides **golden expected signatures** to validate SLH-DSA sign output under specific controls.
- Exercises combinations of:
  - different key instances/case IDs,
  - short and long messages,
  - encoded vs non-encoded message paths,
  - empty/non-empty context strings,
  - multiple security levels (`128s`, `192s`).

### Risks / Fragility
- Very high-volume hex data is easy to corrupt with minor formatting mistakes.
- Chunk starts/ends mid-stream, so edits here risk breaking adjacent vectors.
- `deterministic:0` requires entropy override to remain reproducible; any entropy-handling change can invalidate outputs.
- Version gating may hide regressions if environments run older FIPS/provider builds.

### Study Notes
- This segment looks like a **conformance-style corpus**, not hand-authored logic.
- To understand failures, trace per-case tuple:
  `PrivateKeyRaw` + `Ctrl` set + `Input` -> expected `Output`.
- Pay attention to transitions where:
  - `message-encoding` flips (`0` vs `1`),
  - `hexcontext-string` is empty vs populated,
  - algorithm family switches from `SLH-DSA-SHA2-128s` to `...-192s`.
