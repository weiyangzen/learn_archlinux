# Research: sources/base-system/shadow/tests/failures/pwck/09_pwck_create_shadow_entry_time_0/data/shadow

Source group: `group-005434-3e428468b5b6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/failures/pwck/09_pwck_create_shadow_entry_time_0/data/shadow`

**Purpose**
- Test fixture for a `pwck` failure/regression scenario (`09_pwck_create_shadow_entry_time_0`).
- Represents an `/etc/shadow`-style dataset with mostly normal system accounts plus crafted edge cases.

**Important symbols / configuration**
- Shadow format used: `login:passwd:lastchg:min:max:warn:inactive:expire:flag`.
- `root` uses a real hash string (`$1$...` = MD5-crypt style), with normal aging values (`12991:0:99999:7`).
- Many system users (`daemon`, `bin`, etc.) use `*` in password field (login disabled).
- `foo:!` indicates locked password.
- `bar:x::0:99999:7:::` is the standout case:
  - password field is literal `x` (unusual in shadow; often seen in `/etc/passwd`),
  - `lastchg` is empty (field 3 missing).

**Dependencies**
- Consumed by shadow-utils test harness, specifically `pwck`.
- Likely paired with companion fixture files (e.g., `passwd`, maybe `group`) in the same test directory, though not provided here.

**Integration role**
- Provides input data intended to trigger `pwck` behavior around creating/fixing shadow metadata when time/aging fields are missing or invalid.
- Path naming suggests focus on creating a shadow entry or setting `lastchg` to `0` in a corner case.

**Risks / edge cases represented**
- Empty `lastchg` may be parsed differently across implementations.
- Literal `x` in shadow password field may expose parser/validator assumptions.
- Mix of `*`, `!`, and hashed passwords tests handling of valid-but-varied lock/auth states.
- Use of MD5 hash is weak cryptographically, but here it is test data, not production policy.

**Study notes**
- Verify expected output for this test case to confirm what `pwck` should normalize (`bar` entry is likely the trigger).
- Cross-check with the corresponding `passwd` fixture to see whether `bar` exists there and whether shadow entry creation vs. correction is under test.
- If researching regressions, inspect parser logic for empty numeric aging fields and defaulting to `0`.

