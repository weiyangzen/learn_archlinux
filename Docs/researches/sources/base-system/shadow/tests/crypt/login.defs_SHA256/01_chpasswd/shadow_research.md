# Research: sources/base-system/shadow/tests/crypt/login.defs_SHA256/01_chpasswd/shadow

Source group: `group-005158-2a4ac1069bc0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/crypt/login.defs_SHA256/01_chpasswd/shadow`

**Purpose**
- Test fixture for a `shadow` database used in a `chpasswd` crypt test under a `login.defs_SHA256` scenario.
- Provides baseline account entries plus tokenized values that the test harness can substitute/verify.

**Important symbols / configuration**
- `root:$1$...`: root has an existing MD5-style hash (`$1$`), useful as a control/reference row.
- `nobody:@PASS_SHA256 test@:@TODAY@:0:99999:7:::`:
  - `@PASS_SHA256 test@` appears to be a placeholder for an expected SHA-256 hash output.
  - `@TODAY@` appears to be a placeholder for current day count in shadow format.
- Service/system users mostly use `*` or `!` in password field, indicating locked/non-login semantics for fixture realism.
- Aging fields are consistently set (`0:99999:7`) across entries, minimizing unrelated variance in test behavior.

**Dependencies**
- Depends on shadow-utils test harness/token substitution logic for placeholders like `@PASS_SHA256 ...@` and `@TODAY@`.
- Depends on `chpasswd` behavior and crypt algorithm selection configured by the surrounding test (`login.defs_SHA256`).

**Integration role**
- Acts as an input/expected-state artifact in crypt algorithm validation.
- Likely used to confirm that `chpasswd` produces SHA-256-compatible password storage while preserving other account records.

**Risks / fragility**
- Placeholder expansion failures would invalidate the fixture (`@PASS_SHA256...@`, `@TODAY@` left literal).
- Mixed hash algorithms in one fixture (MD5 for root, SHA256 token for nobody) can confuse interpretation if test assertions are not account-specific.
- Day-based token (`@TODAY@`) can cause nondeterminism if not consistently normalized by test tooling.

**Study notes**
- For review, focus assertions on the `nobody` line, not `root`.
- Verify exactly how placeholder syntax is parsed (`@...@`) in this test suite before changing fixture text.
- Cross-check expected hash prefix for SHA-256 in final rendered output (typically `$5$`) when tracing failures.

