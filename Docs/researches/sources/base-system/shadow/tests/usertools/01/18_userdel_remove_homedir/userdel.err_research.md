# Research: sources/base-system/shadow/tests/usertools/01/18_userdel_remove_homedir/userdel.err

Source group: `group-007300-be528b2494f9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/tests/usertools/01/18_userdel_remove_homedir/group`

- **Purpose**: Fixture for `/etc/group` in a `userdel -r` style test case; defines baseline system groups plus a target user-private group `test1`.
- **Important symbols/config**:
  - `test1:x:1000:` indicates a primary/user-private group with no listed members.
  - Standard Debian-like system group inventory is present to simulate realistic NSS files.
- **Dependencies**:
  - Must stay consistent with `passwd` (`test1` has GID `1000`).
  - Paired with `gshadow` for shadow-group consistency.
- **Integration role**: Input state before running `userdel`; test likely verifies user/group cleanup behavior when removing home dir.
- **Risks / study notes**:
  - Any mismatch between `group` and `gshadow` can make behavior test harness-dependent.
  - Large static system-group list may hide accidental fixture drift across distro variants.

## `sources/base-system/shadow/tests/usertools/01/18_userdel_remove_homedir/gshadow`

- **Purpose**: Shadow group database fixture matching `group`.
- **Important symbols/config**:
  - Most entries are locked (`*`); `test1:!::` indicates no group password / locked state.
  - `crontab` and `Debian-exim` use `x`, mirroring distro-specific conventions.
- **Dependencies**:
  - Must align one-to-one with `group` entries and names.
- **Integration role**: Ensures group shadow data is valid during `userdel` test execution.
- **Risks / study notes**:
  - Inconsistencies with `group` can cause failures unrelated to `userdel -r` logic.
  - Password marker differences (`*`, `!`, `x`) are semantically meaningful in some tools.

## `sources/base-system/shadow/tests/usertools/01/18_userdel_remove_homedir/passwd`

- **Purpose**: Fixture for `/etc/passwd` containing target account `test1`.
- **Important symbols/config**:
  - `test1:x:1000:1000::/home/test1:/bin/sh` is the deletion target with home directory set.
  - Includes typical system/service accounts for realism.
- **Dependencies**:
  - `test1` UID/GID must match `group` and `shadow`.
  - Home path ties directly to “remove homedir” behavior under test.
- **Integration role**: Primary account record consumed by `userdel`; defines whether home removal should be attempted.
- **Risks / study notes**:
  - If fixture filesystem does not actually contain `/home/test1`, expected behavior may vary by harness checks.
  - Service account set is Debian-flavored; portability assumptions should be explicit.

## `sources/base-system/shadow/tests/usertools/01/18_userdel_remove_homedir/shadow`

- **Purpose**: `/etc/shadow` fixture for credential/aging metadata of accounts including `test1`.
- **Important symbols/config**:
  - `test1:!:@TODAY@:0:99999:7:::` uses placeholder `@TODAY@` for deterministic date substitution by test harness.
  - `!` indicates locked password entry for `test1`.
- **Dependencies**:
  - Requires preprocessing/substitution of `@TODAY@`.
  - Must stay synchronized with `passwd` account list.
- **Integration role**: Valid shadow state allows `userdel` path to run in realistic auth-db conditions.
- **Risks / study notes**:
  - Missing `@TODAY@` substitution can create parse/semantic failures.
  - Aging-field format is strict; malformed fields can invalidate the whole test setup.

## `sources/base-system/shadow/tests/usertools/01/18_userdel_remove_homedir/userdel.err`

- **Purpose**: Expected stderr artifact for the test run.
- **Important symbols/config**:
  - Exact expected message: `userdel: test1 mail spool (/var/mail/test1) not found`.
- **Dependencies**:
  - Depends on fixture/environment not providing `/var/mail/test1`.
  - Sensitive to message wording from the tested `userdel` build/version.
- **Integration role**: Assertion target verifying non-fatal warning behavior during deletion.
- **Risks / study notes**:
  - String matching may be brittle across localization, upstream message changes, or distro patches.
  - Confirms warning-path execution, but not by itself that home directory removal succeeded.

