# Research: sources/base-system/shadow/tests/newgidmap/01_newgidmap/config/etc/login.defs

Source group: `group-006587-affba11af840`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/newgidmap/01_newgidmap/config/etc/group`
- **Purpose**: Test fixture for group database used by `newgidmap` test case `01_newgidmap`.
- **Important symbols/config**: Standard system groups (`root`, `adm`, `tty`, etc.), plus test-centric entries:
  - `foo:x:1000:`
  - `bar:x:1001:foo` (makes `foo` a member of `bar`)
  - Multiple supplemental memberships for `foo` (`adm`, `lp`, `fax`, `floppy`, `users`).
- **Dependencies**: Must be coherent with `etc/passwd` (user `foo` exists with primary GID 1000) and with subid files for permission checks.
- **Integration role**: Provides group resolution context for `newgidmap` behavior when validating allowed mappings and identity/group relationships.
- **Risks**: If UID/GID relationships diverge from `passwd`/`subgid`, test outcomes may become misleading; broad supplemental memberships can unintentionally mask permission-path bugs.
- **Study notes**: Focus on how group membership is (or is not) consulted by `newgidmap`; primary vs supplemental group effects are a key point.

### `sources/base-system/shadow/tests/newgidmap/01_newgidmap/config/etc/login.defs`
- **Purpose**: Baseline shadow/login policy config included in fixture root for test environment completeness.
- **Important symbols/config**:
  - Identity ranges: `UID_MIN 1000`, `GID_MIN 1000` (matches `foo`/`foo` group style).
  - Security defaults: `UMASK 022`, `ENCRYPT_METHOD SHA512`.
  - Logging and login behavior toggles (`FAILLOG_ENAB yes`, `SYSLOG_SU_ENAB yes`, etc.).
  - Commented `GRANT_AUX_GROUP_SUBIDS yes` appears, but inactive.
- **Dependencies**: Parsed by shadow utilities; some options are PAM-obsoleted per comments, so effective behavior can depend on PAM stack outside this fixture.
- **Integration role**: Sets deterministic account-policy backdrop so tests run with predictable defaults even if not all keys are directly exercised by `newgidmap`.
- **Risks**: Assuming every key is active is incorrect (many are PAM-obsoleted/commented); test readers may over-attribute behavior to this file.
- **Study notes**: Treat this as environment scaffolding; for `newgidmap`, prioritize subid and account files, then confirm whether any login.defs switches are actually consulted in code path.

### `sources/base-system/shadow/tests/newgidmap/01_newgidmap/config/etc/passwd`
- **Purpose**: Test fixture passwd database for `newgidmap` scenario.
- **Important symbols/config**:
  - `foo:x:1000:1000::/home/foo:/bin/sh` is the principal unprivileged test user.
  - Standard system/service users included for realism and parser coverage.
  - No `bar` user, only `bar` group in `group`.
- **Dependencies**: Must align with `group` (`foo` primary group 1000 exists) and with `subuid`/`subgid` ownership key (`foo`).
- **Integration role**: Supplies identity lookup needed by test tooling and by utilities that map username to uid/gid before subid authorization checks.
- **Risks**: Missing or mismatched `foo` entry would invalidate subid-based tests; service-account noise can distract from core assertions.
- **Study notes**: In this fixture, `foo` is the anchor identity; trace all test expectations back to UID/GID 1000 and subordinate ranges.

### `sources/base-system/shadow/tests/newgidmap/01_newgidmap/config/etc/subgid`
- **Purpose**: Defines subordinate GID delegation for test user.
- **Important symbols/config**: `foo:1000000:1000` grants `foo` a contiguous subgid block starting at `1000000`, length `1000`.
- **Dependencies**: Used together with `subuid` and `passwd` user identity resolution.
- **Integration role**: Core authorization input for `newgidmap`; determines what GID mappings `foo` is permitted to install.
- **Risks**: Off-by-one misunderstandings (`count` vs end value) are common; altering range can silently change pass/fail boundaries.
- **Study notes**: Verify test expectations at boundaries: first allowed gid, last allowed gid, and first disallowed gid just outside block.

### `sources/base-system/shadow/tests/newgidmap/01_newgidmap/config/etc/subuid`
- **Purpose**: Defines subordinate UID delegation for test user.
- **Important symbols/config**: `foo:1000000:1000` mirrors subgid allocation for UID space.
- **Dependencies**: Pairs with `passwd` for owner lookup and often complements `newuidmap`/namespace setup even when this case targets `newgidmap`.
- **Integration role**: Part of coherent user-namespace fixture; ensures subordinate UID/GID policy is symmetric for user `foo`.
- **Risks**: If `subuid` and `subgid` drift, tests that assume symmetry may fail in non-obvious ways.
- **Study notes**: Even in a `newgidmap`-named test, keep `subuid` in scope because namespace setup codepaths frequently validate both files in surrounding test harnesses.

