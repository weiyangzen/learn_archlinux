# Research: sources/base-system/shadow/tests/chage/25_chage_interactive/data/shadow

Source group: `group-004622-ed8d1beae7c4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/chage/25_chage_interactive/data/shadow`

**Purpose**
- Fixture `shadow` database for `chage` interactive test case `25_chage_interactive`.
- Provides controlled account-aging states so the test can verify how `chage` reads, edits, and writes aging fields.

**Important symbols / configuration**
- Standard `/etc/shadow` 9-field layout per line:  
  `login:passwd:lastchg:min:max:warn:inactive:expire:reserved`
- Key crafted test users:
- `myuser1`: tight policy (`min=13`, `max=14`, `warn=9`, `inactive=35`, `expire=15548`) to exercise non-default aging behavior.
- `myuser2`: near-default long max age (`min=1`, `max=99996`, `warn=5`) with empty inactive/expire.
- `myuser3` / `myuser4`: explicit `expire=0` and `expire=1` edge values.
- `myuser5` / `myuser6` / `myuser7`: explicit `inactive=0/1` combinations to test boundary handling.
- Most system users use `*` or `!` password markers and default-like aging (`0:99999:7`), acting as baseline noise realism.

**Dependencies**
- Consumed by shadow test harness for `chage` (likely alongside matching `passwd` fixture and expected outputs in the same test tree).
- Semantics depend on shadow-utils parsing rules for empty fields, `0`, `1`, and large numeric day counters.

**Integration role**
- Acts as input state before interactive `chage` operations.
- Enables assertions on field preservation vs mutation, especially around ambiguous/edge values (`""` vs `0` vs `1` in `inactive`/`expire`).

**Risks / pitfalls**
- Easy to misread field positions; off-by-one field interpretation would invalidate test conclusions.
- `0`/empty differences are subtle but behavior-critical.
- Contains real hash-like strings; in research/use, treat strictly as test fixtures, not credentials.

**Study notes**
- Map each `myuser*` to expected prompts/output transitions in the corresponding test script.
- Track whether interactive writes normalize values (e.g., keep empty empty, preserve `0`, etc.).
- Compare against other `chage` test fixtures to infer intended canonical formatting rules.

