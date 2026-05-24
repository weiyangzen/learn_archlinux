# Research: sources/base-system/shadow/tests/cktools/pwck/05_pwck_missing_field_passwd_keep/data/shadow

Source group: `group-004953-44fe13e2b5bd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/cktools/pwck/05_pwck_missing_field_passwd_keep/data/shadow`

**Purpose**
- Test fixture for `pwck`-related checks in the shadow suite.
- Provides a minimal `/etc/shadow`-style dataset to pair with this case (`05_pwck_missing_field_passwd_keep`), likely validating behavior when `/etc/passwd` is malformed while shadow entries are preserved.

**Important symbols / configuration**
- Format follows shadow fields: `login:passwd:lastchg:min:max:warn:inactive:expire:flag`.
- `root` has a real hash:  
  - `passwd` = `$1$...` (MD5-crypt style hash marker).
  - `lastchg=12991`, `min=0`, `max=99999`, `warn=7`.
- System accounts (`daemon`, `bin`, `sys`, etc.) use `*` in password field (disabled/non-login style).
- All listed non-root accounts share consistent aging values: `12977:0:99999:7:::`.
- Empty trailing fields (`inactive`, `expire`, `flag`) are intentionally present as empty (`:::`), preserving full field count.

**Dependencies**
- Consumed by shadow test harness under `tests/cktools/pwck/...`.
- Semantically depends on a companion `passwd` fixture in the same test case directory.
- Interpreted by `pwck` logic expecting strict shadow field structure.

**Integration role**
- Acts as controlled input for a negative/edge test focused on passwd-file field issues, while keeping shadow data structurally valid.
- Helps isolate whether `pwck` reports/fixes passwd problems without incorrectly modifying valid shadow entries.

**Risks / edge considerations**
- If test tooling rewrites delimiters or trims trailing empty fields, parser behavior could change.
- MD5 hash marker (`$1$`) is legacy; fine for fixture realism, but should not be treated as current security guidance.
- No malformed shadow line exists here; any failure likely originates in paired passwd fixture or test expectations.

**Study notes**
- Verify expected assertion for “keep” behavior: whether output/check confirms no shadow mutation.
- Cross-check this file against sibling test cases (`missing_field_*`) to understand what dimension changes per case (shadow vs passwd vs both).
- Confirm parser expectations around exact field count and preservation of empty optional columns.

