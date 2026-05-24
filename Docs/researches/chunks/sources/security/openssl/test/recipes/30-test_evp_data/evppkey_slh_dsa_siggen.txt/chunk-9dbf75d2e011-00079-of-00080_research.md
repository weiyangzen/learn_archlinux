## `evppkey_slh_dsa_siggen.txt` (chunk `...00079-of-00080`)

### Purpose
This chunk is a large block of **EVP signature-generation test vectors** for **SLH-DSA SHAKE-256s** in OpenSSL’s EVP test-data format.  
It appears to include the tail of one case, then full cases keyed as:
- `SLH_DSA_SHAKE_256s_620`
- `SLH_DSA_SHAKE_256s_621`
- `SLH_DSA_SHAKE_256s_622`

### Important symbols / configuration
- `PrivateKeyRaw = <name>:SLH-DSA-SHAKE-256s:<hex>`
- `Sign-Message = SLH-DSA-SHAKE-256s:<name>`
- `Input = <hex>` (message bytes)
- `Output = <hex>` (expected signature bytes)
- `Ctrl = hextest-entropy:<hex>` (injects deterministic entropy source for reproducible randomized signing tests)
- `Ctrl = deterministic:0` (tests randomized signing mode, not deterministic mode)
- `Ctrl = message-encoding:0` (explicit message handling mode for signer test path)
- `FIPSversion = >=3.5.0` (gates these vectors to newer FIPS/provider behavior)
- `Extended-Test = 1` (marks as extended/large test data)

### Dependencies
- OpenSSL EVP test harness/parser for recipe data files.
- SLH-DSA algorithm support in the provider used by the tests.
- Entropy-control hooks used by `hextest-entropy` control lines.
- FIPS/provider version gating logic honoring `FIPSversion`.

### Integration role
This data validates that EVP signing for SLH-DSA SHAKE-256s produces exact expected outputs under controlled entropy, across many large vectors. It is part of regression/KAT-style coverage for post-quantum signature integration in EVP/provider layers.

### Risks / maintenance concerns
- Extremely large hex payloads are fragile: one-byte edit breaks vector validity.
- Parser-format sensitivity (`key = value`, ordering, control lines) can cause false failures.
- Version gating (`>=3.5.0`) can hide failures on older builds if not noticed.
- Randomized mode (`deterministic:0`) relies on correct entropy injection; if harness behavior changes, expected signatures may drift.

### Study notes
- This file is data-driven, not algorithm logic; debug failures by mapping failing vector name (`..._620`, `_621`, `_622`) to EVP/provider code paths.
- `hextest-entropy` + `deterministic:0` is key to understanding “randomized but reproducible” expectations.
- Because this is chunked content, case boundaries should be rechecked in the full file if editing.
