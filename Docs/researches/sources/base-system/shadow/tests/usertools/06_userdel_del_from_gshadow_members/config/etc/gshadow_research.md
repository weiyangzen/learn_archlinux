# Research: sources/base-system/shadow/tests/usertools/06_userdel_del_from_gshadow_members/config/etc/gshadow

Source group: `group-007331-efc458b12c85`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/06_userdel_del_from_gshadow_members/config/etc/group`

- **Purpose**: Baseline `/etc/group` fixture for a `userdel` test case.
- **Important symbols/config**:
  - `users:x:100:root,foo` is the key line: user `foo` is an explicit member of supplementary group `users`.
  - `foo:x:1000:` defines a primary group for `foo` (GID 1000).
- **Dependencies**:
  - Must align with `passwd` (`foo` UID/GID 1000) and `gshadow` group names.
  - Test logic likely reads/modifies this alongside `gshadow`.
- **Integration role**:
  - Provides visible group membership state before deletion.
  - Lets test verify whether `foo` is removed from supplementary memberships after `userdel`.
- **Risks/edge cases**:
  - Potential divergence vs `gshadow` membership list (`users` differs between files) can expose sync bugs.
  - Presence of `root` in `users` ensures membership list is non-empty after deleting `foo`.
- **Study notes**:
  - Focus review on how `userdel` updates `users` group membership and preserves unrelated members.

### `sources/base-system/shadow/tests/usertools/06_userdel_del_from_gshadow_members/config/etc/gshadow`

- **Purpose**: Secure group metadata fixture for validating `userdel` behavior in `/etc/gshadow`.
- **Important symbols/config**:
  - `users:*::foo` is the core trigger: `foo` appears in gshadow member list.
  - Most groups use `*` (locked/no direct password), with some `x` entries (`crontab`, `Debian-exim`) to mirror realistic variance.
- **Dependencies**:
  - Coupled to `/etc/group` by group names.
  - Coupled to `/etc/passwd` by member usernames.
- **Integration role**:
  - This is likely the primary assertion surface for test name `del_from_gshadow_members`: `foo` should be removed from gshadow member field after deletion.
- **Risks/edge cases**:
  - Inconsistency with `/etc/group` (`users` contains `root,foo` there but only `foo` here) tests reconciliation behavior; implementations that update only one file can fail.
- **Study notes**:
  - Track whether tooling rewrites only target entry vs full-file normalization (ordering/format stability matters in fixture-based tests).

### `sources/base-system/shadow/tests/usertools/06_userdel_del_from_gshadow_members/config/etc/passwd`

- **Purpose**: Account database fixture supplying the deletable user and system accounts.
- **Important symbols/config**:
  - `foo:x:1000:1000:::/bin/false` defines target account with UID/GID 1000 and non-login shell.
  - System accounts provide realistic background population.
- **Dependencies**:
  - `foo` must match `/etc/shadow` entry and group references in `/etc/group` and `/etc/gshadow`.
- **Integration role**:
  - Establishes that `foo` exists as a valid account for `userdel` to act on.
  - Links primary group resolution via GID 1000 (`group` file has `foo:x:1000:`).
- **Risks/edge cases**:
  - Empty GECOS/home fields for `foo` avoid home/mail cleanup complexity; test is focused on group metadata effects.
- **Study notes**:
  - Useful to confirm this test isolates membership cleanup from unrelated account-removal side effects.

### `sources/base-system/shadow/tests/usertools/06_userdel_del_from_gshadow_members/config/etc/shadow`

- **Purpose**: Password-aging/auth fixture matching `passwd` entries for a complete account database.
- **Important symbols/config**:
  - `foo:!:12977:0:99999:7:::` indicates locked password for `foo`.
  - `Debian-exim:!` and many `*` entries model mixed lock states.
- **Dependencies**:
  - Entry names must match `/etc/passwd`; user deletion routines usually remove from both files.
- **Integration role**:
  - Supports execution of account deletion in a realistic shadow-enabled environment while the test emphasis remains on gshadow member cleanup.
- **Risks/edge cases**:
  - If test harness checks full account cleanup, absence/presence of `foo` here may be secondary assertion; if not, it is still required for consistency.
- **Study notes**:
  - Distinguish primary objective (gshadow member removal) from incidental shadow/passwd record deletion when interpreting failures.

