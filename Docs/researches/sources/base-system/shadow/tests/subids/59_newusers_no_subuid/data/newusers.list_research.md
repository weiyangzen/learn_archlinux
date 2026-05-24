# Research: sources/base-system/shadow/tests/subids/59_newusers_no_subuid/data/newusers.list

Source group: `group-007213-381fac22a3b4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/59_newusers_no_subuid/data/group`
- **Purpose**: Baseline `/etc/group` fixture for a `newusers` test case where user `foo` already has primary group `foo` (GID 1000).
- **Important symbols/config**:
  - Standard `name:x:GID:members` format.
  - `foo:x:1000:` is the key test-specific line.
  - Mix of classic system groups plus Debian-style service groups (`www-data`, `Debian-exim`).
- **Dependencies**:
  - Must align with `passwd` GIDs (especially `foo:...:1000`).
  - Related lock/admin state is in `gshadow`.
- **Integration role**: Provides group resolution context when `newusers` processes `newusers.list`; helps verify account update/creation without group-side breakage.
- **Risks**:
  - Hardcoded IDs can be distro-assumption-heavy.
  - If `foo` group entry drifts from `passwd`, test semantics change.
- **Study notes**: This file implies the test is not about creating a new group; group exists up front.

### FILE: `sources/base-system/shadow/tests/subids/59_newusers_no_subuid/data/gshadow`
- **Purpose**: Companion `/etc/gshadow` fixture for group security/admin metadata.
- **Important symbols/config**:
  - Format `group:password:admins:members`.
  - Most entries use `*` (locked/unused group password); some use `x` (`crontab`, `Debian-exim`).
  - `foo:*::` keeps `foo` group non-password-authenticated.
- **Dependencies**:
  - Must stay name-synchronized with `group`.
  - `newusers`/group tools may validate consistency between `group` and `gshadow`.
- **Integration role**: Ensures group database completeness so test failures isolate to subid/newusers behavior, not missing `gshadow`.
- **Risks**:
  - Inconsistency vs `group` can cause unrelated failures.
  - Password marker differences (`*` vs `x`) may behave differently across parsers.
- **Study notes**: Mostly boilerplate fixture stability; `foo` presence is the key test linkage.

### FILE: `sources/base-system/shadow/tests/subids/59_newusers_no_subuid/data/newusers.list`
- **Purpose**: Input line consumed by `newusers` during test execution.
- **Important symbols/config**:
  - Entry: `foo:fooPass:::User Foo - Gecos Field::/bin/sh`
  - Uses `newusers` field order (login, password, uid, gid, gecos, home, shell).
  - Empty UID/GID/home fields imply defaults/derivation by tool policy.
- **Dependencies**:
  - Expected output reflected in `passwd`/`shadow` fixtures.
  - Password handling depends on `PASS_*` config and test substitutions seen in `shadow`.
- **Integration role**: Primary stimulus for the test scenario “no subuid”.
- **Risks**:
  - Ambiguity of empty fields can vary by config defaults.
  - Plaintext password in fixture requires deterministic hashing path in harness.
- **Study notes**: This single-line input focuses assertions on one user path (`foo`), minimizing confounders.

### FILE: `sources/base-system/shadow/tests/subids/59_newusers_no_subuid/data/passwd`
- **Purpose**: Expected/seed `/etc/passwd` state including user `foo`.
- **Important symbols/config**:
  - `foo:x:1000:1000:User Foo - Gecos Field::/bin/sh`
  - Password placeholder `x` means real hash stored in `shadow`.
  - Empty home for `foo` matches empty home input from `newusers.list`.
- **Dependencies**:
  - Must match `group` on primary GID 1000.
  - Must match `shadow` on account presence and password policy fields.
- **Integration role**: Validates identity/account metadata outcome of `newusers` processing.
- **Risks**:
  - If default shell/home policies differ, this fixture can become environment-sensitive.
  - Service account set may be treated as incidental but can still affect parser behavior.
- **Study notes**: `foo` already exists here; test likely checks update semantics and subid side effects rather than first-time account creation.

### FILE: `sources/base-system/shadow/tests/subids/59_newusers_no_subuid/data/shadow`
- **Purpose**: `/etc/shadow` fixture capturing expected password/hash and aging fields.
- **Important symbols/config**:
  - `foo:@PASS_DES fooPass@:@TODAY@:0:99999:7:::` is templated.
  - `@PASS_DES ...@` indicates harness-generated DES hash expectation.
  - `@TODAY@` indicates runtime substitution for last-change date.
  - Other accounts use `*`, `!`, or empty hash states.
- **Dependencies**:
  - Depends on test harness macro substitution and crypt settings.
  - Must align with `passwd` user list.
- **Integration role**: Core assertion surface for whether `newusers` applied password update correctly.
- **Risks**:
  - Hash algorithm/config drift can break deterministic expectation.
  - Date substitution sensitivity can cause flaky failures if not normalized.
- **Study notes**: Templating confirms this fixture is not static text comparison only; harness preprocessing is essential.

### FILE: `sources/base-system/shadow/tests/subids/59_newusers_no_subuid/data/subgid`
- **Purpose**: Subordinate GID allocation fixture for `foo`.
- **Important symbols/config**:
  - `foo:100000:10000` means start range 100000, length 10000.
  - Notably, no corresponding `subuid` file is provided in this work item.
- **Dependencies**:
  - Interacts with subid logic under test (`subids/59_newusers_no_subuid`).
  - Behavior depends on how `newusers` handles missing `subuid` while `subgid` exists.
- **Integration role**: Encodes the asymmetry needed to test “no subuid” scenario.
- **Risks**:
  - If test runner auto-generates missing `subuid`, intended condition may be lost.
  - Name mismatch (`foo`) with account fixtures would invalidate subid assertions.
- **Study notes**: This is the strongest indicator of test intent: verify robustness when only one subordinate ID map is present.

