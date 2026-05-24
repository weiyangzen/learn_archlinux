# Research: sources/base-system/shadow/tests/subids/68_invalid_subuid_file2/data/gshadow

Source group: `group-007249-11de92b52920`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/shadow/tests/subids/68_invalid_subuid_file2/data/group`

- **Purpose**: Fixture `/etc/group` content for subids test case `68_invalid_subuid_file2`; provides baseline group database while subuid parsing is being exercised.
- **Important symbols/config**:
  - Standard `name:x:GID:members` format.
  - Includes system groups and one regular group `foo:x:1000:`.
- **Dependencies**:
  - Must stay consistent with `gshadow` group-name set.
  - Indirectly tied to `passwd` primary GIDs (e.g., `foo` user uses GID `1000`).
- **Integration role**: Serves as supporting account/group state so test failures can be attributed to `subuid` data, not missing group infrastructure.
- **Risks**:
  - `foo` exists here, but no `foo` entry in `subgid`; if test behavior expands to subgid validation, this mismatch may affect outcomes.
  - Any drift vs `gshadow` names can create unrelated parse/lookup errors.
- **Study notes**: This file looks intentionally “normal”; likely not the primary fault injector in this test.

---

### FILE: `sources/base-system/shadow/tests/subids/68_invalid_subuid_file2/data/gshadow`

- **Purpose**: Fixture `/etc/gshadow` companion for `group`.
- **Important symbols/config**:
  - Format `group:password:admins:members`.
  - Most entries use `*`; a few use `x` (`crontab`, `Debian-exim`) and `foo:!::`.
- **Dependencies**:
  - Should mirror group names from `group`.
- **Integration role**: Ensures group-shadow database exists and is coherent during subid-focused test execution.
- **Risks**:
  - Password field variations (`*`, `x`, `!`) may influence behavior only if test path touches gshadow auth semantics.
- **Study notes**: Name alignment with `group` is complete in this fixture, reducing noise from group DB inconsistencies.

---

### FILE: `sources/base-system/shadow/tests/subids/68_invalid_subuid_file2/data/passwd`

- **Purpose**: Fixture `/etc/passwd` user database for subid test environment.
- **Important symbols/config**:
  - Standard `name:x:UID:GID:gecos:home:shell`.
  - Includes `foo:x:1000:1000::/tmp/foo:/bin/foobar` (nonstandard shell path likely intentional but valid as plain text data).
- **Dependencies**:
  - User names should match `shadow`.
  - `foo` is referenced in `subuid` and `subgid`.
- **Integration role**: Provides account lookup context for subuid/subgid ownership checks.
- **Risks**:
  - Missing shell binary (`/bin/foobar`) could matter if tests execute login-shell validation, though likely irrelevant for pure parsing tests.
- **Study notes**: Account set is small and deterministic; includes both system and regular user identities needed for mapping subids.

---

### FILE: `sources/base-system/shadow/tests/subids/68_invalid_subuid_file2/data/shadow`

- **Purpose**: Fixture `/etc/shadow` password-aging database aligned to `passwd`.
- **Important symbols/config**:
  - Uses `@TODAY@` token for `foo` last-change day: `foo:!:@TODAY@:0:99999:7:12:13849:`.
  - Locked/service accounts mostly use `*` or `!`.
- **Dependencies**:
  - Must match usernames in `passwd`.
  - `@TODAY@` implies preprocessing/substitution by test harness.
- **Integration role**: Supplies complete auth/account metadata so subid tests run in a realistic account-db state.
- **Risks**:
  - If token substitution fails, shadow parsing may fail before subuid logic is reached.
  - Extra aging fields on `foo` can trigger unrelated policy checks in broader test modes.
- **Study notes**: Presence of templated date indicates this fixture is built to be time-stable across test runs.

---

### FILE: `sources/base-system/shadow/tests/subids/68_invalid_subuid_file2/data/subgid`

- **Purpose**: Fixture subordinate GID mappings.
- **Important symbols/config**:
  - Format `owner:start:count`.
  - `root:100000:599990001` (very large range), `foo:600090001:10000`.
- **Dependencies**:
  - Owner names should exist in account DB (`root`, `foo` do).
- **Integration role**: Likely control/valid counterpart while the paired `subuid` file is intentionally invalid.
- **Risks**:
  - Very large count may stress integer/range validation paths; could expose overflow-sensitive code if exercised.
- **Study notes**: Non-overlap appears intentional (`foo` starts right after root range), suggesting this file is probably not the invalid trigger.

---

### FILE: `sources/base-system/shadow/tests/subids/68_invalid_subuid_file2/data/subuid`

- **Purpose**: Primary fault-injection fixture for this case (`invalid_subuid_file2`).
- **Important symbols/config**:
  - Entries:
    - `root:200000:10000` (valid shape)
    - `root:100000:` (**invalid/missing count**)
    - `foo:100000:10000` (valid shape)
- **Dependencies**:
  - Owner names depend on account DB (`root`, `foo` exist in `passwd`).
- **Integration role**: Exercises parser/validator behavior when one malformed subuid record appears among valid records.
- **Risks**:
  - Ambiguity in expected policy: reject entire file vs ignore bad line vs partial load.
  - Duplicate owner (`root`) with one malformed line tests merge/error-handling edge cases.
- **Study notes**: This file is the core of the test scenario; focus review on error-path expectations and line-level fault tolerance.

