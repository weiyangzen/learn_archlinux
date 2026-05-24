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
