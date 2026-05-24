# Research: sources/base-system/shadow/tests/usertools/20_usermod_rename_user_in_member_lists/usermod.test

Source group: `group-007386-19cb4eb1c81e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/shadow/tests/usertools/20_usermod_rename_user_in_member_lists/config.txt`

**Purpose**
- Defines the pre-test account/group topology for validating `usermod -l` username rename behavior across member/admin lists in both `/etc/group` and `/etc/gshadow`.

**Important symbols/configuration**
- Test subject: user `foo`.
- Group membership/admin matrix intentionally spans edge cases:
  - `users`: member only in `/etc/group`.
  - `tty`: member only in `/etc/gshadow`.
  - `floppy`: regular member.
  - `disk`: group admin only.
  - `fax`: both admin and member.
  - `cdrom`: both admin/member but only in `/etc/gshadow`.
- Configuration is crafted to verify rename propagation across inconsistent or split group metadata sources.

**Dependencies**
- Consumed by shared test setup (`change_config` from common test harness), which likely materializes these entries into passwd/group databases for the test runtime.

**Integration role**
- Acts as scenario fixture input for the accompanying `usermod.test`; ensures rename logic is exercised across all list types (`members`, `admins`, mixed, and file-specific presence).

**Risks**
- If harness parsing rules differ from the prose format, fixture may be interpreted unexpectedly.
- “Only in one file” states can hide regressions if tools normalize entries before assertion.

**Study notes**
- This fixture is valuable for understanding shadow-utils behavior when `/etc/group` and `/etc/gshadow` are intentionally out of sync.
- Check expected `data/group` and `data/gshadow` (not included here) to see exact post-rename canonicalization expectations.

---

### `sources/base-system/shadow/tests/usertools/20_usermod_rename_user_in_member_lists/usermod.test`

**Purpose**
- End-to-end functional test verifying that `usermod -l foo2 foo` renames username references in member/admin lists across account/group databases.

**Important symbols/configuration**
- `set -e`: abort on first command failure.
- `save_config` / `restore_config`: snapshot and rollback system account files.
- `trap 'log_status "$0" "FAILURE"; restore_config' 0`: default exit trap marks failure unless cleared.
- `change_config`: applies fixture state from `config.txt`.
- Assertions:
  - `compare_file.pl data/passwd /etc/passwd`
  - `compare_file.pl data/group /etc/group`
  - `compare_file.pl data/shadow /etc/shadow`
  - `compare_file.pl data/gshadow /etc/gshadow`
- On success:
  - `log_status ... "SUCCESS"`
  - explicit `restore_config`
  - `trap '' 0` to suppress failure trap.

**Dependencies**
- Shared harness scripts: `../../common/config.sh`, `../../common/log.sh`.
- Comparator tool: `../../common/compare_file.pl`.
- System tool under test: `usermod`.
- Expected output fixtures in local `data/` directory.

**Integration role**
- Part of shadow test suite (`tests/usertools`), specifically regression coverage for rename propagation in group membership/admin lists.
- Ensures behavior remains consistent across all four critical files (`passwd`, `shadow`, `group`, `gshadow`), not just login name in passwd.

**Risks**
- Operates on real `/etc/*` in test environment; strong dependence on safe isolation/containerization.
- Trap on signal/exit code `0` works, but any harness-side trap interaction could alter cleanup semantics.
- Test only checks one rename direction and one initial topology; may miss corner cases (duplicate names, NSS backends, locked users, split groups beyond this matrix).

**Study notes**
- Good template for shadow-utils tests that need transactional safety plus file-level golden comparisons.
- For deeper analysis, inspect `data/*` expected files to map exactly which fields should change (likely username tokens in member/admin lists, not group names/IDs).

