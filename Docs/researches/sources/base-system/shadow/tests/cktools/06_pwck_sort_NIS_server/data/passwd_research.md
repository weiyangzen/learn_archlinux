# Research: sources/base-system/shadow/tests/cktools/06_pwck_sort_NIS_server/data/passwd

Source group: `group-004844-103abd259b92`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/tests/cktools/06_pwck_sort_NIS_server/data/passwd`

**Purpose**
- Test fixture for `pwck` behavior with `passwd` entries that mix local accounts and NIS compatibility (`+...`) records.
- Likely used by test `06_pwck_sort_NIS_server` to validate ordering/checking logic when NIS server-style entries are present.

**Important symbols/configuration**
- Standard `/etc/passwd` 7-field records for many system users.
- NIS compat markers:
  - `+miquels::::::` (import specific NIS user).
  - `+:*:::::/etc/NoShell` (import all NIS users with overrides, especially shell).
- Edge-case local entries:
  - `tester:*:299:10:Just a test account:/tmp:` has empty shell field.
  - `foo:x:1000:1000:::/bin/false` has empty GECOS and home directory.
  - `miquels:1234567890123:101:10:...` stores a non-`x` password field directly in `passwd` (deliberate anomaly for checks).

**Dependencies**
- Parsed under shadow-utils `pwck` logic and libc/NSS passwd parsing semantics.
- Coupled with the companion `shadow` fixture for account consistency checks.

**Integration role**
- Provides account namespace and sort/input ordering context for the test.
- NIS `+` lines are central to verifying that tool behavior respects NIS compat records rather than treating them as ordinary local users.

**Risks**
- Contains intentionally insecure/odd patterns (direct passwd field value, empty shell/home); unsafe outside isolated tests.
- NIS compat syntax is implementation-sensitive; behavior can differ if environment/NSS config diverges.

**Study notes**
- Compare user-name coverage against `shadow` (`miquels`, `tester`, and `+` compat entries are key).
- Focus review on how `pwck` handles sorting and validation when `+` entries coexist with local definitions.

## FILE: `sources/base-system/shadow/tests/cktools/06_pwck_sort_NIS_server/data/shadow`

**Purpose**
- Companion test fixture for shadow password data, aligned with the passwd fixture for `pwck` consistency/sort checks in an NIS compat scenario.

**Important symbols/configuration**
- Standard `/etc/shadow` 9-field records with common aging values (`0:99999:7`).
- Locked/disabled markers:
  - `!` for `Debian-exim` and `foo`.
  - `*` for most system accounts.
- One explicit hashed password for `root` (`$1$...`, MD5-crypt style).
- NIS compat marker: `+::::::::` (NIS shadow inclusion pattern).

**Dependencies**
- Consumed by `pwck`/shadow-utils shadow parsing and passwd-shadow cross-check logic.
- Depends on matching usernames from the paired `passwd` file for consistency diagnostics.

**Integration role**
- Supplies password/aging state so the test can validate correctness when NIS compat lines are present.
- Supports detection of mismatches or ordering issues between local and NIS-imported identities.

**Risks**
- Weak/legacy hash format (`$1$` MD5-crypt) and real-looking hash content should remain test-only.
- Missing shadow entries for some passwd users may be intentional for negative-path validation; could look like data corruption if reused elsewhere.

**Study notes**
- Verify how the test expects `+` shadow entries to be handled relative to local users.
- Track whether warnings/errors are expected for accounts that are unusual in passwd (e.g., direct passwd field value, empty shell).

