## CHUNK: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_slh_dsa_siggen.txt` (`chunk-9dbf75d2e011-00070-of-00080`)

### Purpose
This chunk is part of OpenSSL EVP test-vector data for **SLH-DSA signature generation** (`siggen`).  
It encodes known-answer-style signing cases: given key + controls + input message, the produced signature must match `Output`.

### Important symbols / structure seen
Each test case follows a repeated stanza pattern:
- `Ctrl = hextest-entropy:<hex>`
- `Ctrl = deterministic:0`
- `Ctrl = message-encoding:1`
- `Ctrl = hexcontext-string:<hex or empty>`
- `PrivateKeyRaw = <case-id>:<alg-name>:<raw-key-hex>`
- `FIPSversion = >=3.5.0`
- `Sign-Message = <alg-name>:<case-id>`
- `Extended-Test = 1`
- `Input = <hex message>`
- `Output = <hex signature>`

Observed algorithm/case families in this chunk:
- `SLH-DSA-SHAKE-128s` (e.g., `_529`..`_532`)
- `SLH-DSA-SHAKE-192s` (e.g., `_545`..`_548`)

### Configuration and behavior cues
- `FIPSversion >=3.5.0` gates execution to newer FIPS-capable builds.
- `deterministic:0` indicates non-deterministic signing mode, but fixed `hextest-entropy` likely makes results reproducible for tests.
- `hexcontext-string` exercises context-binding paths (including long and empty contexts).
- `Extended-Test = 1` signals heavy/edge-style vector coverage (very large hex inputs/outputs).

### Dependencies
- Consumed by OpenSSL EVP test recipe infrastructure (`30-test_evp_data` suite).
- Depends on EVP_PKEY/provider support for SLH-DSA SHAKE parameter sets.
- Depends on parser support for `Ctrl`, `PrivateKeyRaw`, `Sign-Message`, `Input`, `Output` fields.

### Integration role
- Regression safety net for SLH-DSA sign path correctness in EVP/provider layers.
- Validates algorithm variants (128s, 192s here), context handling, entropy handling, and long-message behavior.
- Enforces FIPS-conditional expectations for supported versions.

### Risks / maintenance concerns
- Data is huge and opaque; manual edits are high-risk (single hex corruption breaks cases).
- Chunk boundaries are mid-stream; this excerpt starts/ends within surrounding records, so local reading can miss full-case context.
- Version gate (`>=3.5.0`) can silently skip on older environments, masking regressions.
- Runtime/perf impact from large vectors may increase CI cost/flakiness if entropy/control handling regresses.

### Study notes
- Treat this file as machine-generated canonical vectors; avoid manual mutation.
- For semantics of each control field, cross-read EVP test parser/runner code.
- Verify corresponding verify-side vectors (`sigver`) when investigating sign/verify mismatches.

