# Research: sources/base-system/shadow/tests/failures/userdel/05_userdel_failure_remove_mailbox/config/etc/login.defs

Source group: `group-005540-b78185eb707f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/failures/userdel/05_userdel_failure_remove_mailbox/config/etc/group`
- **Purpose**: Group database fixture for the `userdel` failure scenario; defines baseline system groups plus test principal group `foo` (`gid=1000`).
- **Important symbols/config**: `foo:x:1000:foo` creates a primary group and explicitly includes `foo` as member; many standard Debian-like groups are present to emulate realistic state.
- **Dependencies**: Must align with `passwd` (`foo` has `gid=1000`) and `gshadow` (matching group names, especially `foo`).
- **Integration role**: Lets `userdel` logic exercise group/account cleanup behavior in a near-real `/etc` layout.
- **Risks**: Any mismatch of group names/GIDs vs `passwd` can turn this into a different failure mode than “mailbox removal failure.”
- **Study notes**: The explicit `foo` supplemental entry in its own primary group may matter for post-delete group-member cleanup expectations.

### `sources/base-system/shadow/tests/failures/userdel/05_userdel_failure_remove_mailbox/config/etc/gshadow`
- **Purpose**: Shadowed group-security companion fixture to `group`.
- **Important symbols/config**: Most entries use locked password marker `*`; `crontab`/`Debian-exim` use `x`; `foo:*::foo` mirrors membership.
- **Dependencies**: Name/member consistency with `group`; tools often update both files atomically.
- **Integration role**: Ensures test covers `userdel` behavior when both group databases exist, not just `/etc/group`.
- **Risks**: Divergence from `/etc/group` membership could cause reconciliation errors unrelated to mailbox removal.
- **Study notes**: Presence of both files indicates test likely validates robustness of multi-file account mutation paths.

### `sources/base-system/shadow/tests/failures/userdel/05_userdel_failure_remove_mailbox/config/etc/login.defs`
- **Purpose**: Behavioral config fixture for shadow utilities, including `userdel`.
- **Important symbols/config**: `MAIL_DIR /var/mail` is the key setting for mailbox path resolution; `USERGROUPS_ENAB yes` may influence group cleanup side effects.
- **Dependencies**: Consumed by shadow tools (`useradd/usermod/userdel`); interacts with account metadata in `passwd/group`.
- **Integration role**: Provides deterministic mailbox location policy for this failure test case.
- **Risks**: If `MAIL_DIR` semantics change across shadow versions, expected failure behavior can drift.
- **Study notes**: Comments explicitly distinguish `MAIL_DIR` vs `MAIL_FILE`; here only `MAIL_DIR` is active, so mailbox target is expected as `/var/mail/<user>`.

### `sources/base-system/shadow/tests/failures/userdel/05_userdel_failure_remove_mailbox/config/etc/passwd`
- **Purpose**: User account fixture with realistic system users and target user `foo`.
- **Important symbols/config**: `foo:x:1000:1000::/home/foo:/bin/false`; UID/GID pair ties to `group` entry; shell disabled (`/bin/false`).
- **Dependencies**: Must match `shadow` entry for `foo` and `group` GID mapping.
- **Integration role**: Primary account record that `userdel` removes; likely anchor for mailbox deletion attempt via username.
- **Risks**: If home/shell/user IDs were inconsistent with companion files, test could fail before reaching mailbox-removal path.
- **Study notes**: `foo` is a non-login style account, suggesting mailbox logic is tested independently of interactive login capability.

### `sources/base-system/shadow/tests/failures/userdel/05_userdel_failure_remove_mailbox/config/etc/shadow`
- **Purpose**: Password-aging/authentication fixture paired with `passwd`.
- **Important symbols/config**: `foo:!:` indicates locked password account; standard aging fields retained.
- **Dependencies**: Entry names must match `passwd`; shadow tools update/remove in tandem.
- **Integration role**: Completes required account state so `userdel` operates on a valid multi-file user record.
- **Risks**: Missing/malformed `foo` line would shift failure to account-parsing/removal consistency instead of mailbox handling.
- **Study notes**: Locked `foo` state reinforces that test intent is lifecycle cleanup behavior, not authentication behavior.

