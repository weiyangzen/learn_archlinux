# Research: sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_87_wycheproof_verify.txt

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_87_wycheproof_verify.txt`
Chunk count: 3

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_87_wycheproof_verify.txt/chunk-8f12b1c82ae0-00001-of-00003_research.md` |
| 2 | 262144-524288 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_87_wycheproof_verify.txt/chunk-8f12b1c82ae0-00002-of-00003_research.md` |
| 3 | 524288-771500 | `Docs/researches/chunks/sources/security/openssl/test/recipes/30-test_evp_data/evppkey_ml_dsa_87_wycheproof_verify.txt/chunk-8f12b1c82ae0-00003-of-00003_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-8f12b1c82ae0-00001-of-00003`

## `evppkey_ml_dsa_87_wycheproof_verify.txt` (chunk `00001/00003`)

### Purpose
Wycheproof-derived verification vectors for **ML-DSA-87** in OpenSSL EVP tests.  
This chunk focuses on `Verify-Message-Public` behavior under valid, malformed, and boundary-condition signatures/context values.

### Important symbols / configuration
- `PublicKeyRaw = ML_DSA_87_1:ML-DSA-87:<hex...>`  
  Defines a reusable public key fixture.
- `FIPSversion = >=3.5.0`  
  Gates these tests to FIPS-capable builds/new-enough provider behavior.
- `Verify-Message-Public = ML-DSA-87:ML_DSA_87_1`  
  Operation under test: verify message signature with named algorithm + key alias.
- `Input = <hex>`  
  Message bytes (often `"Hello world"` or crafted values).
- `Output = <hex>`  
  Signature bytes (valid or intentionally corrupted).
- `Ctrl = message-encoding:1`, `Ctrl = deterministic:1`  
  Verifier control params expected by EVP test harness.
- `Ctrl = hexcontext-string:<hex>`  
  Context string tests (empty, normal, max-ish, too long).
- `Result = VERIFY_ERROR` / `Result = PKEY_CTRL_ERROR`  
  Explicit expected failures; absence of `Result` indicates expected success.

### What this chunk covers
- Baseline valid signature.
- Context handling:
  - Empty context and non-empty context.
  - Longest accepted context.
  - Too-long context expected `PKEY_CTRL_ERROR`.
- Signature structure robustness:
  - Truncated/extended signature length failures.
  - Bit flips in `c_tilde`, `z[i]`, hints, and final byte -> `VERIFY_ERROR`.
- Hint encoding/pathology tests:
  - Reordered hints, repeated hints, too many hints, non-zero padding.
  - Cases framed as overflow-adjacent malformed inputs should fail safely.
- Iteration-behavior vectors:
  - “signature that takes N iteration(s)” (N=1..5 in this chunk) appear to be valid acceptance cases.

### Dependencies and integration role
- Depends on OpenSSL EVP test parser/runner semantics for `Ctrl`, `Result`, and hex fixtures.
- Depends on ML-DSA-87 implementation/provider and FIPS policy gating.
- Integrated into `test/recipes/30-test_evp_data` to enforce:
  - Correct accept/reject decisions for ML-DSA verify.
  - Defensive handling of malformed signatures and boundary inputs.
  - Regression protection against parser/verifier memory-safety issues.

### Risks / review points
- Very large inline hex blobs are hard to audit manually; accidental copy/edit errors are easy.
- Expected error class (`VERIFY_ERROR` vs `PKEY_CTRL_ERROR`) is part of contract; changes can break test intent.
- Overflow-themed cases are security-sensitive; ensure failures remain non-crashing and deterministic.
- This is only chunk 1/3; full coverage conclusions require remaining chunks.

### Study notes
- The file uses declarative, case-by-case EVP test DSL rather than executable code.
- To analyze quickly, treat each numbered block as: preconditions (`FIPSversion`), operation, inputs, controls, expected result.
- Use this file as a map of ML-DSA verify edge cases (especially context and hint encoding rules).

### Chunk 2: `chunk-8f12b1c82ae0-00002-of-00003`

### CHUNK Notes — `evppkey_ml_dsa_87_wycheproof_verify.txt` (chunk-8f12b1c82ae0-00002-of-00003)

**Purpose**
- This chunk is a large middle section of ML-DSA-87 EVP test vectors for OpenSSL’s data-driven EVP test harness.
- It encodes message/signature verification cases, especially stressing rejection-sampling and boundary behaviors in deterministic ML-DSA signing/verification flows.

**Important symbols/configuration seen**
- `FIPSversion = >=3.5.0`: gates vectors to FIPS-capable builds/new enough provider behavior.
- `Verify-Message-Public = ML-DSA-87:ML_DSA_87_1`: verifies signatures against a named public key alias (`ML_DSA_87_1`).
- `Input = ...`: message bytes (hex).
- `Output = ...`: signature bytes (hex) expected to verify.
- `Ctrl = message-encoding:1`: explicit message encoding mode for parser/operation setup.
- `Ctrl = deterministic:1`: deterministic mode flag; comments indicate deterministic internal paths are being exercised.
- Commented case labels like:
  - `# <n> signature that takes <k> iteration(s)` (k grows from ~6 up through ~31 in this chunk).
  - `sample_in_ball requires <m> SHAKE blocks`.
  - `z_max below the limit` / `z_max above the limit`.

**Dependencies**
- OpenSSL EVP test parser/runner (`evp_test` recipe machinery) must understand `Verify-Message-Public`, `Ctrl`, and hex payload fields.
- ML-DSA implementation/provider path (including FIPS provider behavior for version threshold).
- External key/material definitions for alias `ML_DSA_87_1` (defined elsewhere in the same test corpus).

**Integration role**
- This chunk provides deep coverage of “hard-to-hit” deterministic paths (many rejection iterations, SHAKE byte/block usage, boundary values).
- It complements normal success/failure vectors by targeting algorithmic corner behavior that is easy to regress in optimized/refactored implementations.

**Risks / fragility**
- Very large hex payloads are parser-fragile (line-wrap/copy/edit corruption risk).
- Chunk begins/ends mid-stream relative to the full file, so standalone interpretation is partial.
- Version gate (`>=3.5.0`) can hide failures on older environments if not noticed.
- Deterministic/rejection-path vectors are highly sensitive to implementation details; subtle provider changes can break expected outputs.

**Study notes**
- Track progression of `iteration(s)` comments; they signal intentionally increasing rejection-sampling difficulty.
- Treat `sample_in_ball` and `z_max` entries as boundary-condition anchors when debugging ML-DSA verification mismatches.
- When triaging failures, first confirm the exact key alias resolution, control flags, and provider/FIPS version gating before blaming core math.

### Chunk 3: `chunk-8f12b1c82ae0-00003-of-00003`

## `evppkey_ml_dsa_87_wycheproof_verify.txt` (chunk `00003/00003`)
### Purpose
This tail chunk is a **data-driven EVP test vector set** for ML-DSA-87 verification in OpenSSL’s `evp_test` framework. It focuses on high-stress, boundary, malformed-key, and parser/decoder edge cases (labeled `56`–`76` here).

### Important symbols / configuration
- `FIPSversion = >=3.5.0`  
  Gates these vectors to FIPS-capable versions where ML-DSA behavior is expected.
- `Verify-Message-Public = ML-DSA-87:<key-id>`  
  Runs signature verification with a named public key fixture.
- `Input = ...`, `Output = ...`  
  Message and signature hex payloads.
- `Ctrl = message-encoding:1`, `Ctrl = deterministic:1`  
  Per-test controls affecting how data is interpreted/verified.
- `KeyFromData = ML-DSA-87` + `Ctrl = hexpub:...` + `Result = KEY_FROMDATA_ERROR`  
  Explicit negative tests for malformed public key import (short/long pubkey).
- `PublicKeyRaw = <id>:ML-DSA-87:<hex>`  
  Defines reusable public-key fixtures (`ML_DSA_87_4` … `ML_DSA_87_13`) used by later verify tests.

### Dependencies
- OpenSSL `evp_test` parser/runner and recipe harness (`30-test_evp_data`).
- ML-DSA-87 implementation in provider/FIPS path.
- Key decode/import paths (`KeyFromData`, `PublicKeyRaw`) and signature verify path.

### Integration role
- Extends verification coverage beyond normal known-answer tests into **algorithm-internal boundary triggers** (comments mention `rej_ntt_poly`, `expand_a`, `expand_s`, `power_2_round`, etc.).
- Validates **key handling robustness** (reject malformed sizes, process unusual raw public keys).
- Provides chained fixtures where one case defines keys consumed by subsequent cases.

### Risks / fragility
- Very large hex blobs make manual review difficult and increase copy/edit error risk.
- Subtle directive misuse (`Ctrl`, key-id reuse) can silently invalidate intent.
- Version gating may skip these tests in some environments, reducing effective coverage.
- Comments imply internal edge conditions; without generator metadata, traceability is limited.

### Study notes
- Treat this file as declarative test DSL, not standalone code.
- Follow test flow as: define/import key (`PublicKeyRaw`/`KeyFromData`) -> run `Verify-Message-Public`.
- `Result = KEY_FROMDATA_ERROR` is explicit expected failure for import; many other edge-labeled verify cases appear intended to succeed unless a `Result` override says otherwise.
- Key IDs are sequentially introduced and then reused; preserve ordering when editing.
