# Research: sources/base-system/shadow/tests/chroot/grpck/01_grpck--root/data/gshadow

Source group: `group-004708-d1c423bae02a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/chroot/grpck/01_grpck--root/data/group`

- **Purpose**
  - Test fixture for `grpck` in a `--root`/chroot scenario.
  - Provides a realistic `/etc/group`-style dataset with many system groups plus one custom group (`myuser`).

- **Important symbols / configuration**
  - Format is `group_name:passwd_field:gid:members`.
  - `passwd_field` is `x` for all entries, indicating group password data is expected to be handled via `gshadow`.
  - Includes canonical low system GIDs (`0..102` style), `nogroup` at `65534`, and a high custom GID (`myuser` = `424242`).
  - Member lists are empty for all groups (tests structural validity without membership complexity).

- **Dependencies**
  - Paired with matching `data/gshadow`; `grpck` validation depends on cross-file consistency (names, password-shadow expectations).
  - Depends on shadow-utils `grpck` parser rules for valid group names, numeric GIDs, and field layout.

- **Integration role**
  - Serves as baseline input for test case `01_grpck--root`, likely verifying that `grpck` can read/check group metadata inside an alternate root filesystem.

- **Risks / edge cases represented**
  - High GID (`424242`) tests non-trivial numeric range handling.
  - Large list of conventional system groups helps catch omissions or ordering/iteration bugs.
  - Empty member fields ensure parser handles trailing-colon-empty-field pattern correctly.

- **Study notes**
  - Good fixture for schema/consistency checks, not membership logic.
  - If this file changes, `gshadow` should usually be updated in lockstep to avoid intentional/accidental mismatch failures.

---

### `sources/base-system/shadow/tests/chroot/grpck/01_grpck--root/data/gshadow`

- **Purpose**
  - Companion fixture to `group`, modeling `/etc/gshadow` content for the same group namespace.

- **Important symbols / configuration**
  - Format is `group_name:password:admins:members`.
  - Most password fields are `*` (locked/disabled group password style), while a few are `x` (`crontab`, `Debian-exim`, `myuser`), creating deliberate variation.
  - `admins` and `members` fields are empty throughout (`::` suffix).

- **Dependencies**
  - Must align with `data/group` group names for `grpck` cross-file validation.
  - Parsed by shadow-utils `grpck` rules for gshadow field count and allowed password markers.

- **Integration role**
  - Enables this test to exercise `grpck` behavior when group entries are shadowed and group-password markers differ across entries.

- **Risks / edge cases represented**
  - Mixed password markers (`*` vs `x`) may expose assumptions in validation logic.
  - Full one-to-one name coverage with `group` can detect missing-entry handling if either side is edited incorrectly.
  - Empty admin/member lists test acceptance of minimal valid gshadow entries.

- **Study notes**
  - This fixture appears intentionally minimal in privileges/membership while rich in entry count and marker variation.
  - Any additions/removals should preserve one-to-one correspondence with `group` unless a mismatch test is explicitly intended.

