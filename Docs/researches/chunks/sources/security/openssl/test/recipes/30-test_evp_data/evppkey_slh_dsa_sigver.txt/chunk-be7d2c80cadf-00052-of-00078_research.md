### `evppkey_slh_dsa_sigver.txt` (chunk-be7d2c80cadf-00052-of-00078)

- **Purpose**
  - This chunk is part of SLH-DSA signature verification vectors for `SLH-DSA-SHA2-192s` in OpenSSL EVP tests.
  - It is mainly negative testing (tampered signatures) plus one visible positive case marker (`_286`).

- **Important symbols / configuration fields**
  - `PublicKeyRaw = <alias>:SLH-DSA-SHA2-192s:<hex>` defines named public keys.
  - `FIPSversion = >=3.5.0` gates execution to OpenSSL/FIPS versions that include this behavior.
  - `Verify-Message-Public = SLH-DSA-SHA2-192s:<alias>` binds algorithm + key alias for verification.
  - `Input` / `Output` are very large hex payloads (vector bodies).
  - `Ctrl = hextest-entropy`, `Ctrl = message-encoding:1`, `Ctrl = hexcontext-string` provide per-case harness controls.
  - `Result = VERIFY_ERROR` explicitly marks expected verification failure.

- **What this chunk specifically covers**
  - `_284`: `# modified signature - R` → `VERIFY_ERROR`.
  - `_285`: `# modified signature - SIGFORS` → `VERIFY_ERROR`.
  - `_286`: `# valid signature and message - signature should verify successfully` (no explicit `VERIFY_ERROR` line in this block; inferred expected success by pattern/comment).
  - `_287`: `# modified signature - SIGHT` → `VERIFY_ERROR`.
  - `_288`: `# modified signature - SIGFORS` → `VERIFY_ERROR`.
  - `_289`: `# modified signature - R` → `VERIFY_ERROR`.

- **Dependencies and integration role**
  - Consumed by OpenSSL’s `evp_test` recipe pipeline (`test/recipes/30-test_evp_data`).
  - Exercises SLH-DSA verification path under FIPS constraints.
  - Acts as regression coverage for tamper detection across different internal signature subparts (`R`, `SIGFORS`, `SIGHT`).

- **Risks / maintenance concerns**
  - Extremely long hex lines are fragile to manual edits and hard to review diffs.
  - Mixed explicit-fail vs implicit-success style can cause misreads when extending cases.
  - As a chunked view, start/end context is incomplete (starts after prior case tail, ends as `_290` begins).

- **Study notes**
  - Treat this as structured corpus data, not algorithm logic.
  - For deeper understanding, inspect `evp_test` parser semantics for `Verify-Message-Public`, `Ctrl` keys, and default expected-success behavior when `Result` is absent.
