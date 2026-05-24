# Research: sources/base-system/shadow/tests/cktools/pwck/07_pwck_missing_field_shadow_add/data/shadow

Source group: `group-004958-c1157b6215ca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/cktools/pwck/07_pwck_missing_field_shadow_add/data/shadow`

### Purpose
Test fixture for `pwck` behavior in scenario `07_pwck_missing_field_shadow_add`.  
It provides a synthetic `/etc/shadow`-style dataset where one account (`foo`) has an anomalous password field (`x`) to trigger validation/fix logic tied to “missing field” handling.

### Important Symbols / Configuration
- Colon-separated shadow records: `login:passwd:lastchg:min:max:warn:inactive:expire:flag`.
- System accounts (`daemon`, `bin`, etc.) use `*` in password field (locked/no password auth).
- `root` has a hashed password (`$1$...` MD5-crypt format), representing a normal populated hash field.
- `foo:x:@TODAY@:0:99999:7:::` is the key test line:
  - `x` in shadow password field is atypical for shadow (commonly seen in `/etc/passwd`), likely intentional for test.
  - `@TODAY@` is a placeholder token likely substituted by test tooling at runtime.

### Dependencies
- Consumed by shadow test harness under `tests/cktools/pwck/...`.
- Depends on fixture preprocessing/substitution support for `@TODAY@`.
- Semantics depend on `pwck` parser/check rules for shadow entries and repair/addition behavior.

### Integration Role
- Acts as input data for a focused regression/behavior test of `pwck`.
- Valid baseline entries reduce noise so the `foo` anomaly isolates the targeted check/fix path.
- Likely paired with expected output/assertions elsewhere in the same test case directory.

### Risks / Edge Cases
- If `@TODAY@` substitution fails, test may fail for unrelated date-format reasons.
- Interpretation of `x` may vary if parser behavior changes across versions/build options.
- Real hash algorithms vary; use of `$1$` (legacy MD5-crypt) may be irrelevant to this case but can confuse reviewers if mistaken as security guidance.

### Study Notes
- Confirm companion files in this test case (expected diagnostics/fixed file) to see exact intended `pwck` remediation.
- Verify how the harness defines “missing field” for this scenario, since field count appears structurally complete; issue is likely semantic content, not delimiter count.

