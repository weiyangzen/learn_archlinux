## CHUNK Notes: `evppkey_slh_dsa_siggen.txt` (chunk-9dbf75d2e011-00014-of-00080)

**Purpose**
- This chunk is a data-driven EVP signing test vector block for `SLH-DSA-SHA2-128f`, with fixed expected signatures (`Output`) for known private keys and messages.
- The opening of the chunk is mid-stream hex, indicating a partial cut through a prior vector; complete structured entries visible here are for IDs `_115` through `_119`.

**Important Symbols / Configuration**
- `Ctrl = deterministic:1`: signatures are expected to be reproducible byte-for-byte.
- `Ctrl = message-encoding:{0|1}`: exercises at least two message-encoding modes.
- `Ctrl = hexcontext-string:` appears with an empty context in the `message-encoding:1` case.
- `PrivateKeyRaw = <name>:SLH-DSA-SHA2-128f:<hex>`: per-test key material.
- `FIPSversion = >=3.5.0`: test execution is gated on FIPS provider version.
- `Sign-Message = SLH-DSA-SHA2-128f:<key-id>` binds operation to algorithm/key alias.
- `Extended-Test = 1` appears on later cases, likely marking heavier/expanded coverage.
- `Input`/`Output` are very large hex payloads (long-message signing and full signature comparison).

**Dependencies**
- Requires EVP_PKEY SLH-DSA support in OpenSSL test runtime.
- Requires parser support for these directives/fields in the EVP test harness.
- Requires a FIPS-capable build/runtime meeting `>=3.5.0` for gated cases.

**Integration Role**
- This file segment contributes deterministic regression vectors to recipe `30-test_evp_data`, ensuring SLH-DSA sign generation is stable across provider/runtime changes.
- It validates both parameter handling (controls, key selection, FIPS gating) and exact signature output generation.

**Risks**
- Very brittle-by-design: any behavioral drift in deterministic signing path or encoding handling will fail exact-output checks.
- Large inline hex vectors are easy to corrupt via wrapping/whitespace edits and hard to review manually.
- FIPS-version gating can hide failures in non-FIPS or older-FIPS CI lanes if matrix coverage is incomplete.

**Study Notes**
- Focus review on transitions between control flags and their paired expected outputs (`message-encoding:1` vs `0`).
- Confirm each `Sign-Message` key alias maps to the matching `PrivateKeyRaw` declaration.
- Because this is a chunked partial view, verify boundary integrity with adjacent chunks before making structural conclusions about ordering/completeness.
