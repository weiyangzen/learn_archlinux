# Research: sources/base-system/shadow/tests/failures/userdel/06_userdel_failure_remove_file_homedir/data/userdel.err

Source group: `group-005547-4fc79ff806a5`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/failures/userdel/06_userdel_failure_remove_file_homedir/data/group`
- **Purpose**: Baseline `/etc/group` fixture for a `userdel` failure-path test.
- **Important symbols/config**:
  - Standard Debian-like system groups and GIDs.
  - No `foo` group entry.
  - `users:x:100:` and `nogroup:x:65534:` present; `Debian-exim:x:102:` aligns with other fixture files.
- **Dependencies**:
  - Must stay consistent with `gshadow` group names.
  - Indirectly tied to `passwd` primary GIDs.
- **Integration role**:
  - Provides group database context while `userdel` is exercised; confirms failure behavior is not due to unusual group setup.
- **Risks**:
  - If group/gshadow drift, test may fail for unrelated parsing/consistency reasons.
- **Study notes**:
  - Absence of `foo` supports that the tested user/account is likely injected or handled outside these static files.

## `sources/base-system/shadow/tests/failures/userdel/06_userdel_failure_remove_file_homedir/data/gshadow`
- **Purpose**: Baseline `/etc/gshadow` fixture paired with `group`.
- **Important symbols/config**:
  - Group names mirror `group`.
  - Most entries use `*`; `crontab` and `Debian-exim` use `x`.
  - No explicit group members/admins (`::`).
- **Dependencies**:
  - One-to-one name alignment with `group` is required.
- **Integration role**:
  - Ensures `userdel` runs with a complete shadow-group DB during failure scenario.
- **Risks**:
  - Mismatch with `group` can mask target failure with gshadow consistency errors.
- **Study notes**:
  - Minimal memberships keep focus on home-directory removal failure rather than group cleanup complexity.

## `sources/base-system/shadow/tests/failures/userdel/06_userdel_failure_remove_file_homedir/data/passwd`
- **Purpose**: `/etc/passwd` fixture with only system/service users.
- **Important symbols/config**:
  - No `foo` user entry.
  - `Debian-exim` UID/GID `102` matches group/shadow fixtures.
  - `nobody` uses `/nonexistent`, reducing accidental homedir interactions.
- **Dependencies**:
  - Must align with `shadow` usernames and UID/GID semantics.
- **Integration role**:
  - Establishes clean account DB while the test targets deletion behavior and filesystem errors.
- **Risks**:
  - Missing `foo` here means the tested identity must be created by setup steps; if setup changes, test intent may break.
- **Study notes**:
  - Fixture appears intentionally “stock” to isolate failure output assertions from account-database edge cases.

## `sources/base-system/shadow/tests/failures/userdel/06_userdel_failure_remove_file_homedir/data/shadow`
- **Purpose**: `/etc/shadow` companion fixture for `passwd`.
- **Important symbols/config**:
  - Usernames mirror `passwd`.
  - Locked/service-style passwords (`*`, `!`) except root hash.
  - Standard aging fields (`0:99999:7`) across entries.
- **Dependencies**:
  - Username parity with `passwd` is critical.
- **Integration role**:
  - Supplies authentication metadata so `userdel` tooling sees a normal shadow environment.
- **Risks**:
  - Any passwd/shadow mismatch could produce unrelated account DB errors and hide intended failure-path behavior.
- **Study notes**:
  - No `foo` shadow entry reinforces that target-user setup is external to these static data files.

## `sources/base-system/shadow/tests/failures/userdel/06_userdel_failure_remove_file_homedir/data/userdel.err`
- **Purpose**: Expected stderr/output fixture for this failure case.
- **Important symbols/config**:
  - `userdel: foo mail spool (/var/mail/foo) not found`
  - `unlink FAILURE /home/foo/bar/baz`
  - `userdel: error removing directory /home/foo`
- **Dependencies**:
  - Depends on deterministic filesystem/test harness behavior (especially injected unlink failure).
  - Depends on exact message text from `userdel` and helper instrumentation.
- **Integration role**:
  - Core oracle for asserting that `userdel` reports both non-fatal warning (missing mail spool) and fatal-ish cleanup failure (home dir removal path).
- **Risks**:
  - Highly brittle to wording/path/order changes across shadow versions or locale settings.
  - Presence of raw `unlink FAILURE ...` suggests test harness coupling; refactors to helper output format can break assertions.
- **Study notes**:
  - Message sequence implies the test validates multi-error reporting, not just exit status.

