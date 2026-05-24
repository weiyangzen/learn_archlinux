# Research: sources/base-system/shadow/tests/failures/userdel/02_userdel_group_rename_failure/config/etc/login.defs

Source group: `group-005528-0d0172d2f232`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/userdel/02_userdel_group_rename_failure/config/etc/group`
- **Purpose**: Group database fixture for a `userdel` failure test case.
- **Important symbols/config**:
  - System groups with fixed low GIDs.
  - `foo:x:1000:foo` defines a user-private group and lists `foo` as member.
- **Dependencies**:
  - Must align with `passwd` (`foo` has primary GID `1000`).
  - Must align with `gshadow` (`foo:*::foo`).
  - Parsed by shadow tools (`userdel`, group handling helpers).
- **Integration role**: Establishes pre-state where deleting `foo` can trigger user-group cleanup/rename logic.
- **Risks**:
  - Any mismatch with `passwd/gshadow` can change failure mode from rename-failure to data-consistency failure.
  - Hardcoded Debian-style group set may make fixture sensitive to parser/expectation changes.
- **Study notes**: Verify whether test expects group rename vs group removal behavior when `USERGROUPS_ENAB yes` is active.

### `sources/base-system/shadow/tests/failures/userdel/02_userdel_group_rename_failure/config/etc/gshadow`
- **Purpose**: Secure group database companion fixture.
- **Important symbols/config**:
  - Most entries use `*` (locked/no password); some use `x`.
  - `foo:*::foo` mirrors `/etc/group` membership for `foo`.
- **Dependencies**:
  - Must stay synchronized with `/etc/group` names and membership.
  - Consumed by shadow library codepaths during group updates.
- **Integration role**: Ensures test exercises both public and shadow group record updates during `userdel`.
- **Risks**:
  - Divergence from `/etc/group` can produce unexpected errors unrelated to target failure injection.
- **Study notes**: Check whether failure handling validates rollback consistency across both group files.

### `sources/base-system/shadow/tests/failures/userdel/02_userdel_group_rename_failure/config/etc/login.defs`
- **Purpose**: Policy/config fixture controlling shadow utility behavior.
- **Important symbols/config**:
  - `USERGROUPS_ENAB yes` is central: enables user-group removal logic in `userdel`.
  - `MAIL_DIR /var/mail` can affect mailbox cleanup paths.
  - UID/GID ranges: `UID_MIN 1000`, `GID_MIN 100`.
- **Dependencies**:
  - Read by `userdel` and related tools in shadow suite.
  - Interacts with fixture account IDs (`foo` is UID/GID 1000).
- **Integration role**: Activates the code path under test (user private group handling).
- **Risks**:
  - If `USERGROUPS_ENAB` changes, test may stop targeting rename/remove logic.
  - Large legacy config includes many irrelevant knobs, increasing noise when debugging.
- **Study notes**: Confirm this test needs only a minimal subset; trimming config could reduce non-deterministic side effects.

### `sources/base-system/shadow/tests/failures/userdel/02_userdel_group_rename_failure/config/etc/passwd`
- **Purpose**: Account database fixture including target user.
- **Important symbols/config**:
  - `foo:x:1000:1000::/home/foo:/bin/false` is the deletion target.
  - Standard system accounts provide realistic baseline.
- **Dependencies**:
  - `foo` UID/GID must match `/etc/group` and `/etc/shadow`.
  - `userdel` uses this as primary source of user identity.
- **Integration role**: Triggers user deletion path where primary group is user-private (`gid=1000`).
- **Risks**:
  - Any UID/GID mismatch can redirect behavior away from intended failure condition.
- **Study notes**: Check test assertions for post-failure state of `passwd` entry (removed or preserved, depending on transactional semantics).

### `sources/base-system/shadow/tests/failures/userdel/02_userdel_group_rename_failure/config/etc/shadow`
- **Purpose**: Secure password-aging fixture for accounts in `passwd`.
- **Important symbols/config**:
  - `foo:!:` indicates locked password account.
  - Root uses an old-style hash; others mostly locked (`*`/`!`).
- **Dependencies**:
  - Must have one-to-one account name coverage with `/etc/passwd`.
  - Updated/consulted during account removal workflows.
- **Integration role**: Provides complete user database so `userdel` runs through normal shadow-aware code paths.
- **Risks**:
  - Desync with `/etc/passwd` can trigger integrity errors unrelated to group rename failure.
- **Study notes**: Validate whether failure test checks atomicity across `passwd` and `shadow` when group operation fails.

